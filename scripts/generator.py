import os
import logging

# ==========================================
# ANTIGRAVITY ENGINE SYSTEMS - GENERATOR V1.0
# ==========================================

logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
logger = logging.getLogger("Antigravity_Engine_Auditor")

# Native ETS2 Trucks v1.58
TRUCKS = [
    {"internal": "daf.2021", "display": "DAF 2021"},
    {"internal": "daf.xd", "display": "DAF XD"},
    {"internal": "daf.xf", "display": "DAF XF"},
    {"internal": "daf.xf_euro6", "display": "DAF XF Euro 6"},
    {"internal": "iveco.hiway", "display": "Iveco Hi-Way"},
    {"internal": "iveco.stralis", "display": "Iveco Stralis"},
    {"internal": "iveco.sway", "display": "Iveco S-Way"},
    {"internal": "man.tgx", "display": "MAN TGX"},
    {"internal": "man.tgx_euro6", "display": "MAN TGX Euro 6"},
    {"internal": "man.tgx_2020", "display": "MAN TGX 2020"},
    {"internal": "mercedes.actros", "display": "Mercedes Actros"},
    {"internal": "mercedes.actros2014", "display": "Mercedes Actros 2014"},
    {"internal": "renault.magnum", "display": "Renault Magnum"},
    {"internal": "renault.premium", "display": "Renault Premium"},
    {"internal": "renault.t", "display": "Renault T"},
    {"internal": "scania.r", "display": "Scania R"},
    {"internal": "scania.streamline", "display": "Scania Streamline"},
    {"internal": "scania.r_2016", "display": "Scania R 2016"},
    {"internal": "scania.s_2016", "display": "Scania S 2016"},
    {"internal": "volvo.fh16", "display": "Volvo FH16"},
    {"internal": "volvo.fh16_2012", "display": "Volvo FH16 2012"}
]

ENGINE_TEMPLATE = """SiiNunit
{{
accessory_engine_data : eng_{hp}.{truck}.engine
{{
	name: "Antigravity {hp} HP Extreme"
	price: {price}
	unlock: 0
	info[]: "{hp} @@hp@@ ({torque} @@nm@@)"
	icon: "engine_01"

	torque: {torque}
	volume: 18.0

	# Specialized High-Torque Curve for Stability
	torque_curve[]: (300, 0)
	torque_curve[]: (440, 0.2)
	torque_curve[]: (1000, 1)
	torque_curve[]: (1500, 1)
	torque_curve[]: (2100, 0.8)
	torque_curve[]: (2500, 0)

	rpm_idle: 650
	rpm_limit: 2500
	rpm_range_power: (1100, 1600)
	rpm_range_engine_brake: (1500, 2500)
	engine_brake: 3.0
	resistance_torque: 500
}}
}}
"""

def run_generator():
    base_dir = "mod_files/def/vehicle/truck"
    hp_start = 100
    hp_end = 30000
    hp_step = 50
    
    total_files = 0
    
    for truck in TRUCKS:
        truck_name = truck["internal"]
        target_dir = os.path.join(base_dir, truck_name, "engine")
        os.makedirs(target_dir, exist_ok=True)
        
        for hp in range(hp_start, hp_end + hp_step, hp_step):
            torque = int(hp * 4.8) # Standardized ratio for this mod
            price = 1000 + (hp // 10)
            
            content = ENGINE_TEMPLATE.format(
                hp=hp,
                truck=truck_name,
                torque=torque,
                price=price
            )
            
            file_path = os.path.join(target_dir, f"eng_{hp}.sii")
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(content)
            total_files += 1
            
    logger.info(f"Generated {total_files} engine files across {len(TRUCKS)} trucks.")

if __name__ == "__main__":
    run_generator()
