# Project Brief — Australian Economic Snapshot

## Purpose

I wanted to build a Power BI report around real Australian economic data rather than a collection of unrelated practice charts. The ABS and RBA publish a range of useful indicators, but the data is spread across separate releases and reported at different frequencies.

This project brings selected series into one report so readers can review the latest available figures, follow longer-term trends and explore differences between CPI expenditure groups.

It does not aim to explain the causes of inflation or housing-price movements. Its purpose is narrower: make several official indicators easier to view and compare without hiding how each one is measured.

## Intended audience

Readers who want an accessible overview of Australian economic indicators, including students, general readers and people doing entry-level business or economic analysis.

## Questions covered

### Prices and wages
- How has the All Groups CPI index changed over time?
- How do annual inflation rates differ between CPI expenditure groups?
- How have private- and public-sector wages changed?
- How does annual wage growth compare with annual CPI inflation?

### Labour market
- How have employment, unemployment and participation changed?
- How do the Persons, Males and Females series compare?

### Housing and interest rates
- How have mean dwelling prices and dwelling numbers changed?
- How does the RBA cash rate target change over time?
- How do dwelling measures change when switching between Australia and individual states or territories?

### CPI detail
- How does a selected expenditure group compare with All Groups CPI?
- Which of its subcategories have the highest latest year-on-year inflation?
- What are the latest inflation and index values for those subcategories?

## Scope and approach

The report covers ABS and RBA data from 2016 onwards where the source series provide that history. Most of the analysis is national. The dwelling dataset also includes state and territory observations, which can be selected on the Housing & Interest Rates page.

The finished report has five pages:

1. **Australia Now** — national overview and selected latest indicators.
2. **Prices & Cost of Living** — CPI and wage-growth comparisons.
3. **Labour Market** — employment, unemployment and participation.
4. **Housing & Interest Rates** — dwelling prices, dwelling numbers and the RBA cash rate target.
5. **CPI Category Detail** — drillthrough analysis for a selected expenditure group.

Data preparation is done in Power Query. The Power BI model uses a shared date table and DAX measures for the report calculations. Monthly and quarterly data remain distinct, and the report identifies the reference period for its latest figures.

## Outside the scope

- Forecasting inflation, employment, dwelling prices or interest rates.
- Establishing that movements in one indicator caused movements in another.
- Estimating the cost of living for a particular household.
- Calculating CPI category contributions to overall inflation. The category comparison uses annual inflation rates, not contribution weights.
- Measuring individual take-home pay or housing affordability.
- Replacing the original ABS and RBA publications.

These distinctions are important when interpreting the visuals. WPI measures changes in the price of labour, not every worker's pay outcome. Mean dwelling price is not a median price or an affordability measure. CPI is an average measure and may not match an individual household's spending pattern.

## Deliverables

- An interactive Power BI report with four overview pages and a CPI drillthrough page.
- An editable PBIP project and a PBIX export.
- The source workbooks used by the model.
- A README introducing the project and report.
- Data and methodology notes describing preparation, calculations and limitations.

## What I wanted to practise

The project gave me a chance to work through the full reporting process: preparing several official datasets, checking their structure and date coverage, modelling them together, writing DAX measures and designing pages that let a reader explore the results.

The finished report is a descriptive snapshot. New source releases need to be added and checked before the report reflects later periods.
