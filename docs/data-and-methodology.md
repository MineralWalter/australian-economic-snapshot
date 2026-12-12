# Data and Methodology

This document explains the source files, main Power Query steps and calculation choices behind the Australian Economic Snapshot report.

The repository contains a saved data snapshot, not a live connection to the ABS or RBA. The reference periods below describe the files used in the report at the time it was finalised in December 2026.

## 1. Source data

The current model reads the following workbooks from data/raw/ABS/2026-10/.

| Model table | Workbook | Data and reference period | Frequency |
|---|---|---|---|
| CPI | CPI_latest.xlsx | Monthly CPI index and year-on-year percentage changes, including expenditure groups and categories; October 2026 snapshot | Monthly |
| CPI_from2016 | CPIolder_latest.xlsx | Longer quarterly All Groups CPI index history used for the index chart and annual comparison | Quarterly |
| WPI | WPI.xlsx | Seasonally adjusted Wage Price Index by sector, including index values and quarterly/year-on-year changes; September quarter 2026 | Quarterly |
| Labour Force | Labour force .xlsx | Seasonally adjusted employment, unemployment and participation series; October 2026 | Monthly |
| Dwellings | Dwellings.xlsx | Mean dwelling prices and number of residential dwellings by geography; September quarter 2026 | Quarterly |
| Cash Rate | Cashflow.xlsx | RBA cash rate target, change and effective date; includes the decision effective 9 December 2026 | On each effective date |

The workbooks are currently grouped under this folder. The folder name does not mean every series refers to October 2026; use the reference period inside each workbook and its source release. Cashflow.xlsx is the RBA cash-rate workbook, even though it is stored in the same folder as the ABS workbooks.

Population.xlsx is also present in the source folder and a Population table remains in the semantic model. Population is not a headline indicator or visual in the final five-page report.

### Official publications

- [ABS Consumer Price Index, Australia — October 2026](https://www.abs.gov.au/statistics/economy/price-indexes-and-inflation/consumer-price-index-australia/oct-2026)
- [ABS Wage Price Index, Australia — September 2026](https://www.abs.gov.au/statistics/economy/price-indexes-and-inflation/wage-price-index-australia/sep-2026)
- [ABS Labour Force, Australia — October 2026](https://www.abs.gov.au/statistics/labour/employment-and-unemployment/labour-force-australia/oct-2026)
- [ABS Total Value of Dwellings — September quarter 2026](https://www.abs.gov.au/statistics/economy/price-indexes-and-inflation/total-value-dwellings/sep-quarter-2026)
- [RBA Cash Rate Target](https://www.rba.gov.au/statistics/cash-rate/)

## 2. Data preparation in Power Query

### CPI

The monthly CPI query reads the relevant workbook sheets, skips publication metadata rows, keeps the observation columns, and reshapes the data so that each observation has a category, measure, date and value. Series descriptions are used to identify the CPI category and distinguish index numbers from year-on-year percentage changes.

The query combines the relevant CPI data and joins it to the CPI level mapping. That mapping identifies the category level and parent expenditure group. It is used to separate the main expenditure groups from their lower-level subcategories on the drillthrough page.

The quarterly CPI index is loaded separately into CPI_from2016. Keeping it separate from the monthly category dataset avoids treating the two series as if they had the same history or frequency.

### Wage Price Index

The WPI query removes the workbook's non-data rows, fills down the adjustment type and sector labels, keeps quarterly observations, and filters to seasonally adjusted data. It converts the quarter label into a date for the shared calendar and keeps the sector information.

The model retains the private, public and combined private-and-public series. The comparison chart uses the private and public year-on-year rates alongside the annual change calculated from the quarterly CPI index. The Page 1 wage KPI uses the combined private-and-public series.

### Labour Force

The Labour Force query removes the workbook's metadata rows and reshapes the time-series columns into rows. It joins the series metadata, filters to seasonally adjusted observations, and derives the measure and sex fields used in the report.

The final table keeps the relevant employed total, unemployment rate and participation rate series. Sex is represented as Persons, Males or Females. Persons is the published total series; the male and female series are not added together to create it.

### Dwelling data

The dwelling query skips the workbook header rows, fills down the measure labels, keeps quarterly observations and identifies the units from the source measure descriptions. It then unpivots the state and territory columns so geography is stored as a Region field.

Quarter labels are converted to dates for the calendar relationship. The source values for mean dwelling price are in thousands of dollars, so the price measure multiplies the value by 1,000 to display Australian dollars. The dwelling-count measure converts the source's thousands of dwellings to millions for the KPI and chart.

### Cash rate

The cash-rate query removes the workbook title and metadata rows, keeps the decision date, change in target and new target, then applies the relevant date and number types. It retains observations from 2016 onwards.

The cash rate is event-based: a new observation appears when the target changes. It is not a monthly series like CPI or Labour Force.

## 3. Data model

The semantic model uses a shared DimDate calendar covering 1 January 2016 to 31 December 2026. The monthly CPI, quarterly CPI index, WPI, Labour Force, Population, Dwellings and Cash Rate tables are related to that calendar through their date fields.

The date table gives the report a consistent way to filter and display time-based data. It does not make the underlying series the same frequency. A quarterly observation remains quarterly even when it appears on a shared date axis.

For the WPI and dwelling queries, quarter labels are represented by the first month of the relevant quarter. This is a date key used for modelling and chart alignment; it is not the publication date of the source release.

## 4. Calculation choices

### Latest observations

A recurring issue in time-series reporting is the difference between the latest value and the maximum value. A measure using MAX on a value column can return a historical high even when the series has since moved down.

For the latest-value KPI cards and CPI subcategory ranking, the measures first identify the latest date for the relevant series and then retrieve the value for that date. This keeps the displayed KPI tied to the latest observation rather than the largest historical observation.

### CPI inflation

The monthly CPI category measures use the year-on-year percentage-change values supplied in the ABS source data.

The quarterly CPI year-on-year rate used in the wage comparison is calculated from the quarterly index:

(Current quarterly index - index for the same quarter one year earlier) / index for the same quarter one year earlier.

The CPI detail page filters the selected expenditure group at Level 1 and its individual subcategories at Level 2. The All Groups CPI benchmark removes the selected category filters so that the national reference line and KPI remain available during drillthrough.

The difference card is calculated as selected-group inflation minus All Groups CPI inflation. It is displayed in percentage points (pp), not as a percentage difference.

### Wage growth

The WPI source provides quarterly and year-on-year changes. The report's wage comparison uses the year-on-year measures for the private and public sectors and plots them at quarterly observation dates. The overall wage KPI uses the combined private-and-public sector series.

The combined series is stored in the source as a percentage number, so the KPI measure divides it by 100 before applying percentage formatting.

This comparison shows two annual change rates side by side. It is not a direct measure of real wages or household purchasing power.

### Labour-market measures

The labour-force measures use the seasonally adjusted series. The overall figures use Persons, while the slicer allows a reader to select Males or Females.

The employment measures convert the source's thousands of people into millions for display. The unemployment and participation rates are divided by 100 so they can be formatted as percentages in Power BI.

### Dwelling measures

Mean dwelling price is converted from thousands of Australian dollars to dollars. The number of residential dwellings is converted from thousands to millions.

The regional slicer changes the geography used by the dwelling visuals. Mean price is an average across the dwelling stock, not a median price or a direct measure of housing affordability.

### Cash rate

The cash-rate measure uses the latest effective date on or before the selected report date. This means a date between RBA decisions continues to show the rate that was in force at that time, rather than returning a blank.

## 5. Reporting periods in the saved snapshot

| Dataset | Latest reference period in the report |
|---|---|
| Monthly CPI | October 2026 |
| Labour Force | October 2026 |
| WPI | September quarter 2026 |
| Quarterly CPI index | Latest quarterly observation available in the saved workbook |
| Dwellings | September quarter 2026 |
| Cash rate | Effective 9 December 2026 |

These periods should be checked again whenever the source workbooks are replaced. The latest month in one dataset does not imply that every other dataset has an observation for that same month.

## 6. Limitations and interpretation

- **The report is a snapshot.** The workbooks are saved in the repository. The report does not automatically retrieve new releases.
- **The series have different frequencies and coverage.** Monthly CPI category data has a shorter history than the quarterly CPI index series. The start and end dates should be read from each chart rather than assumed to be identical.
- **CPI category rates are not contributions.** A high year-on-year inflation rate does not, by itself, show how much that category contributed to the All Groups CPI movement. The report ranks category inflation rates; it does not calculate contribution weights.
- **WPI is not individual take-home pay.** It measures changes in the price of labour and does not describe every worker's pay outcome.
- **CPI is an average measure.** Individual households have different spending patterns, so their personal cost-of-living experience may differ.
- **Mean dwelling price is not a measure of affordability.** It is an average and can change with the mix of dwellings. The report does not include mortgage rates, household incomes or purchase costs.
- **The cash rate is not a mortgage rate.** It is the RBA's policy target and does not equal the rate paid by every borrower.
- **The analysis is descriptive.** Co-movement between inflation, wages, housing and interest rates does not establish causation, and the report does not make forecasts.

## 7. Opening and refreshing the PBIP project

The editable Power BI Project is in Powerbi/PowerBiProjectFiles/. The model's ProjectRoot parameter currently contains an absolute folder path from the original development computer.

On another computer:

1. Clone the repository.
2. Open Powerbi/PowerBiProjectFiles/Australian_Economic.pbip in Power BI Desktop.
3. In Power Query, open Manage Parameters and update ProjectRoot to the local repository folder that contains the data directory.
4. Refresh the model and check that the expected source tables load.
5. Check the latest dates and headline values before relying on the refreshed report.

If a source workbook is replaced with a later release, keep the expected file name and sheet structure or update the corresponding Power Query steps. A refresh is not complete until the reporting periods and key measures have been checked against the source release.
