# Australian Economic Snapshot

An interactive Power BI report exploring prices, wages, the labour market, housing and interest rates in Australia.

I built this project because I wanted to work with real economic data rather than another small practice dataset. The ABS and RBA publish useful information, but it sits across different releases, spreadsheets and reporting periods. I wanted to bring several of those series into one report so a reader can start with the national picture, compare related indicators, and then look more closely at a particular part of the CPI.

The report is descriptive. It helps make the data easier to explore; it does not forecast the economy or claim that one indicator causes another.

## What I wanted the report to answer

- How has consumer price inflation changed, and are some expenditure groups moving differently from the overall CPI?
- How has wage growth compared with price growth?
- What has been happening to employment, unemployment and labour-force participation?
- How have dwelling prices and the number of dwellings changed over time?
- How does the RBA cash rate fit into the wider picture?

## The report

The report has four main analysis pages and a fifth page used for CPI drillthrough.

### 1. Australia Now

A starting point for the latest national indicators: CPI inflation, wage growth, unemployment, employment and the cash rate target. The employment and unemployment charts add some history behind the headline figures.

![Australia Now](Screenshots/01-australia-now.jpg)

### 2. Prices & Cost of Living

This page looks at prices from a few angles. It includes the All Groups CPI index over time, an annual wage-growth comparison for the private and public sectors against annual CPI inflation, and a ranking of the latest year-on-year inflation rates across CPI expenditure groups.

The wage-growth chart uses quarterly observations and compares annual rates of change. It is a comparison of two indicators, not a calculation of real wages.

Selecting an expenditure group opens the CPI Category Detail drillthrough page.

![Prices & Cost of Living](Screenshots/02-prices-cost-of-living.jpg)

### 3. Labour Market

This page follows employment, unemployment and participation over time. The Sex slicer lets the reader view the Persons, Males or Females series. Persons is kept as its own ABS series; it is not calculated by adding the male and female observations together.

![Labour Market](Screenshots/03-labour-market.jpg)

### 4. Housing & Interest Rates

This page brings together mean residential dwelling prices, the number of residential dwellings and the RBA cash rate target. A regional selection can be used to examine dwelling series outside the Australia total.

The cash rate is shown as a policy target. It is not a mortgage-rate series.

![Housing & Interest Rates](Screenshots/04-interactive-economic-metric.jpg)

### 5. CPI Category Detail

This is a drillthrough page rather than a page readers need to visit from the main navigation. It takes the selected expenditure group from Page 2 and shows its latest inflation rate beside the All Groups CPI benchmark.

The page also compares the selected group with the national CPI trend, ranks its Level 2 subcategories by their latest annual inflation rate, and lists each subcategory's inflation rate and CPI index. The dynamic heading makes it clear which expenditure group is being examined.

![CPI Category Detail](Screenshots/05-cpi-deep-dive.jpg)

## A snapshot of the data

The figures below are the latest observations included in this saved report snapshot. They do not all refer to the same month or quarter.

| Indicator | Observation in the report | Reference period |
|---|---:|---|
| All Groups CPI inflation | 4.9% year-on-year | October 2026 |
| Wage Price Index, private and public combined | 3.5% year-on-year | September quarter 2026 |
| Employment, Persons, seasonally adjusted | 14.739 million | October 2026 |
| Unemployment rate, Persons, seasonally adjusted | 4.9% | October 2026 |
| Participation rate, Persons, seasonally adjusted | 66.6% | October 2026 |
| Mean price of residential dwellings, Australia | $1,050,200 | September quarter 2026 |
| Number of residential dwellings, Australia | 11.574 million | September quarter 2026 |
| RBA cash rate target | 4.85% | Effective 9 December 2026 |

The different reference periods are intentional. CPI and labour-force indicators are monthly in this snapshot, WPI and dwelling data are quarterly, and the cash rate changes on its effective date. The report labels those periods rather than presenting the measures as if they were all released together.

## How I built it

I used Power Query to prepare the source workbooks and DAX to create measures for the report. A shared DimDate table connects the time-based datasets so the visuals can use a consistent date axis and date filtering.

A few decisions took more care than simply adding fields to charts:

- **Keeping different frequencies clear.** The model keeps the monthly CPI category data separate from the longer quarterly CPI index series. The wage-growth comparison uses quarterly observations and annual rates of change.
- **Using the right labour-force total.** The ABS Persons series is used for the overall figures. Males and Females remain separate options in the slicer, rather than being added to create a total.
- **Handling the cash rate by effective date.** The measure returns the latest cash-rate target that was in effect on or before the selected report date. This suits a series that only changes when the RBA makes a decision.
- **Using the latest observation, not the largest value.** For KPI cards and the CPI subcategory ranking, the measure finds the latest date first and then retrieves the value for that date. This avoids displaying an earlier peak when the series has since fallen.
- **Keeping CPI category levels.** The CPI category mapping distinguishes the main expenditure groups from their lower-level subcategories. That supports both the group comparison on Page 2 and the more detailed drillthrough on Page 5.

The model and the Power Query steps are included in the Power BI Project file. The [project brief](docs/project-brief.md) sets out the questions and scope, while [Data and Methodology](docs/data-and-methodology.md) explains the source files, transformations, measures and limitations.

## Data sources

The report uses official data from the Australian Bureau of Statistics and the Reserve Bank of Australia.

| Source | Data used | Release included in this snapshot |
|---|---|---|
| [ABS Consumer Price Index, Australia](https://www.abs.gov.au/statistics/economy/price-indexes-and-inflation/consumer-price-index-australia/oct-2026) | Monthly CPI and expenditure-group inflation; quarterly CPI index history | October 2026 |
| [ABS Wage Price Index, Australia](https://www.abs.gov.au/statistics/economy/price-indexes-and-inflation/wage-price-index-australia/sep-2026) | Seasonally adjusted WPI, including private and public sectors | September quarter 2026 |
| [ABS Labour Force, Australia](https://www.abs.gov.au/statistics/labour/employment-and-unemployment/labour-force-australia/oct-2026) | Seasonally adjusted employment, unemployment and participation | October 2026 |
| [ABS Total Value of Dwellings](https://www.abs.gov.au/statistics/economy/price-indexes-and-inflation/total-value-dwellings/sep-quarter-2026) | Mean dwelling price and number of residential dwellings | September quarter 2026 |
| [RBA Cash Rate Target](https://www.rba.gov.au/statistics/cash-rate/) | Cash rate target and effective dates | Effective 9 December 2026 |

The saved workbooks used by the model are in the data folder. The snapshot is not connected to a live feed, so the figures will not update automatically when a new ABS or RBA release becomes available.

## Opening the report

There are two ways to view the project:

- **Power BI report:** Open Powerbi/Australian_Economic.pbix for the saved report.
- **Editable Power BI Project:** Open Powerbi/PowerBiProjectFiles/Australian_Economic.pbip to inspect the report and semantic model.

If you open the PBIP project on another computer, update the ProjectRoot parameter in Power Query first. Set it to the local folder where you cloned this repository (the folder that contains the data directory), then refresh the model. The parameter currently contains a path from my own computer, so it will not work unchanged on another machine.

## What I learned

The part that took the most thought was getting datasets with different structures and reporting frequencies to work together without losing what made each one different. I had to pay attention to how the ABS labels its series, how quarterly dates are represented, when a KPI should ignore a date filter, and when it should respect one.

I also learned that a measure can return a number that looks reasonable but still answer the wrong question. Using MAX on a value column, for example, can return a historical high rather than the latest observation. Checking the result against the time-series chart and the source release was an important part of building the report.

This project gave me practical experience with Power Query, DAX, data modelling, time-series analysis and designing a report that people can move through rather than just look at.

## Project files

- Powerbi/ contains the PBIX export and the editable PBIP project.
- data/raw/ contains the source workbooks used by the model.
- Screenshots/ contains the report page images and a PDF export.
- docs/ contains the project brief and data/methodology notes.

The project is a saved, descriptive snapshot of official Australian data. It is not an automated reporting pipeline, economic forecast or substitute for the original ABS and RBA publications.
