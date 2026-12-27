// Print today's total electricity price for a Swedish municipality.
//
// Usage: node fetch-totalpris.js [slug]    (default: kiruna)
// Slugs: https://elvader.se/api/v1/kommuner.json
// Needs Node 18 or later, and no packages.

async function main() {
  const slug = process.argv[2] ?? "kiruna";
  const response = await fetch(`https://elvader.se/api/v1/kommun/${slug}/today.json`);
  if (!response.ok) throw new Error(`HTTP ${response.status} for "${slug}"`);
  const data = await response.json();

  if (data.status !== "ok") {
    throw new Error(`No prices for ${data.name} right now (status: ${data.status}).`);
  }

  const now = Date.now();
  const current = data.intervals.find(
    (row) => Date.parse(row.time_start) <= now && now < Date.parse(row.time_end),
  );

  console.log(`${data.name} (${data.area}), ${data.date}`);
  if (current) console.log(`Now:     ${current.total_ore_inc_vat.toFixed(2)} öre/kWh`);
  console.log(`Average: ${data.summary.avg_total_ore_inc_vat.toFixed(2)} öre/kWh`);
  console.log("Source: Elväder (https://elvader.se)");
}

main().catch((error) => {
  console.error(error.message);
  process.exitCode = 1;
});
