# DataCo Delivery Disruption Exposure — Power BI Project

**DSA 3050A · Business Intelligence & Data Visualization · USIU-Africa**
Five-week group project · December 2026

**Live web dashboard:** [dataco-dashboard.vercel.app](https://dataco-dashboard.vercel.app/#overview)

**Live report (Power BI Service):** [Open the published dashboard](https://app.powerbi.com/view?r=eyJrIjoiODM1MGQxODktYWFiYS00MzdjLTllYzctODQ2YWFhMDVjZjI1IiwidCI6IjE2ZDgzZWU2LTI1NGEtNDY5ZC1hNmNjLTU0ZTJjYTIzMTNlNyIsImMiOjh9&embedImagePlaceholder=true)

---

## 1. Project in one paragraph

DataCo Global ships sporting goods, apparel and electronics to 164 countries, and more than half of its shipped order lines leave later than promised. Management cannot tell whether the cause is the shipping mode, the destination or the product, so it does not know where to act first. This project cleans 180,519 real order lines (January 2015 to January 2018) in Power Query, models them as a star schema, measures delivery risk with DAX, and presents the results in an interactive Power BI report.

**Decision question:** Which shipping modes, destination regions and product categories carry the most delivery-disruption exposure, and where should the logistics team act first?

---

## 2. Group members and roles

All four members worked as one group across every stage. Each member led one area, and every stage was reviewed and agreed by the whole group.

| Member | Student ID | Lead area |
|---|---|---|
| Aeleke James | 669116 | Data model and relationships, Date table, DAX measures and validation |
| Ivana Momanyi | 672411 | Report page design (Executive Overview, Trends), visuals, slicers, navigation, drill-through and tooltip pages |
| Sylvain Enzo | 674139 | Project coordination, dataset sourcing and profiling, Power Query cleaning and transformation log, GitHub repository, publishing to Power BI Service |
| Tess Njooria | 668090 | Risk and Regions and Shipping Mode analysis, findings and recommendations, report writing and slide deck |

Commit history in this repository shows each member's contributions.

---

## 3. Key results

| KPI | Result |
|---|---|
| Net sales | $33.05M |
| Late delivery rate (late ÷ shipped lines) | **57.29%** |
| Net sales shipped late (sales at risk) | **$18.08M** (54.7% of net sales) |
| Average shipping delay | +0.57 days |
| Cancellation rate | 4.30% |
| Profit margin | 12.00% |
| Late rate if promises were realistic (scenario) | 34.12% (−23.17 points) |

**Main findings**

1. **Shipping mode is the main driver.** First Class promises 1 day but always ships in 2 (100% late). Second Class promises 2 days but averages 3.99 (79.8% late).
2. **Geography is not the cause.** The same mode pattern appears in all five markets; market late rates sit between 56.8% and 57.7%.
3. **Exposure is concentrated.** Western Europe, Central America and South America hold 39.8% of sales at risk; five of 50 product categories (Fishing, Cleats, Camping & Hiking, Cardio Equipment, Women's Apparel) hold 60.7%.
4. **Cancellations and suspected fraud come only from bank transfers** (15.5% canceled, 8.1% suspected fraud; 0% for every other payment type).
5. **Performance has not improved.** The monthly late rate stayed between 55.2% and 59.3% from January 2015 to September 2017.

**Top recommendations**

- **R1** Reset delivery promises to real capability (First Class 2 days, Second Class 4 days).
- **R2** Fix the Second Class process, which is as slow as Standard Class.
- **R3** Review carrier contracts first in the three regions holding 39.8% of sales at risk.
- **R4** Verify bank-transfer payments before orders are released to the warehouse.

The full set of eight findings and seven recommendations is in the final report.

---

## 4. Dataset

| Item | Detail |
|---|---|
| Name | DataCo SMART SUPPLY CHAIN FOR BIG DATA ANALYSIS (`DataCoSupplyChainDataset.csv`) |
| Publisher | Constante, F., Silva, F., & Pereira, A. (2019). Mendeley Data, Version 5. DOI [10.17632/8gx2fvg2k6.5](https://doi.org/10.17632/8gx2fvg2k6.5) |
| Licence | CC BY 4.0 (reuse with attribution) |
| Size | 180,519 rows × 53 columns (encoding Windows-1252) |
| Grain | One row = one product line in one order (key: `Order Item Id`) |
| Coverage | 1 Jan 2015 – 31 Jan 2018 · 65,752 orders · 20,652 customers · 118 products · 164 countries |

**The raw CSV is not stored in this repository** (it is about 95 MB and excluded by `.gitignore`). Download it from the DOI link above and place it in `data/`.

**Privacy:** customer names and street addresses were removed in Power Query before modelling. Nothing is reported for an individual customer.

---

## 5. Repository structure

```
DSA3050-END-PROJECT/
├── README.md                      ← this file
├── DataCo_Delivery_Risk.pbix      ← Power BI report file
├── report/                        ← final report (PDF and Word)
├── slides/                        ← presentation (PDF and PPTX)
├── website/                       ← web dashboard deployed on Vercel (index.html, vercel.json)
├── powerquery/                    ← M code for every query
│   ├── 00_SourceFilePath.pq       ← file-path parameter
│   ├── 01_map_Country.pq          ← Spanish → English country lookup
│   ├── 02_stg_DataCo.pq           ← staging query, cleaning steps T01–T16
│   ├── 03_FactOrderLines.pq
│   ├── 04_DimProduct.pq
│   ├── 05_DimCustomer.pq
│   ├── 06_DimGeography.pq
│   └── 07_DimShippingMode.pq
├── dax/
│   ├── 01_DateTable.dax           ← calendar table 2015–2018
│   ├── 02_Measures.dax            ← all 38 measures
│   └── 03_Validation_Queries.dax  ← DAX queries used to check results
├── validation/
│   ├── profile_dataset.py         ← data profiling in pandas
│   └── validate_measures.py       ← independent recalculation of every KPI
├── docs/                          ← proposal, data dictionary, QA, transformation log,
│                                     data model, DAX catalogue, design notes, insights
├── data/                          ← place the CSV here (not committed)
└── screenshots/                   ← report pages, model view, validation evidence
```

Adjust this tree if your folders differ.

---

## 6. How to open and refresh the report

1. Install **Power BI Desktop** (Windows; on a Mac, use a Windows virtual machine such as Parallels).
2. Clone or download this repository.
3. Download `DataCoSupplyChainDataset.csv` and put it in a simple local folder, for example `C:\PowerBI\DataCo\`. Avoid cloud-only OneDrive folders.
4. Open `DataCo_Delivery_Risk.pbix`.
5. Go to **Home → Transform data → Manage Parameters**, and set **SourceFilePath** to the full path of the CSV. Type the path **without quotation marks**.
6. Click **Close & Apply**, then **Refresh**.
7. Check the row counts in Table view: FactOrderLines 180,519 · DimProduct 118 · DimCustomer 20,652 · DimGeography 3,772 · DimShippingMode 4.

If you only want to view the dashboards, use the web dashboard or the Power BI Service link at the top of this page.

### Web dashboard

An interactive web version of the analysis (10 sections, including a promise scenario, a filterable explorer with CSV export, and a decision center) is live at **https://dataco-dashboard.vercel.app/#overview**. Its source is in `website/` (`index.html` + `vercel.json` with security headers). It loads no external resources, sets no cookies and contains aggregated data only.

---

## 7. Data preparation (Power Query)

Sixteen documented steps turn the raw file into an analysis-ready table. No valid rows are lost (180,519 in, 180,519 out).

| Step | What it does | Why |
|---|---|---|
| T01 | Set data types with en-US locale | Dates are month/day/year |
| T02 | Repair 3 rows with shifted address values | A ZIP code had moved into Customer State |
| T03 | Remove personal columns | Privacy |
| T04 | Remove empty and constant columns | No information |
| T05 | Remove 7 redundant columns | Avoid using the wrong copy |
| T06 | Rename 15 columns | Clear business names |
| T07 | Trim and clean text | One label per region or product |
| T08 | Standardise labels | Readable categories |
| T09 | Translate 164 country names via lookup | English names for maps |
| T10 | Split date-time into date and hour | Link to the Date table |
| T11 | Round discount rate | Remove storage noise |
| T12 | Add Is Shipped, Shipping Delay Days, Delay Band | Delivery KPIs |
| T13 | Add Order Status Group, Is Loss Line, Geo Key | Groupings and destination key |
| T14 | Flag profit outliers (1.5 × IQR) | Flagged, not deleted |
| T15 | Add Data Period flag | Coverage is partial from October 2017 |
| T16 | Remove duplicates on Order Item Id | 0 removed — confirms key integrity |

The full log with before/after evidence is in `docs/`.

---

## 8. Data model

Star schema with single-direction, one-to-many relationships:

| Table | Type | Rows | Key |
|---|---|---|---|
| FactOrderLines | Fact | 180,519 | Order Item Id |
| DimProduct | Dimension | 118 | Product Card Id |
| DimCustomer | Dimension | 20,652 | Customer Id |
| DimGeography | Dimension | 3,772 | Geo Key |
| DimShippingMode | Dimension | 4 | Shipping Mode |
| Date | Date table (DAX) | 1,461 | Date |

- `Date[Date] → FactOrderLines[Order Date]` is **active**.
- `Date[Date] → FactOrderLines[Ship Date]` is **inactive** and is used only by `Late Rate by Ship Date` through `USERELATIONSHIP`.
- The Date table is marked as the date table, so time-intelligence functions work.

---

## 9. DAX measures

38 measures, stored in a `_Measures` table and grouped into six folders:

| Folder | Examples |
|---|---|
| Sales & Profit | Net Sales, Gross Sales, Total Profit, Profit Margin %, Orders, Avg Order Value, Loss-Making Lines % |
| Delivery Performance | Shipped Lines, Late Lines, Late Delivery Rate %, Avg Actual Ship Days, Avg Shipping Delay (Days), Net Sales at Risk (Late) |
| Order Risk | Cancellation Rate %, Suspected Fraud Rate % |
| Time Intelligence | Net Sales PY, Net Sales YoY %, Net Sales YTD, Late Rate PY, Late Rate 3M Rolling, Late Rate by Ship Date |
| Diagnostics & Ranking | Company Late Rate, Late Rate Gap vs Company (pp), Late Rate Alert, Region/Category Rank, Cumulative Sales at Risk % |
| Decision Scenario | Late Rate (Scenario: Realistic Promises), Scenario Improvement (pp) |

Core definitions:

```DAX
Late Delivery Rate % = DIVIDE ( [Late Lines], [Shipped Lines] )
Net Sales at Risk (Late) = CALCULATE ( [Net Sales], FactOrderLines[Late Flag] = 1 )
Cancellation Rate % = DIVIDE ( [Order Lines] - [Shipped Lines], [Order Lines] )
```

The late rate divides by **shipped** lines only, because a canceled order was never shipped and cannot be late or on time.

---

## 10. Report pages

| Page | Purpose | Main visuals |
|---|---|---|
| Executive Overview | Headline position | KPI cards, net sales by market, delivery proportion, 3-month rolling late rate, sales at risk by region and department |
| Trends | How performance changes over time | Late rate, on-time and fraud cards, delivery status split, loss-making lines trend, net sales vs PY, monthly sales and late rate |
| Risk and Regions | Where the money at risk sits | Sales at risk by category, cumulative (Pareto) chart, regional risk table with gap vs company rate |
| Shipping Mode | Why lateness happens | Late rate by mode, sales at risk by mode, scenario cards, actual vs promised days table, cancellations by mode |
| Region Detail | Drill-through | Detail for one selected region |
| Mode Tooltip | Hover tooltip | Promised vs actual days for a mode |

Year slicers and reset buttons are on the main pages, and visuals cross-filter each other.

---

## 11. Validation

Every headline number was checked three ways: a DAX query in Power BI, an independent pandas recalculation (`validation/validate_measures.py`), and a manual calculation.

| Measure | Expected value |
|---|---|
| Net Sales | 33,054,402.38 |
| Total Profit | 3,966,902.97 |
| Orders | 65,752 |
| Order Lines | 180,519 |
| Late Delivery Rate % | 57.29% (98,977 ÷ 172,765) |
| Net Sales at Risk (Late) | 18,082,555.30 |
| Cancellation Rate % | 4.30% (7,754 ÷ 180,519) |
| Suspected Fraud Rate % | 2.25% |
| Scenario late rate | 34.12% |

To rerun the Python check:

```bash
pip install pandas
python validation/validate_measures.py data/DataCoSupplyChainDataset.csv
```

---

## 12. Limitations

- **Shipping, not delivery.** The data measures order-to-shipment time. There is no delivery-to-door date, carrier or freight cost.
- **Partial coverage from October 2017.** Only two markets and a different product range; year-on-year comparisons use January to September.
- **Regular patterns.** First Class always ships in exactly 2 days, which suggests system-generated values.
- **Association, not cause.** No finding proves why lines are late.
- **Currency** is assumed to be US dollars.

---

## 13. References

- Constante, F., Silva, F., & Pereira, A. (2019). *DataCo SMART SUPPLY CHAIN FOR BIG DATA ANALYSIS* (Version 5) [Data set]. Mendeley Data. https://doi.org/10.17632/8gx2fvg2k6.5
- Microsoft. *Power BI documentation.* https://learn.microsoft.com/power-bi/
- Microsoft. *DAX function reference.* https://learn.microsoft.com/dax/
- Microsoft. *Power Query M formula language reference.* https://learn.microsoft.com/powerquery-m/

AI use: Claude was used for some parts of this project.

---

## 14. Licence

The dataset is used under CC BY 4.0 with attribution to its authors. Project code and documents are coursework for DSA 3050A at USIU-Africa.