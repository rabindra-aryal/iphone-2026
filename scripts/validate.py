#!/usr/bin/env python3
"""Validate data/iphone-18-lineup.json for structure and internal consistency."""
import json
import sys
from pathlib import Path

PATH = Path(__file__).resolve().parent.parent / "data" / "iphone-18-lineup.json"
VARIANT_FIELDS = {"model_number", "emc_number", "internal_identifier", "regions",
                  "sim_type", "mmwave_5g", "battery_mah", "battery_source"}
SKU_FIELDS = {"sku", "description", "color", "storage", "verified", "note"}

errors = []


def check(cond, msg):
    if not cond:
        errors.append(msg)


def main():
    try:
        data = json.loads(PATH.read_text())
    except json.JSONDecodeError as e:
        print(f"FAIL: invalid JSON: {e}")
        return 1

    for key in ("lineup", "announced", "released", "audit_metadata", "unreleased_models", "models"):
        check(key in data, f"missing top-level key: {key}")

    seen_skus = set()
    for m in data.get("models", []):
        name = m.get("model", "?")
        variants = m.get("regional_hardware_variants", [])
        check(len(variants) == 4, f"{name}: expected 4 variants, found {len(variants)}")
        model_numbers = set()
        for v in variants:
            missing = VARIANT_FIELDS - v.keys()
            check(not missing, f"{name} {v.get('model_number')}: missing {sorted(missing)}")
            check(v.get("internal_identifier") in m.get("internal_identifiers", []),
                  f"{name} {v.get('model_number')}: identifier not listed in internal_identifiers")
            model_numbers.add(v.get("model_number"))

        combos = {(c, s) for c in m.get("colors", []) for s in m.get("storage_options", [])}
        for list_name, skus in m.get("retail_order_skus", {}).items():
            mn = list_name.split("_", 1)[-1]
            check(mn in model_numbers, f"{name}: SKU list {list_name} references unknown model number {mn}")
            check(len(skus) == len(combos), f"{name} {list_name}: expected {len(combos)} SKUs, found {len(skus)}")
            got = {(s.get("color"), s.get("storage")) for s in skus}
            check(got == combos, f"{name} {list_name}: color/storage combinations incomplete or wrong")
            for s in skus:
                missing = SKU_FIELDS - s.keys()
                check(not missing, f"{name} {list_name} {s.get('sku')}: missing {sorted(missing)}")
                check(s.get("sku") not in seen_skus, f"duplicate SKU: {s.get('sku')}")
                seen_skus.add(s.get("sku"))
                expected = f"{name} {s.get('storage')} {s.get('color')}"
                check(s.get("description") == expected,
                      f"{s.get('sku')}: description '{s.get('description')}' should be '{expected}'")
                check(isinstance(s.get("verified"), bool), f"{s.get('sku')}: verified must be true/false")
                if list_name.startswith("US_"):
                    check(isinstance(s.get("price_usd"), int), f"{s.get('sku')}: US SKU missing price_usd")

    if errors:
        print(f"FAIL: {len(errors)} problem(s)")
        for e in errors:
            print(f"  - {e}")
        return 1
    verified = sum(1 for m in data["models"] for l in m["retail_order_skus"].values() for s in l if s["verified"])
    print(f"OK: {len(data['models'])} models, {len(seen_skus)} SKUs ({verified} verified)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
