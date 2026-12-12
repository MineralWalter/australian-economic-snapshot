# Project Brief — Australian Economic Snapshot

## Why I built it

I wanted to build a Power BI report around a real question rather than make a collection of unrelated charts. The question was straightforward: what has been happening across Australia's prices, wages, labour market, housing and interest rates, and how can those indicators be explored together?

The source data is publicly available, but it is spread across ABS and RBA releases. Each dataset has its own structure and reporting frequency. I wanted to bring the main series into one report without hiding those differences.

## The problem this project addresses

This project does not try to solve inflation, housing affordability or any other economic issue. It addresses a smaller analysis problem: it can take time to move between separate spreadsheets just to understand the latest position and the longer-term trend.

The report provides one starting point for that exploration. It shows the latest available observations, gives each measure a visible reference period, and lets the reader move from an overall CPI comparison to a selected expenditure group and its subcategories.

## Who the report is for

The intended reader is someone who wants a clear overview of Australian economic indicators without having to work through several source workbooks first. That could be a general reader, a student, or someone doing entry-level business or economic analysis.

The report is designed to be explored, but it should also make sense when viewed page by page.

## Questions covered

### Prices and wages

- How has the All Groups CPI index changed over time?
- How do annual CPI inflation rates differ between expenditure groups?
- How have private- and public-sector wages changed over time?
- How does annual wage growth compare with annual CPI inflation?

### Labour market

- How have employment, unemployment and participation changed?
- How do the Persons, Males and Females series compare?

### Housing and interest rates

- How have mean dwelling prices and the number of dwellings changed?
- How has the RBA cash rate target changed over the same broad period?
- How does the selected region compare with the Australia total?

### CPI detail

- How does a selected expenditure group compare with All Groups CPI?
- Which subcategories have the highest latest year-on-year inflation?
- What are the latest inflation and index values for those subcategories?

## Scope and approach

The report uses national-level ABS and RBA data from 2016 onwards where the relevant series provide that coverage. Some detailed monthly CPI category data has a shorter history than the quarterly CPI index series.

The finished report has five pages:

1. Australia Now — a national overview.
2. Prices & Cost of Living — CPI and wage-growth comparisons.
3. Labour Market — employment, unemployment and participation.
4. Housing & Interest Rates — dwelling prices, dwelling numbers and the RBA cash rate target.
5. CPI Category Detail — a drillthrough page for an expenditure group selected on Page 2.

The data is prepared in Power Query, modelled in Power BI with a shared date table, and analysed using DAX measures. The source releases do not all have the same frequency, so the report keeps monthly and quarterly indicators distinct and labels their reference periods.

## What is outside the scope

- Forecasting inflation, employment, dwelling prices or interest rates.
- Proving that movements in one indicator caused movements in another.
- Estimating the cost of living for a particular household.
- Measuring each CPI category's contribution to total inflation. The category chart shows inflation rates, not contribution weights.
- Providing mortgage rates, individual wage outcomes or a full measure of housing affordability.
- Replacing the original ABS and RBA releases.

These boundaries matter. For example, WPI measures changes in the price of labour, not the take-home pay of every worker. Mean dwelling price is an average, not the price a typical buyer will pay. CPI is an economy-wide measure and will not match every household's spending pattern.

## Deliverables

- An interactive five-page Power BI report, including CPI drillthrough.
- An editable PBIP project and a PBIX report export.
- Source workbooks used by the model.
- A README describing the project and its main findings.
- Data and methodology notes covering transformations, measures and limitations.

## What I wanted to learn

I wanted practical experience bringing several official datasets into one model, working with monthly and quarterly observations, writing DAX measures that return the intended value, and building a report where the navigation and comparisons help the reader understand the data.

The finished report is descriptive and exploratory. The aim is to make official data easier to inspect and compare, while being clear about what the data can and cannot tell us.
