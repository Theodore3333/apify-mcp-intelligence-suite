// Zero-dependency Node.js 18+ example calling any Actor in the suite synchronously
const token = process.env.APIFY_TOKEN;
if (!token) {
  console.error('Set APIFY_TOKEN first: export APIFY_TOKEN=apify_api_xxxxx');
  process.exit(1);
}

const actorId = process.env.ACTOR_ID || 'theo_12134~crypto-perp-options-radar';
const input = {
  mode: 'arbitrage',
  minArbAprPct: 15,
  maxArbOpportunities: 10,
};

const url = `https://api.apify.com/v2/acts/${actorId}/run-sync-get-dataset-items?token=${encodeURIComponent(token)}`;
const res = await fetch(url, {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify(input),
});

if (!res.ok) {
  throw new Error(`Apify API error: ${res.status} ${await res.text()}`);
}

const items = await res.json();
console.log(`Received ${items.length} records:`);
console.log(JSON.stringify(items.slice(0, 3), null, 2));
