# Contributing to Antigravity Engines

**🇬🇧 English** · [🇪🇸 Español](CONTRIBUTING.es.md)

Thank you for considering a contribution! This guide explains how to report problems and how to prepare a change.

## Reporting bugs

- Open an issue with the **Bug report** form.
- Include the game (ETS2 or ATS), game version, mod version, truck and engine HP.
- Attach the relevant lines of `game.log.txt` if the game shows errors.
- Explain the steps to reproduce the problem.

## Suggesting features

- Open an issue with the **Feature request** form.
- Say if the idea is for ETS2, ATS, both games or the repository scripts.

## Development setup

You only need Python 3.9+ and Git. No external packages are required.

```bash
git clone https://github.com/jpscalero/ets2-antigravity-engines-extreme.git
cd ets2-antigravity-engines-extreme
python -m unittest discover -s tests -v
python scripts/validate.py
```

## Making changes

1. Fork the repository and create a branch for your change.
2. Edit `scripts/mod_spec.py` for truck lists, engine ranges or the engine template. Do not edit the generated `.sii` files by hand.
3. Run `python scripts/generator.py` to regenerate the engine files.
4. Update `README.md` and `docs/COMPATIBILITY.md` if you add, remove or rename a truck.
5. Run all checks before you commit:

   ```bash
   python -m unittest discover -s tests -v
   python scripts/validate.py
   python scripts/packer.py
   python scripts/validate.py --packages
   ```

6. Do not commit `.scs` files. They are ignored by Git and are built by the release workflow.
7. Open a pull request and complete the checklist in the template.

## Code style

- Python: 4 spaces, clear names, no third-party dependencies.
- Keep `scripts/mod_spec.py` as the single source of truth.
- Let the generator write the engine files. Line endings are handled by `.gitattributes`.
- Update `CHANGELOG.md` for user-visible changes.

## Compatibility

- Changes must stay compatible with **ETS2 v1.58+** and **ATS v1.58+**.
- Internal truck names must match the game files. Check [docs/COMPATIBILITY.md](docs/COMPATIBILITY.md).

---
*Happy modding!*
