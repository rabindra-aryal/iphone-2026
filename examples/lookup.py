"""Example lookups against data/iphone-18-lineup.json."""
import json
from pathlib import Path

data = json.loads((Path(__file__).resolve().parent.parent / "data" / "iphone-18-lineup.json").read_text())

# 1. Map a device identifier (what apps read) to the marketing name
identifier_to_model = {
    v["internal_identifier"]: m["model"]
    for m in data["models"]
    for v in m["regional_hardware_variants"]
}
print(identifier_to_model["iPhone19,7"])  # iPhone 18 Pro Max

# 2. Look up a model number (printed in the USB-C port)
variants = {v["model_number"]: (m["model"], v) for m in data["models"] for v in m["regional_hardware_variants"]}
model, v = variants["A3716"]
print(model, v["regions"], v["sim_type"])

# 3. Find a SKU
all_skus = {s["sku"]: s for m in data["models"] for lst in m["retail_order_skus"].values() for s in lst}
print(all_skus["MJW44LL/A"]["description"])  # iPhone 18 Pro Max 256GB Black

# 4. List only verified SKUs
verified = [s["sku"] for s in all_skus.values() if s["verified"]]
print(f"{len(verified)} verified SKUs")
