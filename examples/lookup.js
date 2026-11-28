// Example lookups against data/iphone-18-lineup.json (Node.js)
const data = require("../data/iphone-18-lineup.json");

// 1. Map a device identifier (what apps read) to the marketing name
const identifierToModel = Object.fromEntries(
  data.models.flatMap(m =>
    m.regional_hardware_variants.map(v => [v.internal_identifier, m.model])
  )
);
console.log(identifierToModel["iPhone19,7"]); // iPhone 18 Pro Max

// 2. Find a SKU
const allSkus = data.models.flatMap(m => Object.values(m.retail_order_skus).flat());
const sku = allSkus.find(s => s.sku === "MJW44LL/A");
console.log(sku.description); // iPhone 18 Pro Max 256GB Black

// 3. Every eSIM-only variant
const esimOnly = data.models.flatMap(m =>
  m.regional_hardware_variants
    .filter(v => v.sim_type.startsWith("Dual eSIM"))
    .map(v => `${m.model} ${v.model_number}`)
);
console.log(esimOnly);
