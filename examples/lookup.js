// Example lookups against data/iphone-2026.json (Node.js)
const data = require("../data/iphone-2026.json");
const lines = Object.fromEntries(data.product_lines.map(l => [l.id, l]));
const released = data.models.filter(m => m.status === "released");

// 1. Apple's view: models grouped by product line
const byLine = {};
for (const m of data.models) {
  const line = lines[m.product_line].name;
  (byLine[line] ??= []).push(`${m.model} (${m.status})`);
}
console.log(byLine);

// 2. Carrier view: every released Apple phone in one flat list
console.log(released.filter(m => lines[m.product_line].brand === "Apple").map(m => m.model));
// [ 'iPhone 18 Pro', 'iPhone 18 Pro Max', 'iPhone Duo' ]

// 3. Device identifier (what an app reads) -> marketing name
const identifierToModel = Object.fromEntries(
  released.flatMap(m => m.regional_hardware_variants.map(v => [v.internal_identifier, m.model]))
);
console.log(identifierToModel["iPhone19,4"]); // iPhone Duo

// 4. SKU -> details
const allSkus = released.flatMap(m => Object.values(m.retail_order_skus).flat());
console.log(allSkus.find(s => s.sku === "MK1H4LL/A").description); // iPhone Duo 512GB Night Sky
