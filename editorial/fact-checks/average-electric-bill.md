# Fact-check: average-electric-bill (2027-01-02)

Article: /posts/average-electric-bill/ | Type: evergreen, cluster 9 pillar | Byline: Craig Leslie
Keyword (Ubersuggest, US): average electric bill | 4,400/mo | SD 30 | stable (Aug-Oct 2026 4,400/5,400/4,400 vs 12-mo avg ~4,500; Oct 2025 5,400) | informational
Secondary: how much is the average electric bill (2,900, SD 35), average electric bill monthly (1,300, SD 6), average electric bill per kwh (880, SD 10), average electric bill by state (170, SD 50), what is average electric bill (1,600, SD 32)
Also checked: what states allow plug in solar (110, SD 35, declining from Aug peak; dup risk with plug-in-solar-guide state section), plug in solar kit (1,900, SD 24, transactional).

Independent checker: fresh subagent; re-fetched EIA Table 5a, EIA sales_revenue_price landing, RECS CE8.5.M, EIA FAQ 97.
Result: all 51 Table 5a rows VERIFIED; all 50 Oct. 2026 prices match data/eia_prices.yaml (from refresh.py EIA download; grapher page not refetchable); calculations recomputed.
Fixed after check: AZ estimate $166.19 -> $166.20, SC $177.97 -> $177.98 (float rounding); Louisiana "lowest price" -> "one of the lowest" (ND, ID, NE lower); sales-tax sentence reworded (technotes silent); "next edition discontinued" -> product discontinued; "Prices have risen" -> "The U.S. average price has risen"; "houses and apartments alike" removed.
Qualified: Oct. 2026 prices rest on the repo data file; technotes taxes line from SOURCES.md (Nov. 11, 2026), not re-fetched; RECS figures are per household using electricity, 2020.
Removed: none. NOT VERIFIED remaining: none.

## Research log
# Research log: average-electric-bill (2027-01-02)
claim | verbatim quote | URL | date | scope
1. 2024 state/US rows (customers | kWh | cents | $) — full rows as printed, title "2024 Average Monthly Bill- Residential", source line "Data from forms EIA-861- schedules 4A-D, EIA-861S and EIA-861U" | see t5a rows below; U.S. Total | 143,144,185 | 863 | 16.48 | 142.26 | https://www.eia.gov/electricity/sales_revenue_price/pdf/table_5A.pdf | data year 2024 | residential, all states + DC
2. Latest release 2024 data, released Oct. 7, 2025; next release "Discontinued"; data now in EIA-861 files | "Data year 2024, released October 7, 2025"; next release "Discontinued" | https://eia.gov/electricity/sales_revenue_price | - | -
3. Oct 2026 residential price by state (cents/kWh), preliminary, released Dec. 22, 2026; U.S. 18.64 (Oct 2026), 17.95 (Oct 2025) | repo file data/eia_prices.yaml header: "# EIA Electric Power Monthly, Table 5.6.A, residential average price, cents/kWh. # October 2026 and October 2025, released December 22, 2026. Preliminary estimates." us: {y2026: "18.64", y2025: "17.95"} (file written by scripts/refresh.py from EIA's Table 5.6.A download) | https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_5_6_a (SOURCES.md: grapher page fails; not refetchable) | Oct 2026 | residential
4. RECS 2020 monthly use | "Table CE8.5.M.2020 Monthly household site electricity consumption in the United States—averages, 2020 (kWh per household using the fuel)" All homes: Annual 10,566; Jan 890; Feb 817; Mar 758; Apr 714; May 786; Jun 960; Jul 1,200; Aug 1,137; Sep 868; Oct 742; Nov 736; Dec 959 | https://www.eia.gov/consumption/residential/data/2020/c&e/pdf/CE8.5.M.2020.AverageSiteElectricityConsumption.pdf | 2020 | U.S.
5. Net metering reduces purchases | "Net-metered PV systems effectively reduce electricity purchases." | https://www.eia.gov/tools/FAQs/faq.php?id=97&t=3 | - | -
6. EPM technotes: retail revenue includes taxes the utility pays; customer sales taxes not addressed | (editorial/SOURCES.md entry, checked 2026-11-11: "retail revenue includes taxes the utility pays; customer sales taxes not addressed") | https://www.eia.gov/electricity/epm/pdf/technotes.pdf | - | -

Table 5a rows used (state|customers|kWh|cents|$):
Connecticut|1552746|695|28.75|199.66
Maine|742549|550|24.29|133.60
Massachusetts|2924535|570|29.35|167.20
New Hampshire|652608|619|23.40|144.87
Rhode Island|457383|567|28.65|162.40
Vermont|323960|574|21.90|125.66
New Jersey|3735638|662|19.34|128.13
New York|7420214|571|24.43|139.53
Pennsylvania|5534580|817|17.77|145.17
Illinois|5392477|693|15.87|109.99
Indiana|3056216|901|14.77|133.06
Michigan|4516367|618|19.30|119.31
Ohio|5142108|846|15.99|135.16
Wisconsin|2843874|645|17.18|110.87
Iowa|1448818|832|13.40|111.54
Kansas|1317095|876|14.15|123.90
Minnesota|2581180|712|15.45|110.06
Missouri|2933914|1001|12.91|129.18
Nebraska|905415|956|11.53|110.28
North Dakota|397839|1029|11.51|118.38
South Dakota|433548|994|12.86|127.81
Delaware|473508|911|16.57|150.87
District of Columbia|318780|639|17.71|113.23
Florida|10443373|1104|14.14|156.09
Georgia|4815501|1074|14.08|151.25
Maryland|2451753|929|17.86|165.87
North Carolina|5067762|1015|14.13|143.50
South Carolina|2581882|1050|14.23|149.51
Virginia|3654481|1032|14.41|148.77
West Virginia|866456|1027|15.07|154.76
Alabama|2398172|1143|15.18|173.50
Kentucky|2077215|1047|12.79|133.81
Mississippi|1340459|1156|13.39|154.83
Tennessee|3166103|1154|12.42|143.32
Arkansas|1476944|1048|12.32|129.13
Louisiana|2147745|1202|11.73|140.96
Oklahoma|1878818|1079|12.24|132.05
Texas|12547863|1096|14.94|163.72
Arizona|3134733|1075|14.91|160.24
Colorado|2557732|674|14.92|100.57
Idaho|868141|944|11.52|108.73
Montana|557432|852|12.66|107.91
Nevada|1311755|930|15.00|139.39
New Mexico|936098|654|14.20|92.88
Utah|1272861|774|12.22|94.57
Wyoming|286475|863|12.47|107.65
California|14217180|503|31.97|160.86
Oregon|1868012|882|14.70|129.62
Washington|3368978|955|11.90|113.68
Alaska|298397|578|24.82|143.54
Hawaii|446512|495|42.86|212.12
yaml: states:
yaml:   alabama: {y2026: "16.80", y2025: "16.70", change: "+0.6%", bill: "$168.00"}
yaml:   alaska: {y2026: "28.54", y2025: "26.50", change: "+7.7%", bill: "$285.40"}
yaml:   arizona: {y2026: "15.46", y2025: "15.55", change: "-0.6%", bill: "$154.60"}
yaml:   arkansas: {y2026: "13.84", y2025: "13.29", change: "+4.1%", bill: "$138.40"}
yaml:   california: {y2026: "32.78", y2025: "33.62", change: "-2.5%", bill: "$327.80"}
yaml:   colorado: {y2026: "17.04", y2025: "16.08", change: "+6.0%", bill: "$170.40"}
yaml:   connecticut: {y2026: "25.26", y2025: "27.66", change: "-8.7%", bill: "$252.60"}
yaml:   delaware: {y2026: "19.90", y2025: "18.33", change: "+8.6%", bill: "$199.00"}
yaml:   florida: {y2026: "15.38", y2025: "15.72", change: "-2.2%", bill: "$153.80"}
yaml:   georgia: {y2026: "15.11", y2025: "14.51", change: "+4.1%", bill: "$151.10"}
yaml:   hawaii: {y2026: "49.68", y2025: "39.74", change: "+25.0%", bill: "$496.80"}
yaml:   idaho: {y2026: "13.25", y2025: "12.46", change: "+6.3%", bill: "$132.50"}
yaml:   illinois: {y2026: "19.95", y2025: "18.70", change: "+6.7%", bill: "$199.50"}
yaml:   indiana: {y2026: "18.14", y2025: "17.02", change: "+6.6%", bill: "$181.40"}
yaml:   iowa: {y2026: "14.45", y2025: "13.36", change: "+8.2%", bill: "$144.50"}
yaml:   kansas: {y2026: "15.45", y2025: "15.03", change: "+2.8%", bill: "$154.50"}
yaml:   kentucky: {y2026: "14.17", y2025: "13.48", change: "+5.1%", bill: "$141.70"}
yaml:   louisiana: {y2026: "13.50", y2025: "12.37", change: "+9.1%", bill: "$135.00"}
yaml:   maine: {y2026: "30.44", y2025: "26.56", change: "+14.6%", bill: "$304.40"}
yaml:   maryland: {y2026: "22.20", y2025: "22.36", change: "-0.7%", bill: "$222.00"}
yaml:   massachusetts: {y2026: "30.94", y2025: "31.29", change: "-1.1%", bill: "$309.40"}
yaml:   michigan: {y2026: "22.84", y2025: "20.47", change: "+11.6%", bill: "$228.40"}
yaml:   minnesota: {y2026: "15.80", y2025: "16.34", change: "-3.3%", bill: "$158.00"}
yaml:   mississippi: {y2026: "15.34", y2025: "14.45", change: "+6.2%", bill: "$153.40"}
yaml:   missouri: {y2026: "13.46", y2025: "12.79", change: "+5.2%", bill: "$134.60"}
yaml:   montana: {y2026: "15.12", y2025: "14.27", change: "+6.0%", bill: "$151.20"}
yaml:   nebraska: {y2026: "13.73", y2025: "12.74", change: "+7.8%", bill: "$137.30"}
yaml:   nevada: {y2026: "13.77", y2025: "13.78", change: "-0.1%", bill: "$137.70"}
yaml:   new-hampshire: {y2026: "29.24", y2025: "27.22", change: "+7.4%", bill: "$292.40"}
yaml:   new-jersey: {y2026: "23.36", y2025: "22.49", change: "+3.9%", bill: "$233.60"}
yaml:   new-mexico: {y2026: "16.15", y2025: "14.72", change: "+9.7%", bill: "$161.50"}
yaml:   new-york: {y2026: "28.59", y2025: "27.00", change: "+5.9%", bill: "$285.90"}
yaml:   north-carolina: {y2026: "16.77", y2025: "15.01", change: "+11.7%", bill: "$167.70"}
yaml:   north-dakota: {y2026: "13.42", y2025: "12.81", change: "+4.8%", bill: "$134.20"}
yaml:   ohio: {y2026: "19.77", y2025: "17.77", change: "+11.3%", bill: "$197.70"}
yaml:   oklahoma: {y2026: "14.66", y2025: "14.52", change: "+1.0%", bill: "$146.60"}
yaml:   oregon: {y2026: "16.37", y2025: "16.23", change: "+0.9%", bill: "$163.70"}
yaml:   pennsylvania: {y2026: "22.14", y2025: "20.48", change: "+8.1%", bill: "$221.40"}
yaml:   rhode-island: {y2026: "34.22", y2025: "31.18", change: "+9.7%", bill: "$342.20"}
yaml:   south-carolina: {y2026: "16.95", y2025: "15.82", change: "+7.1%", bill: "$169.50"}
yaml:   south-dakota: {y2026: "15.75", y2025: "14.01", change: "+12.4%", bill: "$157.50"}
yaml:   tennessee: {y2026: "13.21", y2025: "13.08", change: "+1.0%", bill: "$132.10"}
yaml:   texas: {y2026: "16.17", y2025: "16.03", change: "+0.9%", bill: "$161.70"}
yaml:   utah: {y2026: "12.78", y2025: "13.61", change: "-6.1%", bill: "$127.80"}
yaml:   vermont: {y2026: "25.77", y2025: "24.65", change: "+4.5%", bill: "$257.70"}
yaml:   virginia: {y2026: "17.89", y2025: "16.35", change: "+9.4%", bill: "$178.90"}
yaml:   washington: {y2026: "15.04", y2025: "14.07", change: "+6.9%", bill: "$150.40"}
yaml:   west-virginia: {y2026: "16.76", y2025: "16.17", change: "+3.6%", bill: "$167.60"}
yaml:   wisconsin: {y2026: "18.94", y2025: "18.27", change: "+3.7%", bill: "$189.40"}
yaml:   wyoming: {y2026: "15.75", y2025: "15.09", change: "+4.4%", bill: "$157.50"}
