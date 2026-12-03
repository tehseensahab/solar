# Fact-check: roof-direction-shading-solar (2026-12-03)

Independent subagent check (did not write the draft). Re-ran the model (editorial/fact-checks/roof-direction-shading-solar-model.py, pvlib 0.16.1, Greensboro NC TMY3 bundled with pvlib) and recomputed every derived figure; re-fetched PNNL/DOE BASC guide, NREL CP-5200-54039, NREL TP-5J00-62471, Christensen & Barker 2001, PVWatts V8 API docs. EIA TIE 18871 and LBNL 7.7 kW checked against research log only.

## Results
- Direction table 1,386/1,322/1,319/1,162/1,158/879/1,217 kWh per kW; 100/95/95/84/84/63/88%: VERIFIED (model re-run).
- Panels-needed column, tilt figures (45° S 99%, 10° S 94%, 45° E/W 76-77%, 45° N 47%), worked example (10,670 / 8,950 / ~1,720 kWh, 16%, $310 at 18c, 9.2 kW, +1.5 kW), 4-9 pm split (99/170/44 kWh; 7/15/4%), 71 vs 295 kWh and 4.2 ratio, pitch conversions: VERIFIED.
- DOE/PNNL azimuth 115-245° and tilt 0-55° → 90-100%: VERIFIED. Shade 10 a.m.-2 p.m. "can be greatly reduced": VERIFIED (takeaway misquote fixed; "exceptionally susceptible to shading" added from same page).
- Christensen & Barker (0 to ±90° at L-w 18; within 40° at L-w 48; vertical E/W ~0.55): VERIFIED; regional framing QUALIFIED → rewritten to say the examples are extremes (Hawaii, Alaska).
- NREL 2012 4/8/12% and 40-50% recovered: VERIFIED. NREL 2016 25-35%: VERIFIED.
- PVWatts DC/AC 1.2 and inverter 96% defaults: VERIFIED. "14% default losses": NOT VERIFIED (losses has no API default) → reworded to "a 14% system-loss assumption, the value used in NREL's PVWatts examples".
- "East/west lose 15% to 20%" (description, FAQ): NOT VERIFIED (model shows 16%; 20% is extra panels) → fixed to "about 16%".
- "Shade is usually the bigger risk / costs more": NOT VERIFIED → softened to "can matter as much as direction" with the DOE quote.
- Flat-panel reflection explanation: NOT VERIFIED (incident sunlight alone is 88.4%) → removed.
- Model described as PVWatts method: QUALIFIED → "PVWatts-style model"; Limitations notes a few percent difference.
- Miami TMY2 runs excluded from the article (timestamp handling uncertain; results asymmetric).

Totals: 22 claims checked; 15 verified, 3 qualified (kept with wording/attribution), 4 not verified (all fixed or removed). No core claim held.
