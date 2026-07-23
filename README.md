# Housing affordability for young Canadians

This project is a small portfolio-style data analysis project that explores whether housing costs have become more burdensome over time in Canada using a simplified affordability metric.

## Project question
How have rent-related costs and wages changed over time, and what does that suggest about housing affordability?

## What this project does
This workflow takes public data, cleans it, builds a repeatable processing pipeline, summarizes yearly trends, and generates simple charts for presentation.

### Included steps
- source public housing-related data
- clean and prepare the data for analysis
- summarize yearly patterns in rent-related values
- combine rent data with wage data to calculate a simple rent-to-wage ratio
- generate charts for portfolio use

## What is included
- a Python-based data pipeline
- a real-data workflow using a public Statistics Canada dataset
- analysis helpers for summarizing yearly trends
- affordability analysis using a simple rent-to-wage metric
- tests that verify the core logic
- a notebook for portfolio presentation

## How to run
1. Create and activate a virtual environment.
2. Install the dependencies from requirements.txt.
3. Run the pipeline:
   ```bash
   ./.venv/bin/python scripts/run_pipeline.py
   ```
4. Run the tests:
   ```bash
   ./.venv/bin/python -m pytest -q
   ```

## Practical workflow
This project is designed to be reused with new data. A practical workflow looks like this:
1. Place a new source file in the raw data folder.
2. Check that the file has the columns needed for the analysis, such as year and a rent-related measure.
3. Run the pipeline to clean and process the data.
4. Review the processed output in the processed data folder.
5. Generate or update the charts in the figures folder.
6. Interpret the results carefully, keeping the limitations in mind.

This structure makes it easier to test ideas, compare new datasets, and explain the analysis clearly in a portfolio setting.

## Project structure
- data/raw: source data files
- data/processed: cleaned output files and generated analysis tables
- docs: methodology and project notes
- src/housing_affordability: reusable Python modules for loading, cleaning, analyzing, and reporting
- tests: validation for the analysis logic
- notebooks: exploratory and portfolio-ready notebooks
- reports/figures: generated charts

## Interpretation
The analysis is intentionally simple and should be treated as a first-pass affordability study rather than a full economic model. The main idea is to show how housing-related data and wage data can be combined into a basic affordability metric for storytelling and portfolio presentation.

## Disclosure
This project was built with the assistance of AI tools to help with code structure, analysis logic, and documentation. The project remains the author's work, but AI was used as a support tool during development.

## Why this analysis is not fully accurate
This project is best understood as a learning and portfolio example rather than a rigorous economic study. The analysis is limited because:
- the rent data is a simplified public-series proxy and does not capture the full range of Canadian rental markets,
- the wage input is a simplified comparison series rather than a complete measure of income for young Canadians,
- the metric does not account for inflation, household size, taxes, utilities, debt, or regional differences,
- and the comparison is meant to illustrate a workflow, not to provide a definitive conclusion about housing affordability.

These limitations are important because they prevent the results from being treated as official or fully representative evidence. The value of the project lies in the data pipeline, analysis structure, and communication skills it demonstrates.

## Why this is useful for a portfolio
This project demonstrates practical data workflow skills that are relevant for internships and entry-level analytics roles: sourcing data, cleaning it, building a repeatable pipeline, creating simple analyses, and communicating the results clearly.

