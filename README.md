# Elväder API — Swedish Electricity Prices (Spot & Totalpris)

Open, free JSON API for Swedish electricity prices powered by **[elvader.se](https://elvader.se)**.

Unlike spot-price-only feeds, Elväder combines **Nord Pool / ENTSO-E spot prices (SE1–SE4)** with **Swedish energy tax, VAT (25%), and local grid tariffs (*elnätsavgifter*)** across **all 290 Swedish municipalities** and **143 grid operators (*elnätsföretag*)**.

📖 **Full API documentation & live examples:** [https://elvader.se/api](https://elvader.se/api)

---

## Features

- **No API key or registration required** — plain HTTP `GET` requests returning JSON.
- **All 4 Swedish bidding zones** — `SE1`, `SE2`, `SE3`, and `SE4`.
- **Municipal `totalpris`** — spot price + local grid transfer fee (*elöverföring*) + energy tax + VAT for all 290 municipalities.
- **CORS enabled & edge-cached** — fast responses from Cloudflare's edge, safe to call from scripts, backends, and smart-home setups.
- **Open license** — free for personal and commercial use under **CC BY 4.0** with attribution to `elvader.se`.

---

## Quickstart

Check [elvader.se/api](https://elvader.se/api) for the complete list of endpoints and response fields.

### `curl`

```bash
curl -s https://elvader.se/api/v1/kommun/kiruna/today.json | jq .
```

---

## Examples

Each example fetches today's `totalpris` for one municipality. Change `kiruna` to any `slug` in [kommuner.json](https://elvader.se/api/v1/kommuner.json).

- [`examples/home-assistant.yaml`](examples/home-assistant.yaml): sensor with the current price for Home Assistant
- [`examples/fetch-totalpris.py`](examples/fetch-totalpris.py): Python, standard library only
- [`examples/fetch-totalpris.js`](examples/fetch-totalpris.js): JavaScript for Node 18+, no packages

Prices are in öre/kWh including VAT. Please fetch a file at most every five minutes. [elvader.se/api](https://elvader.se/api) is always the up-to-date documentation.
