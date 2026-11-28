#!/usr/bin/env python3
"""Validate data/iphone-2026.json for structure and internal consistency."""
import json
import sys
from pathlib import Path

PATH = Path(__file__).resolve().parent.parent / "data" / "iphone-2026.json"
LINE_FIELDS = {"id", "name", "brand", "category"}
VARIANT_FIELDS = {"model_number", "emc_number", "internal_identifier", "regions",
                  "sim_type", "mmwave_5g", "battery_mah", "battery_source"}
SKU_FIELDS = {"sku", "description", "color", "storage", "verified", "note"}
RELEASED_FIELDS = {"announced", "released", "internal_identifiers", "colors",
                   "storage_options", "regional_hardware_variants", "retail_order_skus", "links"}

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

    for key in ("catalog", "year", "audit_metadata", "product_lines", "models"):
        check(key in data, f"missing top-level key: {key}")

    line_ids = set()
    for line in data.get("product_lines", []):
        missing = LINE_FIELDS - line.keys()
        check(not missing, f"product line {line.get('id')}: missing {sorted(missing)}")
        check(line.get("id") not in line_ids, f"duplicate product line id: {line.get('id')}")
        line_ids.add(line.get("id"))

    seen_models, seen_skus, seen_variants = set(), set(), set()
    used_lines = set()
    for m in data.get("models", []):
        name = m.get("model", "?")
        check(name not in seen_models, f"duplicate model: {name}")
        seen_models.add(name)
        check(m.get("product_line") in line_ids, f"{name}: unknown product_line '{m.get('product_line')}'")
        used_lines.add(m.get("product_line"))
        status = m.get("status")
        check(status in ("released", "unreleased"), f"{name}: status must be 'released' or 'unreleased'")
        if status != "released":
            continue

        missing = RELEASED_FIELDS - m.keys()
        check(not missing, f"{name}: missing {sorted(missing)}")
        links = m.get("links", {})
        for key in ("tech_specs", "product_page"):
            check(str(links.get(key, "")).startswith("https://"), f"{name}: links.{key} must be an https URL")
        variants = m.get("regional_hardware_variants", [])
        model_numbers = set()
        for v in variants:
            mn = v.get("model_number")
            missing = VARIANT_FIELDS - v.keys()
            check(not missing, f"{name} {mn}: missing {sorted(missing)}")
            check(v.get("internal_identifier") in m.get("internal_identifiers", []),
                  f"{name} {mn}: identifier not listed in internal_identifiers")
            check(mn not in seen_variants, f"duplicate model number: {mn}")
            seen_variants.add(mn)
            model_numbers.add(mn)

        combos = {(c, s) for c in m.get("colors", []) for s in m.get("storage_options", [])}
        for list_name, skus in m.get("retail_order_skus", {}).items():
            mn = list_name.split("_", 1)[-1]
            check(mn in model_numbers, f"{name}: SKU list {list_name} references unknown model number {mn}")
            check(len(skus) == len(combos), f"{name} {list_name}: expected {len(combos)} SKUs, found {len(skus)}")
            got = {(s.get("color"), s.get("storage")) for s in skus}
            check(got == combos, f"{name} {list_name}: color/storage combinations incomplete or wrong")
            for s in skus:
                sku = s.get("sku")
                missing = SKU_FIELDS - s.keys()
                check(not missing, f"{name} {list_name} {sku}: missing {sorted(missing)}")
                check(sku not in seen_skus, f"duplicate SKU: {sku}")
                seen_skus.add(sku)
                expected = f"{name} {s.get('storage')} {s.get('color')}"
                check(s.get("description") == expected,
                      f"{sku}: description '{s.get('description')}' should be '{expected}'")
                check(isinstance(s.get("verified"), bool), f"{sku}: verified must be true/false")
                if list_name.startswith("US_"):
                    check(isinstance(s.get("price_usd"), int), f"{sku}: US SKU missing price_usd")

    for line_id in line_ids - used_lines:
        errors.append(f"product line {line_id} has no models")

    if errors:
        print(f"FAIL: {len(errors)} problem(s)")
        for e in errors:
            print(f"  - {e}")
        return 1
    released = [m for m in data["models"] if m["status"] == "released"]
    verified = sum(1 for m in released for l in m["retail_order_skus"].values() for s in l if s["verified"])
    print(f"OK: {len(line_ids)} product lines, {len(data['models'])} models "
          f"({len(released)} released), {len(seen_skus)} SKUs ({verified} verified)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
