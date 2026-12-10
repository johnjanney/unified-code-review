// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
"use strict";
const fs = require("fs");
const path = require("path");

let table = null;

function load() {
  if (!table) table = JSON.parse(fs.readFileSync(path.join(__dirname, "data", "wmi.json"), "utf8"));
  return table;
}

/** Decode the manufacturer from the first three characters of a VIN (the WMI). */
function decodeVin(vin) {
  if (typeof vin !== "string" || vin.length !== 17) return null;
  const entry = load()[vin.slice(0, 3)];
  return entry ? { make: entry.make, model: entry.model || null, country: entry.country } : null;
}

module.exports = { decodeVin };
