import os
import shutil
import sys
import tempfile
import unittest
import zipfile

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO_ROOT, "scripts"))

import generator  # noqa: E402
import mod_spec  # noqa: E402
import money_generator  # noqa: E402
import packer  # noqa: E402
import validate  # noqa: E402


class TestSpec(unittest.TestCase):
    def test_horsepower_catalog(self):
        hps = mod_spec.horsepowers()
        self.assertEqual(len(hps), 599)
        self.assertEqual(hps[0], 100)
        self.assertEqual(hps[-1], 30000)
        self.assertEqual(len(set(hps)), len(hps))

    def test_torque_ratio(self):
        self.assertEqual(mod_spec.torque_for(100), 480)
        self.assertEqual(mod_spec.torque_for(30000), 144000)

    def test_truck_lists_unique(self):
        self.assertEqual(len(mod_spec.ETS2_TRUCKS), len(set(mod_spec.ETS2_TRUCKS)))
        self.assertEqual(len(mod_spec.ATS_TRUCKS), len(set(mod_spec.ATS_TRUCKS)))

    def test_render_engine(self):
        text = mod_spec.render_engine("kenworth.w900", 30000)
        self.assertIn(
            "accessory_engine_data : eng_30000.kenworth.w900.engine", text
        )
        self.assertIn("torque: 144000", text)
        self.assertIn("\tunlock: 0\n", text)
        self.assertIn('\n@include "sound.sui"\n', text)
        for line in text.splitlines():
            if line.lstrip().startswith("@include"):
                self.assertTrue(
                    line.startswith("@"), "@include must start at column 0"
                )
        self.assertEqual(text.count("{"), text.count("}"))

    def test_manifest_version(self):
        self.assertEqual(mod_spec.read_version(REPO_ROOT), "1.1")

    def test_manifest_metadata(self):
        with open(os.path.join(REPO_ROOT, "manifest.sii"), encoding="utf-8") as f:
            manifest = f.read()
        self.assertIn('category[]: "tuning_parts"', manifest)
        self.assertIn('icon: "mod_icon.jpg"', manifest)
        self.assertTrue(os.path.isfile(os.path.join(REPO_ROOT, "mod_icon.jpg")))


class TestRepository(unittest.TestCase):
    def test_manifest_valid(self):
        errors, version = validate.validate_manifest(REPO_ROOT)
        self.assertEqual(errors, [])
        self.assertIsNotNone(version)

    def test_sources_valid(self):
        for game in mod_spec.GAMES:
            errors, stats = validate.validate_source(REPO_ROOT, game)
            self.assertEqual(errors, [], f"{game} validation failed")
            self.assertEqual(stats["trucks"], len(mod_spec.GAMES[game]["trucks"]))
            self.assertEqual(stats["engines"], 599 * stats["trucks"])

    def test_stock_overrides_valid(self):
        for game in mod_spec.GAMES:
            errors, stats = validate.validate_source(REPO_ROOT, game)
            self.assertEqual(errors, [], f"{game} validation failed")
            if game == "ats":
                self.assertEqual(stats["stock_engines"], 177)
            else:
                self.assertEqual(stats["stock_engines"], 0)
            for rel_path in validate.stock_override_rel_paths(REPO_ROOT, game):
                source_dir = mod_spec.GAMES[game]["source_dir"]
                path = os.path.join(REPO_ROOT, source_dir, *rel_path.split("/"))
                with open(path, encoding="utf-8") as f:
                    engine_text = f.read()
                self.assertIn("\n\tunlock: 0\n", engine_text, rel_path)
                self.assertNotRegex(engine_text, r"(?m)^\s*unlock:\s*[1-9]")

    def test_detects_locked_stock_override(self):
        path = os.path.join(
            REPO_ROOT,
            "mod_files_ats",
            "def",
            "vehicle",
            "truck",
            "kenworth.t680",
            "engine",
            "isx12.sii",
        )
        with open(path, encoding="utf-8") as f:
            engine_text = f.read()
        tampered = engine_text.replace("unlock: 0", "unlock: 4", 1)
        errors = validate.check_stock_override_content("kenworth.t680", "isx12.sii", tampered)
        self.assertTrue(errors)
        self.assertTrue(any("unlock must be 0" in error for error in errors))

    def test_docs_list_all_trucks(self):
        docs = (
            "README.md",
            "README.es.md",
            os.path.join("docs", "COMPATIBILITY.md"),
            os.path.join("docs", "COMPATIBILITY.es.md"),
        )
        for doc in docs:
            with open(os.path.join(REPO_ROOT, doc), encoding="utf-8") as f:
                text = f.read()
            for truck in list(mod_spec.ETS2_TRUCKS) + list(mod_spec.ATS_TRUCKS):
                self.assertIn(truck, text, f"{truck} missing in {doc}")

    def test_bilingual_docs_exist(self):
        pairs = (
            ("README.md", "README.es.md"),
            ("CONTRIBUTING.md", "CONTRIBUTING.es.md"),
            ("SECURITY.md", "SECURITY.es.md"),
            ("CODE_OF_CONDUCT.md", "CODE_OF_CONDUCT.es.md"),
            ("CHANGELOG.md", "CHANGELOG.es.md"),
            (os.path.join("docs", "INSTALL.md"), os.path.join("docs", "INSTALL.es.md")),
            (os.path.join("docs", "MONEY.md"), os.path.join("docs", "MONEY.es.md")),
            (os.path.join("docs", "COMPATIBILITY.md"), os.path.join("docs", "COMPATIBILITY.es.md")),
            (os.path.join("docs", "DEVELOPMENT.md"), os.path.join("docs", "DEVELOPMENT.es.md")),
            (os.path.join("docs", "WIKI.md"), os.path.join("docs", "WIKI.es.md")),
        )
        for english, spanish in pairs:
            for path in (english, spanish):
                self.assertTrue(
                    os.path.isfile(os.path.join(REPO_ROOT, path)),
                    f"missing bilingual doc: {path}",
                )


class TestValidation(unittest.TestCase):
    def test_detects_wrong_engine_name(self):
        text = mod_spec.render_engine("kenworth.w900", 500).replace(
            "kenworth.w900", "peterbilt.579"
        )
        errors = validate.check_engine_content("kenworth.w900", 500, text)
        self.assertTrue(errors)

    def test_detects_missing_sound_include(self):
        text = mod_spec.render_engine("daf.xf", 100).replace(
            '\n@include "sound.sui"\n', "\n"
        )
        errors = validate.check_engine_content("daf.xf", 100, text)
        self.assertTrue(errors)

    def test_detects_indented_sound_include(self):
        text = mod_spec.render_engine("daf.xf", 100).replace(
            '\n@include "sound.sui"\n', '\n\t@include "sound.sui"\n'
        )
        errors = validate.check_engine_content("daf.xf", 100, text)
        self.assertTrue(errors)

    def test_rejects_corrupt_package(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "broken.scs")
            with open(path, "w", encoding="utf-8") as f:
                f.write("not a zip file")
            errors, _stats = validate.validate_package(path, "ats", "1.1")
            self.assertTrue(errors)


class TestPackaging(unittest.TestCase):
    def test_packages_build_and_validate(self):
        version = mod_spec.read_version(REPO_ROOT)
        with tempfile.TemporaryDirectory() as tmp:
            outputs = packer.pack_all(base_dir=REPO_ROOT, output_dir=tmp)
            self.assertEqual(len(outputs), 2)
            for game, path in zip(mod_spec.GAMES, outputs):
                self.assertTrue(os.path.isfile(path))
                errors, stats = validate.validate_package(path, game, version)
                self.assertEqual(errors, [], f"{game} package validation failed")
                expected = 599 * len(mod_spec.GAMES[game]["trucks"])
                self.assertEqual(stats["engines"], expected)
                self.assertEqual(
                    stats["stock_engines"],
                    len(validate.stock_override_rel_paths(REPO_ROOT, game)),
                )

    def test_package_contents(self):
        with tempfile.TemporaryDirectory() as tmp:
            outputs = packer.pack_all(base_dir=REPO_ROOT, output_dir=tmp)
            # pack_all builds ETS2 first, then ATS
            ets2_pkg, ats_pkg = outputs
            with zipfile.ZipFile(ets2_pkg) as zipf:
                names = zipf.namelist()
                for required in ("manifest.sii", "description.txt", "mod_icon.jpg"):
                    self.assertIn(required, names)
                self.assertIn(
                    "def/vehicle/truck/daf.xf/engine/eng_100.sii", names
                )
                self.assertFalse(any("/kenworth." in n for n in names))
                self.assertFalse(any(n.endswith(".scs") for n in names))
            with zipfile.ZipFile(ats_pkg) as zipf:
                names = zipf.namelist()
                self.assertIn(
                    "def/vehicle/truck/freightliner.cascadia2019/engine/eng_100.sii",
                    names,
                )
                self.assertIn(
                    "def/vehicle/truck/kenworth.t680/engine/isx12.sii", names
                )
                self.assertIn(
                    "def/vehicle/truck/kenworth.t680/engine/", names
                )
                self.assertIn("def/vehicle/truck/", names)
                with zipfile.ZipFile(ats_pkg) as zipf:
                    stock_text = zipf.read(
                        "def/vehicle/truck/kenworth.t680/engine/isx12.sii"
                    ).decode("utf-8")
                self.assertIn("unlock: 0", stock_text)
                self.assertFalse(any("/daf." in n for n in names))


class TestGenerator(unittest.TestCase):
    def test_generator_reproduces_committed_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            count = generator.generate_game("ats", base_dir=tmp)
            self.assertEqual(count, 599 * len(mod_spec.ATS_TRUCKS))
            sample = os.path.join(
                tmp,
                "mod_files_ats",
                "def",
                "vehicle",
                "truck",
                "kenworth.w900",
                "engine",
                "eng_30000.sii",
            )
            with open(sample, encoding="utf-8") as f:
                generated = f.read().replace("\r\n", "\n")
            committed = os.path.join(
                REPO_ROOT,
                "mod_files_ats",
                "def",
                "vehicle",
                "truck",
                "kenworth.w900",
                "engine",
                "eng_30000.sii",
            )
            with open(committed, encoding="utf-8") as f:
                expected = f.read().replace("\r\n", "\n")
            self.assertEqual(generated, expected)


class TestMoney(unittest.TestCase):
    def test_money_values_scaled(self):
        self.assertEqual(mod_spec.scaled_value("600"), "26880")
        self.assertEqual(mod_spec.scaled_value("0.9"), "40.32")
        self.assertEqual(mod_spec.scaled_value("1.0"), "44.8")
        self.assertEqual(mod_spec.scaled_value("0.67"), "30.016")
        self.assertEqual(mod_spec.scaled_value("0.70"), "31.36")
        self.assertEqual(mod_spec.scaled_value("0.77"), "34.496")
        self.assertEqual(
            mod_spec.expected_money_values("ets2")[
                "driver_cargo_market_revenue_coef_per_km"
            ],
            "31.36",
        )
        self.assertEqual(
            mod_spec.expected_money_values("ats")[
                "driver_cargo_market_revenue_coef_per_km"
            ],
            "34.496",
        )

    def test_money_templates_stock(self):
        for game in mod_spec.MONEY_GAMES:
            self.assertEqual(validate.money_template_errors(REPO_ROOT, game), [], game)

    def test_money_sources_valid(self):
        for game in mod_spec.MONEY_GAMES:
            errors, stats = validate.validate_money_source(REPO_ROOT, game)
            self.assertEqual(errors, [], game)
            self.assertEqual(stats["files"], 1)
            source = os.path.join(
                REPO_ROOT,
                mod_spec.MONEY_GAMES[game]["source_dir"],
                "def",
                "economy_data.sii",
            )
            with open(source, encoding="utf-8") as f:
                text = f.read()
            values, counts = validate.economy_values(text)
            for key, expected in mod_spec.expected_money_values(game).items():
                self.assertEqual(counts[key], 1, f"{game}: {key}")
                self.assertEqual(values[key], expected, f"{game}: {key}")

    def test_money_metadata_valid(self):
        version = mod_spec.read_version(REPO_ROOT)
        self.assertEqual(validate.validate_money_metadata(REPO_ROOT, version), [])

    def test_money_generator_reproduces_committed_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            shutil.copytree(
                os.path.join(REPO_ROOT, "money_templates"),
                os.path.join(tmp, "money_templates"),
            )
            for game in mod_spec.MONEY_GAMES:
                self.assertEqual(
                    money_generator.generate_game(game, base_dir=tmp), 1
                )
                generated = os.path.join(
                    tmp,
                    mod_spec.MONEY_GAMES[game]["source_dir"],
                    "def",
                    "economy_data.sii",
                )
                committed = os.path.join(
                    REPO_ROOT,
                    mod_spec.MONEY_GAMES[game]["source_dir"],
                    "def",
                    "economy_data.sii",
                )
                with open(generated, encoding="utf-8") as f:
                    generated_text = f.read()
                with open(committed, encoding="utf-8") as f:
                    committed_text = f.read()
                self.assertEqual(generated_text, committed_text, game)

    def test_detects_wrong_money_value(self):
        template_text = money_generator.read_template("ats", base_dir=REPO_ROOT)
        text = money_generator.render_economy(template_text, "ats")
        tampered = text.replace(
            "revenue_coef_per_km: 40.32", "revenue_coef_per_km: 9.0"
        )
        errors = validate.check_money_content("ats", tampered, template_text)
        self.assertTrue(errors)
        self.assertTrue(any("revenue_coef_per_km" in error for error in errors))

    def test_money_packages_build_and_validate(self):
        version = mod_spec.read_version(REPO_ROOT)
        with tempfile.TemporaryDirectory() as tmp:
            outputs = packer.pack_money_all(base_dir=REPO_ROOT, output_dir=tmp)
            self.assertEqual(len(outputs), 2)
            for game, path in zip(mod_spec.MONEY_GAMES, outputs):
                self.assertTrue(os.path.isfile(path))
                self.assertTrue(
                    os.path.basename(path).startswith("Power_Extreme_Money_x44.8_")
                )
                errors, stats = validate.validate_money_package(
                    path, game, version, REPO_ROOT
                )
                self.assertEqual(
                    errors, [], f"{game} money package validation failed"
                )
                self.assertEqual(stats["files"], 1)

    def test_money_package_contents(self):
        with tempfile.TemporaryDirectory() as tmp:
            ets2_pkg, ats_pkg = packer.pack_money_all(
                base_dir=REPO_ROOT, output_dir=tmp
            )
            for path in (ets2_pkg, ats_pkg):
                with zipfile.ZipFile(path) as zipf:
                    names = set(zipf.namelist())
                    self.assertEqual(
                        names,
                        {
                            "manifest.sii",
                            "description.txt",
                            "mod_icon.jpg",
                            "def/",
                            "def/economy_data.sii",
                            "def/damage_data.sii",
                        },
                    )


if __name__ == "__main__":
    unittest.main()
