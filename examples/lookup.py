"""Example lookups against data/iphone-2026.json."""
import json
from collections import defaultdict
from pathlib import Path

data = json.loads((Path(__file__).resolve().parent.parent / "data" / "iphone-2026.json").read_text())
lines = {line["id"]: line for line in data["product_lines"]}
released = [m for m in data["models"] if m["status"] == "released"]

# 1. Apple's view: models grouped by product line
by_line = defaultdict(list)
for m in data["models"]:
    by_line[lines[m["product_line"]]["name"]].append(f'{m["model"]} ({m["status"]})')
print(dict(by_line))
# {'iPhone 18': ['iPhone 18 Pro (released)', ...], 'iPhone Duo': ['iPhone Duo (released)']}

# 2. Carrier view: every released Apple phone in one flat list
carrier_view = [m["model"] for m in released if lines[m["product_line"]]["brand"] == "Apple"]
print(carrier_view)  # ['iPhone 18 Pro', 'iPhone 18 Pro Max', 'iPhone Duo']

# 3. Device identifier (what an app reads) -> marketing name
identifier_to_model = {v["internal_identifier"]: m["model"]
                       for m in released for v in m["regional_hardware_variants"]}
print(identifier_to_model["iPhone19,4"])  # iPhone Duo

# 4. SKU -> details
all_skus = {s["sku"]: s for m in released for lst in m["retail_order_skus"].values() for s in lst}
print(all_skus["MK1H4LL/A"]["description"])  # iPhone Duo 512GB Night Sky

# 5. Model number (printed in the USB-C port) -> regions and SIM type
variants = {v["model_number"]: (m["model"], v) for m in released for v in m["regional_hardware_variants"]}
model, v = variants["A3716"]
print(model, v["regions"], v["sim_type"])
