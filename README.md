# iPhone 2026 dataset

A JSON reference for Apple's 2026 iPhones: the iPhone 18 Pro, iPhone 18 Pro Max and iPhone Duo. It covers regional hardware variants, identifiers, SIM and 5G support, battery capacities, and retail order SKUs. It's built for developers, device-management teams and product people who need to map between Apple's marketing names, model numbers and part numbers.

Data file: [`data/iphone-2026.json`](data/iphone-2026.json) · Last verified: **2026-11-27**

## What's included

| Product line | Model | Status | Regional variants | Retail SKUs |
|---|---|---|---|---|
| iPhone 18 | iPhone 18 Pro | Released 2026-09-18 | A3472, A3713, A3714, A3715 | US (16, all verified), China (16, unverified) |
| iPhone 18 | iPhone 18 Pro Max | Released 2026-09-18 | A3473, A3716, A3717, A3718 | US (16, all verified), China (16, unverified) |
| iPhone 18 | iPhone 18, iPhone 18e | Unreleased (expected early 2027) | — | — |
| iPhone Duo | iPhone Duo (foldable) | Released 2026-10-23 | A3447, A3719, A3720, A3721 | US (8, all verified) |

All three released models were announced together on September 9, 2026.

## Data model

The data is stored flat: one `models` list, where each model points to its product line. That supports both ways people browse phones:

- **Apple's view:** iPhone → product line (iPhone 18, iPhone Duo) → model. Group `models` by `product_line`.
- **Carrier view:** brand Apple → one flat list of phones. Filter `models` by brand.

Facts about a product line (name, brand, category) live once in `product_lines`, not repeated on every model.

## File structure

```
iphone-2026.json
├── catalog: "Apple iPhone 2026"
├── year: 2026
├── audit_metadata
│   ├── last_verified: "2026-11-27"
│   ├── sources: [ URLs ]
│   ├── data_notes: [ caveats for users ]
│   └── audit_notes: [ change log ]
├── product_lines: [ ]
│   ├── { id: "iphone-18",  name: "iPhone 18",  brand: "Apple", category: "iPhone" }
│   └── { id: "iphone-duo", name: "iPhone Duo", brand: "Apple", category: "iPhone" }
└── models: [ ]
    ├── iPhone 18 Pro
    │   ├── product_line: "iphone-18"
    │   ├── status: "released"
    │   ├── announced: "2026-09-09", released: "2026-09-18"
    │   ├── links: { tech_specs, product_page }
    │   ├── display_inches: 6.3
    │   ├── internal_identifiers: ["iPhone19,2"]
    │   ├── colors: [Black, Silver, Glacier, Burgundy]
    │   ├── storage_options: [256GB, 512GB, 1TB, 2TB]
    │   ├── regional_hardware_variants: [ ]
    │   │   ├── A3472  US, Puerto Rico
    │   │   ├── A3713  Canada, Mexico, Japan + 8 more
    │   │   ├── A3714  Global
    │   │   └── A3715  China mainland
    │   │       (each variant has: model_number, emc_number,
    │   │        internal_identifier, regions, sim_type,
    │   │        mmwave_5g, battery_mah, battery_source)
    │   └── retail_order_skus
    │       ├── US_A3472: [ 16 SKUs ]
    │       └── China_A3715: [ 16 SKUs ]
    │           (each SKU has: sku, description, color, storage,
    │            price_usd (US only), verified, note)
    ├── iPhone 18 Pro Max
    │   ├── product_line: "iphone-18"
    │   ├── (same fields as above)
    │   ├── internal_identifiers: ["iPhone19,3", "iPhone19,7"]
    │   ├── regional_hardware_variants: A3473, A3716, A3717, A3718
    │   └── retail_order_skus
    │       ├── US_A3473: [ 16 SKUs ]
    │       └── China_A3718: [ 16 SKUs ]
    ├── iPhone Duo
    │   ├── product_line: "iphone-duo"
    │   ├── status: "released"
    │   ├── announced: "2026-09-09", released: "2026-10-23"
    │   ├── links: { tech_specs, product_page }
    │   ├── form_factor: "Foldable"
    │   ├── display_inches: 7.6 (inner), outer_display_inches: 5.4
    │   ├── internal_identifiers: ["iPhone19,4"]
    │   ├── colors: [Night Sky, Star White]
    │   ├── regional_hardware_variants: A3447, A3719, A3720, A3721
    │   └── retail_order_skus
    │       └── US_A3447: [ 8 SKUs ]
    ├── { model: "iPhone 18",  product_line: "iphone-18", status: "unreleased", expected: "Early 2027" }
    └── { model: "iPhone 18e", product_line: "iphone-18", status: "unreleased", expected: "Early 2027" }
```

SKU lists are named `<market>_<model number>`, so `US_A3473` means "US SKUs for the A3473 hardware".

## Field reference

### Product lines

| Field | Example | Meaning |
|---|---|---|
| `id` | `iphone-duo` | Stable key that models point to |
| `name` | `iPhone Duo` | Apple's product line name |
| `brand`, `category` | `Apple`, `iPhone` | For brand-level (carrier-style) views |

### Models

| Field | Example | Meaning |
|---|---|---|
| `model` | `iPhone Duo` | Marketing name |
| `product_line` | `iphone-duo` | The `id` of its product line |
| `status` | `released` or `unreleased` | Unreleased models only have `expected`; everything else is filled in at launch |
| `announced`, `released` | `2026-09-09`, `2026-10-23` | Announcement and US on-sale dates |
| `form_factor` | `Foldable` | Only set for iPhone Duo |
| `display_inches` | `7.6` | Main display (inner display on iPhone Duo) |
| `outer_display_inches` | `5.4` | Outer display (iPhone Duo only) |
| `links` | `{ "tech_specs": "https://support.apple.com/148588", "product_page": "https://www.apple.com/iphone-duo/" }` | Apple's official tech specs page and product page (released models only) |

The dataset links to Apple's official pages instead of including product images. Apple doesn't offer a public image library, and images on apple.com are copyrighted, so get images through whatever license you have (for example, Apple's affiliate program or a carrier partner agreement).

### Regional hardware variants

| Field | Example | Meaning |
|---|---|---|
| `model_number` | `A3473` | Apple's regulatory model number, printed inside the USB-C port and shown in Settings → General → About. Tap the model number row to switch from the part number to the model number |
| `emc_number` | `9187` | Apple's internal electromagnetic compatibility ID for the hardware, used in regulatory filings. Always 1:1 with the model number |
| `internal_identifier` | `iPhone19,3` | What software sees (for example, the device model string an app reads) |
| `regions` | `["United States", "Puerto Rico"]` | Where this hardware is sold |
| `sim_type` | `Dual eSIM (no physical SIM tray)` | SIM setup |
| `mmwave_5g` | `true` | mmWave 5G support (US variants only) |
| `battery_mah` | `5567` | Battery capacity |
| `battery_source` | `Apple / EU energy label` | Where the battery figure comes from |

### Retail SKUs

| Field | Example | Meaning |
|---|---|---|
| `sku` | `MJW44LL/A` | Apple part number. The suffix is the market: `LL/A` = US, `CH/A` = China, `VC/A` = Canada |
| `description` | `iPhone 18 Pro Max 256GB Black` | Apple's store naming: model, storage, color |
| `color`, `storage` | `Black`, `256GB` | Configuration |
| `price_usd` | `1299` | Apple's unlocked US price (US SKUs only). Carriers may list different prices |
| `verified` | `true` | Whether the SKU number has been confirmed against a retail listing |
| `note` | `Confirmed by retailer listing: SHI; Abt (AT&T)` | Where the confirmation came from, or `Pattern-derived` |

## How the identifiers relate

```
Product line ──1:many──> Model ──1:4──> Model number ──1:1──> EMC number
                                             │
                                             ├──1:many──> TACs (what networks see; not in this dataset)
                                             │
                                             └──1:many──> Countries ──1:N──> Retail SKUs
                                                                       (colors × storage)
```

- **Identifiers run one generation ahead of marketing names.** The iPhone 18 Pro is `iPhone19,x` and the iPhone 17 Pro was `iPhone18,x`. The identifier counts Apple's internal hardware generations, not product names.
- **The US iPhone 18 Pro Max has its own identifier** (`iPhone19,3`) because it uses different modem hardware (Qualcomm, with mmWave). The other three Pro Max variants share `iPhone19,7` and Apple's C2 modem.
- **iPhone Duo uses one identifier everywhere** (`iPhone19,4`). It's eSIM-only in every region, and only the US model has mmWave.
- **One model number can have several sets of SKUs.** A3713 is one piece of hardware sold in 11 countries, but each country has its own part numbers. This dataset lists US SKUs for all models and China SKUs for the iPhone 18 Pro models.

## Usage examples

```python
# Python: Apple's view vs carrier view
import json
data = json.load(open("data/iphone-2026.json"))
lines = {l["id"]: l for l in data["product_lines"]}

# Apple's view: group by product line
for line_id, line in lines.items():
    print(line["name"], [m["model"] for m in data["models"] if m["product_line"] == line_id])

# Carrier view: flat list of released Apple phones
print([m["model"] for m in data["models"]
       if m["status"] == "released" and lines[m["product_line"]]["brand"] == "Apple"])
```

```js
// JavaScript: device identifier -> marketing name
const data = require("./data/iphone-2026.json");
const lookup = Object.fromEntries(data.models
  .filter(m => m.status === "released")
  .flatMap(m => m.regional_hardware_variants.map(v => [v.internal_identifier, m.model])));
lookup["iPhone19,4"]; // "iPhone Duo"
```

More examples (SKU lookup, model number lookup) are in [`examples/`](examples/).

## How reliable is the data?

| Data | Source | Confidence |
|---|---|---|
| Colors, storage, displays, US prices | Apple | High |
| Model numbers, regions | Apple (Identify your iPhone model) | High |
| Identifiers | EveryMac, The Apple Wiki | High |
| EMC numbers, SIM types | EveryMac (marked provisional there) | Medium |
| Nano-SIM and iPhone Duo battery capacities | Apple / EU energy labels | High |
| eSIM-only iPhone 18 Pro/Pro Max battery capacities | iFixit teardowns, matching China 3C filings | High |
| US SKUs (40) | Retailer listings (Abt, Best Buy, SHI, Provantage) | High, all verified |
| China SKUs, iPhone 18 Pro/Pro Max (32) | Apple's naming pattern | Low, unverified |

Notes:
- US SKUs were confirmed against retailer listings for AT&T models, which use the same `LL/A` part numbers as unlocked phones. AT&T's and T-Mobile's own websites don't show Apple part numbers.
- The full source list and change history are in `audit_metadata` inside the JSON, and in [CHANGELOG.md](CHANGELOG.md).

## Validation

```bash
python3 scripts/validate.py
```

Checks that the JSON parses and is internally consistent: every model points to a real product line, released models have all required fields, model numbers and SKUs are unique, each SKU list covers every color and storage combination, and descriptions match. A GitHub Actions workflow runs it on every push and pull request.

## Contributing

Corrections are welcome. Please include a source link for any change.

**When an unreleased model launches:** change its `status` to `released` and fill in the same fields as the other released models.

**Helping verify China SKUs:** If you find an A3715 or A3718 SKU on a Chinese retailer or Apple's China store, open a pull request that sets `verified` to `true` and puts the source in `note`.

**TACs:** Official TAC data comes from the GSMA Device Database, which is licensed and can't be republished here. If you own one of these phones, you can contribute the **first 8 digits only** of your IMEI along with the model number (tap the Model Number row in Settings → General → About to see it). Never post a full IMEI, since it identifies your specific phone.

## License

TODO: choose a license before publishing (for example, CC BY 4.0 for the data).
