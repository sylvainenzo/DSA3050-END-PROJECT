# Supply-Chain Resilience & Global Trade Disruption Intelligence (DSA 3050A)

**Course:** DSA 3050A — Business Intelligence & Data Visualization (USIU-Africa)  
**Theme:** 15. Supply-Chain Resilience and Global Trade Disruptions  
**Core Platform:** Microsoft Power BI Desktop  

---

## 1. Project Overview & Decision Question
Global supply chains face compounding disruption risks across trade corridors, shipping modes, and product categories. This project delivers an end-to-end Business Intelligence solution designed for **Supply Chain Managers, Logistics Leads, and Commercial Operations Teams**.

**Core Decision Question:**  
> *Which supply routes, geographic regions, shipping modes, and product categories carry the greatest disruption exposure, and where should operational or SLA interventions be prioritized?*

### Analytical Questions Answered
1. Which geographic regions, shipping modes, and product categories experience the highest late delivery rates, shipping delays, and net sales at risk?
2. How do net sales, delivery status mix, and late delivery rates evolve over time (YoY, YTD, and 3-month rolling trends)?
3. How concentrated is revenue at risk across product categories (Pareto analysis) and geographic regions?
4. How do discounts, cancellations, and suspected fraud affect overall order profitability and fulfillment reliability?
5. What reduction in late delivery rate can be achieved by recalibrating unrealistic shipping-mode SLA promises?

---

## 2. Repository Structure
```text
├── README.md                              # Project overview, methodology, setup, and key findings
├── .gitignore                             # Excludes raw CSV files from version control
├── PowerBI/
│   └── DSA3050A_SupplyChain_BI.pbix       # Final interactive Power BI report
├── Docs/
│   ├── Final_Project_Report.pdf           # Full analytical report
│   ├── Transformation_Log.md              # Power Query steps (T01–T16) & dimension logic
│   ├── DAX_Measure_Catalogue.md           # Full documentation & validation of 38 DAX measures
│   ├── Sources_and_License.md             # Dataset provenance, license, and access dates
│   ├── AI_Use_Disclosure.md               # Transparent record of AI assistance & verification
│   └── Contribution_Matrix.md             # Individual/team task and GitHub commit log
└── Screenshots/
    ├── 01_Executive_Overview.png
    ├── 02_Trends.png
    ├── 03_Risk_Regions.png
    ├── 04_Shipping_Mode.png
    ├── 05_Region_Detail.png
    ├── 06_Mode_Tooltip.png
    ├── 07_Model_View.png
    └── 08_Check_Query.png
