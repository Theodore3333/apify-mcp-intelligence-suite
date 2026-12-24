# Apify MCP Intelligence Suite — 6 Zero-Proxy Real-Time Data Tools for AI Agents

[![MCP Compatible](https://img.shields.io/badge/MCP-Compatible-blue)](https://mcp.apify.com)
[![Apify Store](https://img.shields.io/badge/Apify-Store%20Creator-00B386)](https://apify.com/theo_12134)
[![Zero Proxy](https://img.shields.io/badge/Architecture-Zero--Proxy%20Fast%20JSON-brightgreen)](#included-mcp-actors)
[![Pricing](https://img.shields.io/badge/Pricing-Pay%20Per%20Event%20(%240%20Start)-orange)](#pricing)

[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-theodore3333-apify-mcp-intelligence-suite-459a9851/badge.svg)](https://www.tensorblock.co/mcp/servers/github-theodore3333-apify-mcp-intelligence-suite-459a9851)

Production-ready **Model Context Protocol (MCP)** data tools hosted on **Apify**, engineered specifically for **Claude Desktop, Cursor, Windsurf, VS Code, LangGraph, Clay, and n8n**.

Every tool in this suite is designed around **AI-agent ergonomics**:
- **Zero-proxy & zero-API-key** (direct public APIs, DNS/TLS, or clean structured endpoints — sub-10s execution)
- **Compact, typed JSON + `OUTPUT_SUMMARY`** (won't overflow your LLM context window)
- **Pay-Per-Event with `$0.00` cold start** (pay only for emitted records; no monthly subscriptions)

---

## Included Public MCP Actors

| Tool | Category | What It Returns | Apify Store |
| --- | --- | --- | --- |
| **Prediction Markets Intelligence** | Finance / Trading | Live **Polymarket & Kalshi** odds, real-time whale trades (Data API v2), and cross-platform arbitrage spreads | [Open Actor](https://apify.com/theo_12134/prediction-markets-intelligence) |
| **Crypto Perp Funding & Options Radar** | Crypto / Quant | Live perpetual funding APR & delta-neutral arbitrage across **Hyperliquid, Kraken Futures, dYdX v4, KuCoin & Gate.io** + **Deribit BTC/ETH** options IV skew | [Open Actor](https://apify.com/theo_12134/crypto-perp-options-radar) |
| **B2B Domain Outbound Audit** | Sales / SEO / GEO | Browserless bulk domain audit: **SPF/DKIM/DMARC** grades, **`/llms.txt` & AI bot `robots.txt` GEO score**, JSON-LD, SSL expiry, ad pixels, tech stack & cold-email pitch angles | [Open Actor](https://apify.com/theo_12134/b2b-outbound-readiness-enricher) |
| **Global GovCon & Tenders Radar** | B2G / Enterprise | Unified **USASpending**, **UK Find a Tender (OCDS)** & **AusTender (OCDS)** public tenders + high-value **expiring federal contracts** ready for re-compete | [Open Actor](https://apify.com/theo_12134/global-govcon-tenders-radar) |
| **App Store Negative Review & Pain-Point Miner** | Product / SaaS | Apple App Store **1–3★ review mining**, auto-classified into 7 pain-point buckets (paywall, crashes, sync/login, missing features, UX) + **Micro-SaaS opportunity scores** | [Open Actor](https://apify.com/theo_12134/app-pain-point-review-miner) |
| **Google Maps Business Scraper** | Local Lead Gen | Structured Google Maps business leads: ratings, reviews, phones, websites, emails, GPS coordinates, hours, lead scores & tags | [Open Actor](https://apify.com/theo_12134/google-maps-scraper) |

*(Upcoming additions: **OSS Supply Chain Security Radar** — OSV + CISA KEV + FIRST EPSS — and **Tech Hiring & Buying-Intent Radar** — Greenhouse, Ashby & Lever ATS.)*

---

## Quick Start: Connect via Apify MCP (`mcp.apify.com`)

Get your free Apify API token from [Apify Console → Integrations](https://console.apify.com/settings/integrations), then add the config below to **Claude Desktop**, **Cursor** (`.cursor/mcp.json`), or **Windsurf**.

### Connect All 6 Tools at Once

```json
{
  "mcpServers": {
    "apify-intelligence-suite": {
      "url": "https://mcp.apify.com/?actors=theo_12134/prediction-markets-intelligence,theo_12134/crypto-perp-options-radar,theo_12134/b2b-outbound-readiness-enricher,theo_12134/global-govcon-tenders-radar,theo_12134/app-pain-point-review-miner,theo_12134/google-maps-scraper",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

Or connect a **single vertical tool** (recommended for tighter tool context):

- **Prediction Markets**: `https://mcp.apify.com/?actors=theo_12134/prediction-markets-intelligence`
- **Crypto Perps & Deribit Options**: `https://mcp.apify.com/?actors=theo_12134/crypto-perp-options-radar`
- **B2B Domain DMARC + AI GEO Audit**: `https://mcp.apify.com/?actors=theo_12134/b2b-outbound-readiness-enricher`
- **US / UK / AU GovCon Tenders**: `https://mcp.apify.com/?actors=theo_12134/global-govcon-tenders-radar`
- **App Store Pain-Point Miner**: `https://mcp.apify.com/?actors=theo_12134/app-pain-point-review-miner`
- **Google Maps Leads**: `https://mcp.apify.com/?actors=theo_12134/google-maps-scraper`

Ready-to-copy config files are included in [`configs/`](./configs/).

---

## Example AI Agent Prompts

### Trading & Quant Research
- *"Scan Polymarket and Kalshi for active prediction markets with cross-platform arbitrage spreads and recent whale trades."*
- *"Find delta-neutral perpetual funding rate arbitrage spreads above 15% APR across Hyperliquid, Kraken, dYdX, KuCoin, and Gate.io, and check Deribit BTC/ETH ATM IV skew."*

### B2B Outbound Sales & Agencies
- *"Audit these 15 B2B SaaS domains for missing DMARC enforcement, missing `/llms.txt`, blocked AI bots, and active Meta/LinkedIn ad pixels — output cold-email pitch angles for every high-intent prospect."*
- *"Extract local dental clinics in Austin, TX from Google Maps with ratings, phone numbers, websites, emails, and lead scores."*

### GovCon & Product Research
- *"Find US Federal and Australian government cybersecurity/cloud contracts over $100,000 expiring within the next 180 days, plus recent UK Find a Tender notices."*
- *"Mine 1–3 star US App Store reviews for the top 5 'habit tracker' apps and rank the biggest paywall and missing-feature complaints."*

---

## Direct REST API Quickstart (Node.js & Python)

No SDK required — call any Actor synchronously via Apify's REST API:

```bash
export APIFY_TOKEN="apify_api_xxxxx"
node examples/run_actor.mjs
# or
python3 examples/run_actor.py
```

---

## Pricing

All Actors use transparent **Apify Pay-Per-Event (PPE)** billing with **Store discounts** (Starter / Scale / Business tiers) and **`$0.00` Actor start fees** on all intelligence Actors. You only pay for valid output records delivered.

---

## License

MIT © [Theodore3333](https://github.com/Theodore3333)
