# Australian Economic Snapshot

An interactive Power BI report exploring prices, wages, the labour market, housing and interest rates in Australia.

I started this project to get beyond practice datasets and work with official data that needs some preparation before it can be analysed. The ABS and RBA publish useful economic series, but they are spread across different releases and use different reporting periods. I wanted to see whether I could bring them into one report while keeping those differences clear.

The report gives readers a place to start with the national picture, compare related indicators and look more closely at CPI expenditure groups. It is descriptive rather than predictive: the aim is to make the data easier to explore, not to explain every cause behind an economic movement.

## Questions I explored

- How has consumer price inflation changed, and which expenditure groups have moved differently from the overall CPI?
- How does annual wage growth compare with annual CPI inflation?
- What has happened to employment, unemployment and labour-force participation?
- How have dwelling prices and dwelling numbers changed?
- How has the RBA cash rate target changed over time?

## The report

There are four overview pages and a fifth page designed for CPI drillthrough.

### 1. Australia Now

A national overview of the latest CPI inflation, wage growth, unemployment, employment and cash rate target figures, with employment and unemployment trends for context.

![Australia Now](Screenshots/01-australia-now.jpg)

### 2. Prices & Cost of Living

This page brings together the All Groups CPI quarterly index, annual wage-growth trends for the private and public sectors, and the latest year-on-year inflation rates across CPI expenditure groups.

The wage chart compares annual rates at quarterly observation dates. It is not a real-wage calculation. Selecting an expenditure group opens its CPI Category Detail page.

![Prices & Cost of Living](Screenshots/02-prices-cost-of-living.jpg)

### 3. Labour Market

Employment, unemployment and participation trends, with a Sex slicer to switch between the ABS Persons, Males and Females series. Persons is taken from the published total series, not calculated by adding the male and female observations.

![Labour Market](Screenshots/03-labour-market.jpg)

### 4. Housing & Interest Rates

Mean residential dwelling prices, the number of residential dwellings and the RBA cash rate target. The regional slicer lets readers switch between Australia and individual states and territories. The cash rate is the RBA policy target, not a mortgage rate.

![Housing & Interest Rates](Screenshots/04-interactive-economic-metric.jpg)

### 5. CPI Category Detail

This page is designed to be reached through drillthrough from the category chart on Page 2. It shows the selected expenditure group's latest inflation rate against the All Groups CPI benchmark, compares their trends, and breaks the selected group down into Level 2 subcategories.

The subcategory chart and table use the latest available annual inflation and CPI index values. The page title changes with the selected expenditure group.

![CPI Category Detail](Screenshots/05-cpi-deep-dive.jpg)

## Figures in this report snapshot

These are the latest observations in the saved report. They have different reference periods, so they should not be read as if they were all measured in the same month.

| Indicator | Value | Reference period |
|---|---:|---|
| All Groups CPI inflation | 4.9% | October 2026 |
| Wage Price Index, all sectors | 3.5% | September quarter 2026 |
| Employment, Persons, seasonally adjusted | 14.739 million | October 2026 |
| Unemployment rate, Persons, seasonally adjusted | 4.9% | October 2026 |
| Participation rate, Persons, seasonally adjusted | 66.6% | October 2026 |
| Mean price of residential dwellings, Australia | $1,050,200 | September quarter 2026 |
| Number of residential dwellings, Australia | 11.574 million | September quarter 2026 |
| RBA cash rate target | 4.85% | Effective 9 December 2026 |

## How I built it

I prepared the source workbooks in Power Query and created the report measures in DAX. A shared DimDate table connects the time-based datasets, while each source keeps its own reporting frequency and coverage.

A few modelling choices were particularly important:

- **Different reporting frequencies:** monthly CPI category data is kept separate from the longer quarterly All Groups CPI index series. The wage comparison uses quarterly observations and annual rates of change.
- **Labour-force totals:** the ABS Persons series is used for overall employment and unemployment figures. Males and Females are separate slicer options, not components added together to produce the total.
- **Cash-rate dates:** the measure returns the latest target effective on or before the selected report date, so a date between RBA decisions still shows the rate that was in force.
- **Latest values:** for measures such as mean dwelling price and the CPI subcategory ranking, DAX identifies the latest observation date before retrieving the value. This avoids showing a historical maximum as though it were current.
- **CPI hierarchy:** a category mapping connects the main expenditure groups with their lower-level subcategories, which supports the drillthrough page.

The [project brief](docs/project-brief.md) explains the purpose and scope. [Data and Methodology](docs/data-and-methodology.md) covers the source files, Power Query steps, calculations and limitations in more detail.

## Data sources

The report uses official data from the Australian Bureau of Statistics (ABS) and the Reserve Bank of Australia (RBA).

| Source | Data used | Reference period in this snapshot |
|---|---|---|
| [ABS Consumer Price Index](https://www.abs.gov.au/statistics/economy/price-indexes-and-inflation/consumer-price-index-australia/oct-2026) | Monthly CPI and expenditure-group inflation; quarterly CPI index history | October 2026 |
| [ABS Wage Price Index](https://www.abs.gov.au/statistics/economy/price-indexes-and-inflation/wage-price-index-australia/sep-2026) | Seasonally adjusted WPI by sector | September quarter 2026 |
| [ABS Labour Force](https://www.abs.gov.au/statistics/labour/employment-and-unemployment/labour-force-australia/oct-2026) | Seasonally adjusted employment, unemployment and participation | October 2026 |
| [ABS Total Value of Dwellings](https://www.abs.gov.au/statistics/economy/price-indexes-and-inflation/total-value-dwellings/sep-quarter-2026) | Mean dwelling price and dwelling numbers by geography | September quarter 2026 |
| [RBA Cash Rate Target](https://www.rba.gov.au/statistics/cash-rate/) | Cash rate target and effective dates | Effective 9 December 2026 |

The workbooks used by the model are saved in data/raw/. The report is not connected to a live feed, so it will not update automatically when new releases become available.

## Opening the report

- **PBIX:** Open Powerbi/Australian_Economic.pbix to view the saved report.
- **PBIP:** Open Powerbi/PowerBiProjectFiles/Australian_Economic.pbip to inspect the editable report and semantic model.

The PBIP project's ProjectRoot parameter currently points to a folder on my computer. On another machine, update it in Power Query to the local repository folder containing the data directory, then refresh the model. The refresh should be checked against the latest dates and source values before using the report.

## What I learned

The main challenge was getting datasets with different structures and reporting periods to work together without treating them as if they were the same thing. I had to pay attention to ABS series labels, quarterly date handling, filter context and the difference between a latest value and a historical maximum.

I also learned to check whether a measure was answering the question I intended. A number can look plausible and still be wrong for the visual if it returns the largest value in the series rather than the latest observation. Comparing the DAX result with the time-series chart and source release became an important part of the process.

This project gave me practical experience with Power Query, DAX, data modelling, time-series analysis and building an interactive report around real data.

## Repository layout

- Powerbi/ — PBIX export and editable PBIP project.
- data/raw/ — source workbooks used by the model.
- Screenshots/ — report page images and PDF export.
- docs/ — project brief and data/methodology notes.
