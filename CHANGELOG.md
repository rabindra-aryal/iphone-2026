# Changelog

## 2026-11-27 (official links)

- Added `links` to every released model: `tech_specs` (Apple Support tech specs page) and `product_page` (apple.com product page).
- No image URLs: Apple has no public product image library, and apple.com images are copyrighted.
- Validator now requires `links` with https URLs on released models.

## 2026-11-27 (restructure + iPhone Duo)

- Renamed the data file to `data/iphone-2026.json`.
- New structure: a `product_lines` list (iPhone 18, iPhone Duo) and a flat `models` list where each model points to its line via `product_line`. Supports both Apple's view (group by line) and a carrier view (flat list by brand).
- Every model now has `status` (`released` or `unreleased`), `announced` and `released`. The unreleased iPhone 18 and iPhone 18e moved into `models` with status `unreleased`.
- Top-level `lineup`, `announced`, `released` and `unreleased_models` replaced by `catalog` and `year`.
- Added iPhone Duo: 4 regional variants (A3447, A3719, A3720, A3721), identifier iPhone19,4, Night Sky and Star White, 256GB to 2TB, 4,883 mAh battery (EU energy label, same worldwide), `form_factor` and `outer_display_inches`.
- Added 8 US iPhone Duo SKUs with US prices, all verified against Abt AT&T listings.
- eSIM-only iPhone 18 Pro/Pro Max battery source upgraded to iFixit teardowns (values unchanged).
- Validator and examples updated for the new structure.

## 2026-11-27 (initial upload)

- iPhone 18 Pro and iPhone 18 Pro Max: 8 regional variants with model numbers, EMC numbers, identifiers, regions, SIM types, mmWave support and battery capacities.
- 64 retail SKUs (US and China), each with description, color and storage; US SKUs also include the unlocked price.
- All 32 US SKUs verified against retailer listings (Abt, Best Buy, SHI, Provantage). China SKUs unverified.
- iPhone 18 and iPhone 18e listed as unreleased (expected early 2027).
