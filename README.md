# iPhone 18 lineup dataset

A JSON reference for the iPhone 18 Pro and iPhone 18 Pro Max: regional hardware variants, identifiers, SIM and 5G support, battery capacities, and retail order SKUs. It's built for developers, device-management teams and product people who need to map between Apple's marketing names, model numbers and part numbers.

Last verified: **2026-11-27**

## What's included

| Model | Regional variants | Retail SKUs |
|---|---|---|
| iPhone 18 Pro | A3472, A3713, A3714, A3715 | US (16, all verified), China (16, unverified) |
| iPhone 18 Pro Max | A3473, A3716, A3717, A3718 | US (16, all verified), China (16, unverified) |
| iPhone 18, iPhone 18e | Not released yet (expected early 2027) | — |

iPhone Duo (announced the same day) is not included, since it isn't part of the iPhone 18 family.

## File structure

```
iphone-18-lineup.json
├── lineup: "iPhone 18"
├── announced: "2026-09-09"
├── released: "2026-09-18"
├── audit_metadata
│   ├── last_verified: "2026-11-27"
│   ├── sources: [ URLs ]
│   ├── data_notes: [ caveats for users ]
│   └── audit_notes: [ change log ]
├── unreleased_models: [ ]
│   ├── { model: "iPhone 18",  status: "Unreleased (expected early 2027)" }
│   └── { model: "iPhone 18e", status: "Unreleased (expected early 2027)" }
└── models: [ ]
    ├── [0] iPhone 18 Pro
    │   ├── model: "iPhone 18 Pro"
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
    └── [1] iPhone 18 Pro Max
        ├── (same fields as above)
        ├── internal_identifiers: ["iPhone19,3", "iPhone19,7"]
        ├── regional_hardware_variants: A3473, A3716, A3717, A3718
        └── retail_order_skus
            ├── US_A3473: [ 16 SKUs ]
            └── China_A3718: [ 16 SKUs ]
```

SKU lists are named `<market>_<model number>`, so `US_A3473` means "US SKUs for the A3473 hardware".

## Field reference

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
| `battery_source` | `China 3C filing (not confirmed by Apple)` | Where the battery figure comes from |

### Retail SKUs

| Field | Example | Meaning |
|---|---|---|
| `sku` | `MJW44LL/A` | Apple part number. The suffix is the market: `LL/A` = US, `CH/A` = China, `VC/A` = Canada |
| `description` | `iPhone 18 Pro Max 256GB Black` | Apple's store naming: model, storage, color |
| `color`, `storage` | `Black`, `256GB` | Configuration |
| `price_usd` | `1299` | Apple's unlocked US price (US SKUs only) |
| `verified` | `true` | Whether the SKU number has been confirmed against a retail listing |
| `note` | `Confirmed by retailer listing: SHI; Abt (AT&T)` | Where the confirmation came from, or `Pattern-derived` |

## How the identifiers relate

```
Model ──1:4──> Model number ──1:1──> EMC number
                    │
                    ├──1:many──> TACs (what networks see; not in this dataset)
                    │
                    └──1:many──> Countries ──1:16──> Retail SKUs
                                              (4 colors × 4 storage)
```

- **Identifiers run one generation ahead of marketing names.** The iPhone 18 Pro is `iPhone19,x` and the iPhone 17 Pro was `iPhone18,x`. The identifier counts Apple's internal hardware generations, not product names.
- **The US Pro Max has its own identifier** (`iPhone19,3`) because it uses different modem hardware (Qualcomm, with mmWave). The other three Pro Max variants share `iPhone19,7` and Apple's C2 modem.
- **One model number can have several sets of SKUs.** A3713 is one piece of hardware sold in 11 countries, but each country has its own part numbers. This dataset only lists US and China SKUs.

## Usage examples

```js
// JavaScript: find a SKU
const data = require("./data/iphone-18-lineup.json");
const sku = data.models
  .flatMap(m => Object.values(m.retail_order_skus).flat())
  .find(s => s.sku === "MJW44LL/A");
// → { sku: "MJW44LL/A", description: "iPhone 18 Pro Max 256GB Black", ... }
```

```python
# Python: map an internal identifier to a marketing name
import json
data = json.load(open("data/iphone-18-lineup.json"))
lookup = {v["internal_identifier"]: m["model"]
          for m in data["models"] for v in m["regional_hardware_variants"]}
lookup["iPhone19,7"]  # → "iPhone 18 Pro Max"
```

More examples are in [`examples/`](examples/).

## How reliable is the data?

| Data | Source | Confidence |
|---|---|---|
| Colors, storage, display, US prices | Apple | High |
| Model numbers, regions | Apple, EveryMac | High |
| Identifiers | EveryMac, The Apple Wiki | High |
| EMC numbers, SIM types | EveryMac (marked provisional there) | Medium |
| Nano-SIM battery capacities | Apple / EU energy labels | High |
| eSIM-only battery capacities | China 3C regulatory filings | Medium, not confirmed by Apple |
| US SKUs (32) | Retailer listings (Abt, Best Buy, SHI, Provantage) | High, all verified |
| China SKUs (32) | Apple's naming pattern | Low, unverified |

Notes:
- US SKUs were confirmed against retailer listings for AT&T models, which use the same `LL/A` part numbers as unlocked phones. AT&T's and T-Mobile's own websites don't show Apple part numbers. Verizon and T-Mobile versions are expected to match but haven't been checked.
- The full source list and change history are in `audit_metadata` inside the JSON, and in [CHANGELOG.md](CHANGELOG.md).

## Validation

```bash
python3 scripts/validate.py
```

Checks that the JSON parses and is internally consistent: 4 variants per model, 16 unique SKUs per list covering every color and storage combination, descriptions matching the color and storage, and the required fields present. A GitHub Actions workflow runs it on every push and pull request.

## Contributing

Corrections are welcome. Please include a source link for any change.

**Helping verify China SKUs:** If you find an A3715 or A3718 SKU on a Chinese retailer or Apple's China store, open a pull request that sets `verified` to `true` and puts the source in `note`.

**TACs:** Official TAC data comes from the GSMA Device Database, which is licensed and can't be republished here. If you own an iPhone 18 Pro or Pro Max, you can contribute the **first 8 digits only** of your IMEI along with the model number. Never post a full IMEI, since it identifies your specific phone.

## License

TODO: choose a license before publishing (for example, CC BY 4.0 for the data).
