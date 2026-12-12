# Data and Methodology

This document describes the source workbooks, Power Query preparation and main calculation choices used in the Australian Economic Snapshot report.

The repository contains a saved data snapshot, not a live connection to the ABS or RBA. The reference periods below describe the workbooks used for the report in December 2026.

## 1. Source data

The model reads the following workbooks from data/raw/ABS/2026-10/.

| Model table | Workbook | Data used | Frequency / reference period |
|---|---|---|---|
| CPI | CPI_latest.xlsx | CPI index and year-on-year percentage changes by expenditure group and category | Monthly; October 2026 |
| CPI_from2016 | CPIolder_latest.xlsx | Longer All Groups CPI index history used for the quarterly chart and annual comparison | Quarterly; latest period in the saved workbook |
| WPI | WPI.xlsx | Seasonally adjusted WPI by sector, including index values and quarterly/year-on-year changes | Quarterly; September quarter 2026 |
| Labour Force | Labour force .xlsx | Seasonally adjusted employment, unemployment and participation series | Monthly; October 2026 |
| Dwellings | Dwellings.xlsx | Mean dwelling price and number of residential dwellings by geography | Quarterly; September quarter 2026 |
| Cash Rate | Cashflow.xlsx | RBA cash rate target, change and effective date | On each effective date; includes 9 December 2026 |

The folder name is a snapshot label; it does not mean every workbook contains October 2026 observations. The reference period for each series is shown above. Cashflow.xlsx is the RBA cash-rate workbook, although it is stored in the same folder as the ABS workbooks.

Population.xlsx is also in the source folder, and a Population table remains in the semantic model. It is not used as a visual or headline indicator in the final report.

### Official publications

- [ABS Consumer Price Index, Australia — October 2026](https://www.abs.gov.au/statistics/economy/price-indexes-and-inflation/consumer-price-index-australia/oct-2026)
- [ABS Wage Price Index, Australia — September 2026](https://www.abs.gov.au/statistics/economy/price-indexes-and-inflation/wage-price-index-australia/sep-2026)
- [ABS Labour Force, Australia — October 2026](https://www.abs.gov.au/statistics/labour/employment-and-unemployment/labour-force-australia/oct-2026)
- [ABS Total Value of Dwellings — September quarter 2026](https://www.abs.gov.au/statistics/economy/price-indexes-and-inflation/total-value-dwellings/sep-quarter-2026)
- [RBA Cash Rate Target](https://www.rba.gov.au/statistics/cash-rate/)

## 2. Data preparation in Power Query

### CPI

The monthly CPI query reads the source workbook sheets, skips publication metadata, keeps the observation fields and reshapes the data so each row represents a category, measure, date and value. It uses the ABS series description to identify the CPI category and distinguish index numbers from year-on-year percentage changes.

The monthly CPI series in this report uses the ABS weighted average of eight capital cities, which is the national monthly measure. The query combines the relevant CPI data and joins it to the CPI level mapping. The mapping assigns category levels and parent expenditure groups. This is what lets the report move from the main expenditure groups on Page 2 to their subcategories on the drillthrough page.

The longer quarterly All Groups CPI index is loaded separately into CPI_from2016. Keeping it separate preserves the distinction between the monthly category dataset and the quarterly index history.

### Wage Price Index

The WPI query removes non-data rows, fills down the adjustment type and sector labels, keeps quarterly observations and filters to seasonally adjusted data. Quarter labels are converted into dates for the shared calendar.

The model retains the private, public and combined private-and-public series. The comparison chart uses the private and public year-on-year rates alongside the annual rate calculated from the quarterly CPI index. The Page 1 wage KPI uses the combined private-and-public series.

### Labour Force

The Labour Force query removes workbook metadata, reshapes the time-series columns into rows and joins the series metadata. It then filters to seasonally adjusted observations and derives the measure and sex fields used in the report.

The final table keeps the employment, unemployment-rate and participation-rate series used by the visuals. Sex is represented as Persons, Males or Females. Persons is the published total series; the male and female observations are not added together to create it.

### Dwelling data

The dwelling query skips the workbook header rows, fills down the measure labels, keeps quarterly observations and identifies units from the source descriptions. It unpivots the state and territory columns so geography is stored in a single Region field.

Quarter labels are converted to dates for the calendar relationship. The mean dwelling price source value is in thousands of dollars, so the price measure multiplies it by 1,000 to display Australian dollars. The dwelling-count measure converts thousands of dwellings to millions for display.

### Cash rate

The cash-rate query removes the workbook title and metadata rows, keeps the decision date, change in target and new target, and applies the relevant data types. It retains observations from 2016 onwards.

The cash rate is event-based: a new observation appears when the target changes. It is not a monthly series like CPI or Labour Force.

## 3. Data model

The semantic model uses a shared DimDate calendar from 1 January 2016 to 31 December 2026. The CPI, quarterly CPI index, WPI, Labour Force, Population, Dwellings and Cash Rate tables are related to that calendar through their date fields.

The calendar provides a consistent date axis and date filtering across the report. It does not change the frequency of the source series: a quarterly observation remains quarterly.

For WPI and dwelling data, quarter labels are represented by the first month of the relevant quarter. This date is used as the model's date key; it is not the release date of the source publication.

## 4. Main calculation choices

### Latest observations

A measure that takes MAX of a value column can return a historical high rather than the latest observation. For measures such as mean dwelling price and the CPI subcategory ranking, the DAX first identifies the latest date for the selected series, then retrieves the value for that date.

This distinction matters when a series rises and later falls. The largest value is not necessarily the current one.

### CPI inflation

The monthly CPI category measures use the year-on-year percentage-change values supplied in the ABS source data.

The quarterly CPI year-on-year rate used in the wage comparison is calculated from the quarterly index:

(Current quarter index - index for the same quarter one year earlier) / index for the same quarter one year earlier

The CPI detail page filters the selected expenditure group at Level 1 and its subcategories at Level 2. The All Groups CPI benchmark removes the selected category filters so the national reference remains visible during drillthrough.

The difference card is selected-group inflation minus All Groups CPI inflation. It is shown in percentage points (pp), not as a percentage difference.

### Wage growth

The wage comparison uses the WPI year-on-year rates for the private and public sectors, displayed at quarterly observation dates. The overall wage KPI uses the combined private-and-public series.

The combined WPI rate is stored in the source as a percentage number, so the KPI measure divides it by 100 before applying percentage formatting.

The chart compares two annual change rates. It does not calculate real wages or directly measure household purchasing power.

### Labour-market measures

The report uses seasonally adjusted labour-force data. Overall figures use the Persons series; the slicer allows readers to switch to Males or Females.

Employment values are converted from thousands of people to millions for display. Unemployment and participation rates are divided by 100 so they can be formatted as percentages in Power BI.

### Dwelling measures

Mean dwelling price is converted from thousands of Australian dollars to dollars. The number of residential dwellings is converted from thousands to millions.

The regional slicer changes the geography used by the dwelling visuals. Mean price is an average, not a median price or a direct measure of housing affordability.

### Cash rate

The cash-rate measure finds the latest effective date on or before the selected report date. A date between RBA decisions therefore shows the rate that was in force at that time.

## 5. Reference periods in the saved report

| Dataset | Reference period |
|---|---|
| Monthly CPI | October 2026 |
| Labour Force | October 2026 |
| WPI | September quarter 2026 |
| Quarterly CPI index | Latest quarterly observation in the saved workbook |
| Dwellings | September quarter 2026 |
| Cash rate | Effective 9 December 2026 |

These periods should be checked whenever the source workbooks are replaced. The latest month in one dataset does not mean every other dataset has an observation for that same month.

## 6. Limitations

- **Saved snapshot:** the workbooks are stored in the repository. The report does not retrieve new releases automatically.
- **Different coverage and frequency:** monthly CPI category data has a shorter history than the quarterly CPI index. Not every chart starts or ends on the same date.
- **Inflation versus contribution:** the CPI category visual ranks year-on-year inflation rates. It does not show each category's contribution to the All Groups CPI movement.
- **WPI:** the Wage Price Index measures changes in the price of labour. It does not describe every worker's pay outcome or take-home pay.
- **CPI:** household spending differs, so an individual's experience of price changes may not match the CPI.
- **Dwelling prices:** mean price can change with the mix of dwellings and is not, by itself, a measure of affordability.
- **Cash rate:** the RBA cash rate target is not the mortgage rate paid by an individual borrower.
- **Interpretation:** the report is descriptive. Changes moving together do not establish that one caused the other, and the report does not make forecasts.

## 7. Opening and refreshing the PBIP project

The editable Power BI Project is in Powerbi/PowerBiProjectFiles/. The ProjectRoot parameter currently contains an absolute folder path from the original development computer.

On another computer:

1. Clone the repository.
2. Open Powerbi/PowerBiProjectFiles/Australian_Economic.pbip in Power BI Desktop.
3. In Power Query, open Manage Parameters and set ProjectRoot to the local repository folder containing the data directory.
4. Refresh the model and check that the expected source tables load.
5. Check the latest dates and key values against the relevant ABS and RBA releases.

When replacing a source workbook, keep the expected file name and sheet structure or update the related Power Query steps. A successful refresh only confirms that the query ran; the date coverage and key measures still need to be checked.
