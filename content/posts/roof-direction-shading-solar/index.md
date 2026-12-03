---
title: "Solar Panel Direction and Shade: How Much Output You Lose"
date: 2026-12-03T05:00:00Z
lastmod: 2026-12-03
lastVerified: 2026-12-03
description: "Solar panel direction matters less than many expect: in our model, east or west roofs made about 16% less a year than south. Midday shade can cost as much."
categories: ["equipment"]
tags: ["solar panel direction", "roof orientation", "solar panel tilt", "shading", "east-west solar", "west-facing solar panels", "microinverters", "PVWatts"]
readtime: "7 min read"
author: "John Marshall"
imageAlt: "Rows of solar panels on a large gray metal roof at sunset, with the low sun over a line of trees."
imageCredit: "Photo by [Nuno Marques](https://unsplash.com/@logvisuals?utm_source=solarexaminer&utm_medium=referral) on [Unsplash](https://unsplash.com/photos/0GbrjL3vZF4?utm_source=solarexaminer&utm_medium=referral)"
takeaways:
  - "South is best in the U.S., but not by much. In our model of a typical 6/12-pitch roof in Greensboro, N.C., southeast and southwest roofs made 95% of a south roof's yearly output, east and west about 84%, and north about 63%."
  - "Tilt matters even less: a DOE Building America guide says panels can sit anywhere from flat to 55° and still get 90% to 100% of the available energy where the best tilt is about 30°, as long as they face close to south."
  - "Shade can matter as much as direction. The same DOE guide says panel output is 'exceptionally susceptible to shading', especially from 10 a.m. to 2 p.m. In NREL tests, microinverters and optimizers recovered roughly 25% to 50% of the output lost to partial shade."
  - "A west roof makes fewer kWh but more of them in the late afternoon and evening. In our model it made 15% of its output from 4 to 9 p.m., against 7% for a south roof, which can matter on a time-of-use rate."
faq:
  - q: "What direction should solar panels face?"
    a: "In the U.S., south gives the most yearly output from a fixed roof array. Roofs facing southeast or southwest lose only a few percent, and east- or west-facing roofs usually still work, with about 16% less yearly output in our model. North-facing roofs at a normal pitch lose much more and are usually a poor fit."
  - q: "Are east-west solar panels worth it?"
    a: "Often, yes, if the roof is unshaded. In our Greensboro, N.C., model an east or west roof at a 6/12 pitch made about 84% of a south roof's yearly output, so you need roughly 20% more panels for the same kWh. Whether that pays off depends on your price per watt and what your utility credits for each kWh."
  - q: "Are west-facing solar panels better on time-of-use rates?"
    a: "They can be. A west roof shifts output toward late afternoon and evening, when many time-of-use rates charge the most. In our model a west roof made more kWh from 4 to 9 p.m. than a south roof but fewer kWh overall; it came out ahead only if peak kWh were worth more than about four times off-peak kWh."
  - q: "How much does shade reduce solar panel output?"
    a: "It depends on how much shade and when. A DOE Building America guide says shade during peak hours, 10 a.m. to 2 p.m., can greatly reduce a panel's production. In NREL's side-by-side tests, microinverters produced 4% more a year than a string inverter under light shade, 8% more under moderate shade and 12% more under heavy shade."
  - q: "Can I put solar panels on a north-facing roof?"
    a: "You can, but at a normal pitch output drops sharply. Our model put a north-facing 6/12 roof in Greensboro, N.C., at about 63% of a south roof's yearly output. Steeper north roofs lose more. Community solar or a ground mount may be a better fit."
---

**In the U.S., south-facing panels make the most electricity, but east- and west-facing roofs usually still work: in our model of a typical 6/12-pitch roof in Greensboro, N.C., they made about 84% of a south roof's yearly output.** Southeast and southwest roofs lost only about 5%. North-facing roofs lost far more, and shade, especially in the middle of the day, can matter as much as direction.

This guide gives the numbers for each roof direction, shows how much tilt and shade matter, and works through what a weaker roof means for system size and savings. It is for homeowners checking whether their roof suits solar or comparing an installer's production estimate. It does not replace a site survey: your latitude, climate, roof pitch and trees will move the figures.

## How much output does each roof direction lose?

We modeled one kilowatt of panels on a 26.6° roof, the slope of a common 6/12 pitch, using the typical-year weather file for Greensboro, N.C. (latitude 36.1°, NREL's TMY3 data). It is a PVWatts-style model, after NREL's PVWatts calculator, with PVWatts' default inverter efficiency (96%) and DC-to-AC ratio (1.2) and a 14% system-loss assumption, the value used in NREL's PVWatts examples. Method notes are under Limitations.

| Roof faces | Yearly output per kW of panels | Share of a south roof | Panels needed for the same kWh as south |
|---|---|---|---|
| South | about 1,386 kWh | 100% | baseline |
| Southwest | about 1,322 kWh | 95% | about 5% more |
| Southeast | about 1,319 kWh | 95% | about 5% more |
| West | about 1,162 kWh | 84% | about 19% more |
| East | about 1,158 kWh | 84% | about 20% more |
| North | about 879 kWh | 63% | about 58% more |
| Flat (0° tilt) | about 1,217 kWh | 88% | about 14% more |

Source: Solar Examiner model, Dec. 3, 2026 (pvlib 0.16.1, Greensboro TMY3). "Panels needed" is 1,386 divided by each row's output, minus one.

The pattern matches long-standing federal guidance. A Department of Energy Building America guide, prepared by Pacific Northwest National Laboratory with NREL, says that at the best tilt of about 30°, "the azimuth could vary by about 65° either east or west (115° to 245°) and still receive 90% to 100% of the available energy." Due south is 180° on that scale, so the band runs from a little south of east-southeast to a little south of west-southwest.

Farther north, direction matters more. A 2001 NREL paper by Craig Christensen and Greg Barker found that on a 6/12 roof the azimuth "may range from 0° to +/-90°" from south and stay within 10% of the maximum in some climates, but "must be within 40° of south" in others. Those two cases are extremes (the paper's examples are Hawaii and Alaska), and the spread within the lower 48 is narrower, but the pattern holds: an east or west roof costs less at lower latitudes and in sunnier climates than in cloudier northern ones.

## Does the angle of the roof matter?

Much less than direction. The same DOE guide says that where the best tilt is 30° ("most of the country"), "the tilt can run from flat (0°) all the way to 55° and still receive 90% to 100% of available energy."

Our Greensboro model agrees in shape. A south-facing array at 45° made 99% of the 26.6° figure and one at 10° made 94%. Panels lying flat made 88%, a little below the guide's range in Greensboro's climate.

Steep roofs hurt more when they do not face south. In our model, a 45° roof facing east or west made 76% to 77% of the south 26.6° figure, and a 45° north roof made 47%. NREL's Christensen and Barker put a vertical east or west wall at "approximately 0.55" of the maximum sunlight, about 55%, "in all locations."

## A worked example: south roof vs. west roof

Take the 7.7 kW system that Lawrence Berkeley National Laboratory reports as the median U.S. home system size in 2025, and the Greensboro figures above.

1. **South roof:** 7.7 kW × 1,386 kWh = about **10,670 kWh a year**.
2. **West roof:** 7.7 kW × 1,162 kWh = about **8,950 kWh a year**.
3. **Difference:** about **1,720 kWh a year**, or 16% less.
4. **What that is worth:** at an example price of 18 cents per kWh, about **$310 a year**. Use your own rate from your bill or the [state rate pages](/rates/).
5. **To match the south roof's output:** 10,670 ÷ 1,162 = about **9.2 kW** on the west roof, or about 1.5 kW more panels.

Whether those extra panels are worth buying depends on your price per watt and how your utility credits solar. Run the numbers with our guide to [how many solar panels you need](/posts/how-many-solar-panels-do-i-need/), then test the price with the payback-per-kW method in [is solar worth it](/posts/is-solar-worth-it/).

## Can a west-facing roof be worth more on a time-of-use rate?

Sometimes. EIA notes that "west-facing PV panels have an advantage over south-facing panels" late in the day, while "the simplest way to maximize total annual system output of a fixed-tilt system is to tilt the panels south."

Our model shows the trade-off. Per kW of panels, from 4 p.m. to 9 p.m. (standard time, so 5 p.m. to 10 p.m. during daylight saving):

| Roof faces | Yearly kWh, 4 to 9 p.m. | Yearly kWh, other hours | Share made 4 to 9 p.m. |
|---|---|---|---|
| South | about 99 | about 1,287 | 7% |
| West | about 170 | about 992 | 15% |
| East | about 44 | about 1,114 | 4% |

The west roof gains about 71 kWh in those evening hours and gives up about 295 kWh at other times. It comes out ahead only if a 4-to-9 p.m. kWh is worth more than about four times an off-peak kWh (295 ÷ 71 = 4.2). Few rates have a gap that wide all year, and your peak hours may not match these. See how peak windows and prices work in our [time-of-use rates and solar guide](/posts/time-of-use-rates-and-solar/) before paying more for a west-facing layout.

## How much does shade cost, and what can reduce the loss?

Shade can matter as much as direction. The DOE Building America guide says "PV panel performance is exceptionally susceptible to shading" and warns that if shading "happens during the peak hours of operation (10 a.m. – 2 p.m.), the production of the panel can be greatly reduced."

Module-level electronics (microinverters or DC optimizers on each panel) recover part of that loss. In NREL's 2012 test of two side-by-side 8 kW systems, one with a string inverter and one with microinverters:

| Shade level (NREL test) | Extra yearly output with microinverters |
|---|---|
| Light | 4% |
| Moderate | 8% |
| Heavy | 12% |

NREL said that "in all three cases," the share of the shade loss recovered was "40%-50%." A 2016 NREL update covering more products found that "the annual recovery of shading losses from the module-level electronics evaluated is 25-35%." So these devices reduce shade losses; they do not remove them. Our [inverter comparison](/posts/best-solar-inverters-and-microinverters/) covers the trade-offs in cost and reliability.

## How to check your own roof

1. **Find the direction.** Use a phone compass or a satellite map to see which way each roof face points. Within about 65° of south is in the DOE guide's 90%-to-100% band at a normal pitch.
2. **Note the pitch.** A 4/12 to 8/12 pitch is about 18° to 34°, close to ideal for most of the U.S.
3. **Map the shade.** Look at the roof at 10 a.m., noon and 2 p.m., and again in winter when the sun is low. Note trees that will grow.
4. **Run PVWatts.** NREL's free [PVWatts calculator](https://pvwatts.nrel.gov/) takes your address, direction and tilt. Use it to check each installer's estimate.
5. **Compare quotes on kWh, not just kW.** Divide each quote's first-year kWh by its kW. A figure well above your PVWatts result needs an explanation; see [how to compare solar quotes](/posts/how-to-compare-solar-quotes/).
6. **Check the rules.** Some states limit where an HOA can push panels; see [HOA solar panel rules](/posts/hoa-solar-panel-rules/).

If the only usable roof faces north or is heavily shaded, [community solar](/posts/community-solar-vs-rooftop-solar/) may save more than rooftop panels. If the roof needs work soon, read about [replacing your roof before solar](/posts/replace-roof-before-solar/).

## Limitations

The direction and tilt figures come from our own model of one location, Greensboro, N.C., using the typical-year (TMY3) weather file bundled with the open-source pvlib library (version 0.16.1). We followed PVWatts' method and default settings but did not use the PVWatts website, so results for the same inputs can differ by a few percent. The shares (percent of south) travel better than the kWh: sunnier and lower-latitude places lose less by facing east or west, and northern places lose more. The model assumes no shade, no snow beyond the 14% system losses and fixed panels. The example price of 18 cents per kWh is an illustration, not a forecast. NREL's shading tests used specific equipment and shade patterns; your results will vary.

## Sources

| Claim | Source | Status |
|---|---|---|
| 90%-100% of available energy for azimuth 115°-245° at 30° tilt and for tilt 0°-55°; performance "exceptionally susceptible to shading"; shade from 10 a.m. to 2 p.m. can greatly reduce production | [DOE Building America Solution Center (PNNL with NREL), Solar Orientation guide](https://basc.pnnl.gov/resource-guides/solar-orientation-solar-arrays-and-panels) | Verified |
| 6/12 roof: azimuth up to ±90° or within 40° of south for >90% depending on climate; vertical east/west ~0.55 | [Christensen and Barker, NREL, Solar Forum 2001](https://www.BuildItSolar.com/References/EFFECTS_OF_TILT_AND_AZIMUTH_ON_ANNUAL_INCIDENT_SOLAR_RADIATION.pdf) | Verified (third-party copy of the NREL paper) |
| West-facing advantage late in the day; south maximizes annual output | [EIA, Today in Energy, Nov. 19, 2014](https://www.eia.gov/todayinenergy/detail.php?id=18871) | Verified |
| PVWatts defaults: DC/AC ratio 1.2, inverter efficiency 96% | [NREL PVWatts V8 API documentation](https://developer.nrel.gov/docs/solar/pvwatts/v8) | Verified |
| Microinverters +4%/+8%/+12% under light/moderate/heavy shade; 40%-50% of loss recovered | [NREL/CP-5200-54039, 2012 (OSTI)](https://www.osti.gov/biblio/1044435) | Verified |
| 25%-35% annual recovery of shading losses | [NREL/TP-5J00-62471, 2016 update (OSTI)](https://www.osti.gov/biblio/1324394) | Verified |
| Median U.S. residential system 7.7 kW in 2025 | [Berkeley Lab, Distributed Solar and Storage 2026 data update](https://eta-publications.lbl.gov/sites/default/files/2026-08/distributed_solar_storage-2026_data_update_final.pdf) | Verified |
| Output by direction, tilt and hour; worked example | Solar Examiner model (pvlib 0.16.1, Greensboro TMY3), Dec. 3, 2026 | Qualified (our model, one location) |
