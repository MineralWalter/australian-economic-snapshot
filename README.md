# Australian Economic Snapshot

An interactive Power BI dashboard exploring Australian economic indicators from 2016 onwards, using data from the Australian Bureau of Statistics (ABS) and Reserve Bank of Australia (RBA).

The project brings together population, employment, unemployment, inflation, wages, dwelling prices and cash rate data in a five-page report. I built it to practise working with multiple datasets, developing a shared data model and creating interactive reports using Power Query and DAX.

## Dashboard

The report is organised into five pages, moving from high-level economic snapshot into more focused labour-market, interactive metric and CPI analysis.

### 1. Australia Now

An overview of Australia's economy, bringing together five key indicators: unemployment, population, employment, CPI inflation and the cash rate target. Time-series charts provide additional context for employment and unemployment trends.

![Australia Now](Screenshots/01-australia-now.jpg)

### 2. Prices & Cost of Living

Compares CPI inflation, the CPI quarterly index, private- and public-sector wage growth, and mean dwelling prices.

The WPI chart compares quarter-on-quarter changes between the private and public sectors. A separate chart ranks the latest year-on-year CPI inflation rates across expenditure categories, with a benchmark showing the All Groups CPI rate.

Users can drill through from the category comparison to explore individual CPI categories in more detail.

![Prices & Cost of Living](Screenshots/02-prices-cost-of-living.jpg)

### 3. Labour Market

Explores employment and unemployment trends, with interactive filtering to compare male and female labour-market data while retaining the same report layout.

![Labour Market](Screenshots/03-labour-market.jpg)

### 4. Interactive Economic Metric

Uses a Field Parameter to switch between population, the CPI quarterly index and the cash rate target within a single time-series chart. Users can also adjust the reporting period.

The chart title and unit subtitle update according to the selected metric.

![Interactive Economic Metric](Screenshots/04-interactive-economic-metric.jpg)

### 5. CPI Category Detail

Provides a closer look at CPI movements across individual expenditure categories. The page includes CPI inflation over time, category-level year-on-year changes, the latest selected CPI inflation rate and index value, and a matrix showing the CPI category hierarchy.

The drillthrough page allows users to move from the broader category comparison into more detailed CPI analysis.

![CPI Deep Dive](Screenshots/05-cpi-deep-dive.jpg)

## Technical Implementation

### Data preparation and modelling

The project combines multiple datasets with different structures, measures and reporting frequencies.

The main tables in the Power BI model include:

- DimDate

- Population

- Labour Force

- CPI_from2016

- WPI

- Dwellings

- Cash Rate

A shared DimDate table supports consistent date filtering across the report.

Data preparation and modelling involved:

- Cleaning and transforming source data in Power Query.

- Standardising dates and measures across datasets.

- Separating CPI index values from inflation measures.

- Handling the CPI category hierarchy and its different levels.

- Creating DAX measures for employment, unemployment and other economic indicators.

- Validating calculations and filter behaviour across visuals.

- Accounting for differences in reporting frequency between datasets.

For total employment, the calculation uses the ABS Persons series rather than adding it together with the separate Male and Female observations, avoiding double-counting.

The cash-rate calculation also accounts for its different reporting frequency by retrieving the latest available observation on or before the selected report date.

### Interactive reporting and DAX

The report uses slicers, Field Parameters, drillthrough and navigation controls to let users explore the data rather than relying on static charts.

Custom DAX measures support:

- Employment and unemployment calculations.

- Latest available values.

- Cash rate selection based on the report date.

- CPI inflation calculations and the All Groups CPI benchmark.

- Dynamic chart titles and metric units.

Field Parameters

The Interactive Economic Metric page uses a Field Parameter to switch between three indicators without requiring separate charts.

```
Economic Metric = {
    ("Population Over Time", NAMEOF('Population'[Population]), 0),
    ("CPI Index Over Time", NAMEOF('CPI_from2016'[CPI Quarterly Index]), 1),
    ("Cash Rate Target Over Time", NAMEOF('Cash Rate'[Cash Rate Target Measure]), 2)
}
```

A separate DAX measure updates the chart subtitle to reflect the selected metric's unit:

```
Economic Metric Unit =
VAR MetricOrder =
    MAX('Economic Metric'[Economic Metric Order])
RETURN
    SWITCH(
        MetricOrder,
        0, "Unit: Millions of people",
        1, "Unit: Index points",
        2, "Unit: %",
        BLANK()
    )
```

### CPI Category Comparison

The latest CPI inflation chart compares individual category inflation rates against the All Groups CPI benchmark.

The benchmark is calculated using the latest available year-on-year inflation value for the All Groups CPI category. This provides a reference point for identifying categories experiencing inflation above or below the overall CPI rate.

## Data Sources

The dashboard combines Australian economic datasets from the **Australian Bureau of Statistics (ABS)** and the **Reserve Bank of Australia (RBA)**.

### Australian Bureau of Statistics

#### Consumer Price Index — June 2026

The CPI publication was used for detailed CPI data, including Table 17, which provides the category-level information used in the CPI analysis.

[ABS — Consumer Price Index, Australia, June 2026](https://www.abs.gov.au/statistics/economy/price-indexes-and-inflation/consumer-price-index-australia/jun-2026#data-downloads)

#### Labour Force, Australia

The Labour Force dataset was used for employment and unemployment analysis.

[ABS — Labour Force, Australia](https://www.abs.gov.au/statistics/labour/employment-and-unemployment/labour-force-australia/latest-release)

#### Population and components of change — national, states and territories

**Dataset:** `ERP_COMP_Q`
**Catalogue:** 3218.0
**Measure used:** Estimated Resident Population

[ABS Data Explorer — ERP_COMP_Q](https://dataexplorer.abs.gov.au/vis?tm=Population&pg=0&snb=239&df[ds]=PEOPLE_TOPICS&df[id]=ERP_COMP_Q&df[ag]=ABS&df[vs]=1.0.0&isAvailabilityDisabled=false&page=0)

#### Consumer Price Index (CPI)

**Dataset:** `CPI`
**Catalogue:** 6401.0
**Measure used:** CPI index and related CPI measures
**Index:** All groups CPI

[ABS Data Explorer — CPI](https://dataexplorer.abs.gov.au/vis?tm=Consumer%20Price%20Index%20%28CPI%29&pg=0&snb=7&df[ds]=ECONOMY_TOPICS&df[id]=CPI&df[ag]=ABS&df[vs]=2.0.0&isAvailabilityDisabled=false&page=0)

#### Wage Price Index

The Wage Price Index was used to compare changes in private-sector and public-sector wages over time.

**Dataset:** `WPI`
**Catalogue:** 6345.0
**Measure used:** Quarterly Index

[ABS Data Explorer — Wage Price Index](https://dataexplorer.abs.gov.au/vis?tm=Wage%20Price%20Index%20%28WPI%29&pg=0&snb=1&df[ds]=ECONOMY_TOPICS&df[id]=WPI&df[ag]=ABS&df[vs]=1.2.0&isAvailabilityDisabled=false&page=0)

#### Residential Dwellings: Values, Mean Price and Number by State and Territories

The dwelling-price dataset was used for mean residential dwelling prices.

**Dataset:** `RES_DWELL_ST`
**Catalogue:** 6416.0
**Measure used:** Mean price of residential dwellings

[ABS Data Explorer — Residential Dwellings](https://dataexplorer.abs.gov.au/vis?tm=Dwelling%20prices&pg=0&snb=27&df[ds]=ECONOMY_TOPICS&df[id]=RES_DWELL_ST&df[ag]=ABS&df[vs]=1.0.0&isAvailabilityDisabled=false&page=0)

### Reserve Bank of Australia

#### Cash Rate Target

The RBA cash-rate series was used for the cash rate target indicator in the dashboard.

[RBA — Cash Rate](https://www.rba.gov.au/statistics/cash-rate/)

## Selected Analysis

A few observations from the data used in the dashboard:

### Labour market

Total employment increased from approximately 11.91 million in 2016 to 14.81 million in 2026. The time-series charts also show the disruption around 2020 and the subsequent recovery in employment.

### Inflation

In the latest CPI category comparison used in the dashboard, All Groups CPI inflation was 3.50%.

Housing recorded the highest category inflation at 5.0%, followed by clothing and footwear at 4.9%, education at 4.8% and alcohol and tobacco at 4.5%. In comparison, furnishings and transport were both at 1.6%.

This highlights how inflation can vary considerably between expenditure categories, even when the overall CPI rate provides a single headline figure.

### Wages and cash rate

The WPI comparison allows quarter-on-quarter changes in private- and public-sector wages to be examined separately. The cash-rate series provides additional context when comparing monetary policy with inflation and labour-market trends.

These observations describe the data included in the report rather than attempting to make economic forecasts.

## Skills Demonstrated

This project was built to develop and demonstrate practical skills in:

* Power BI
* Power Query
* DAX
* Data modelling
* Data transformation
* Time-series analysis
* Interactive dashboard design
* Field parameters
* Dynamic titles
* Drillthrough
* Slicers and filtering
* Data validation
* Working with multiple datasets and reporting frequencies

## What I Learned

Building the dashboard provided practical experience beyond simply creating individual charts.

The main areas of learning were:

* Designing a multi-page report around a consistent analytical theme
* Modelling multiple datasets in Power BI
* Creating reusable DAX measures
* Working with date-based calculations
* Handling indicators reported at different frequencies
* Using field parameters to make visuals more interactive
* Creating dynamic titles based on user selections
* Building drillthrough workflows
* Balancing information density with dashboard readability

## Project Structure

```text
australian-economic-snapshot/
│
├── README.md
│
├── screenshots/
│   ├── 01-australia-now.png
│   ├── 02-prices-cost-of-living.png
│   ├── 03-labour-market.png
│   ├── 04-interactive-economic-metric.png
│   └── 05-cpi-deep-dive.png
│
└── powerbi/
    └── Australian_Economic_Snapshot.pbix
```

## Project Status

**Completed**

## Future Improvements

Potential future extensions could include:

* Adding additional economic indicators
* Expanding the time period as new data becomes available
* Adding geographical analysis where suitable data is available
* Introducing additional comparison and decomposition features
* Improving report navigation and accessibility

---

### About the Project

This project was created as part of my transition from learning Power BI concepts to applying them in a complete data-analysis workflow.

Rather than focusing only on individual Power BI features, the goal was to build a coherent report around a real-world dataset and practise the full process of preparing data, modelling it, creating measures, designing visuals and adding interactivity.
