# loan_default_risk
Loan default prediction with explainable risk factors and a fairness audit for better results in finance sectors. Built with Python, MySQL, Power BI, and Git.

## Why I built this

People close to me have struggled to understand how loan decisions are made, and some had trouble getting approved at all. I wanted to see how a lender's model actually reaches its decisions, and whether it treats every group of applicants fairly. This project is my way of learning how that works from the inside, and of showing what a clear and honest analysis of lending risk looks like.

## Dashboard

![Loan default dashboard](images/dashboard.png)

## Data

* German Credit dataset: 1,000 loan applications, 20 columns
* 300 applicants defaulted, an overall default rate of 30.0 percent
* Cleaned file: data/german_credit_clean.csv

## What I built

1. Python models: logistic regression and random forest (src/loan_default_project.py)
2. MySQL database loan_default with a schema, a Python loader, six analysis queries, and one view (sql/01_schema.sql, sql/02_analysis.sql, src/load_to_mysql.py)
3. Decision threshold and fairness analysis (src/threshold_analysis.py)
4. CSV exports and a one page Power BI dashboard (src/export_for_powerbi.py, src/export_mysql_tables.py, dashboard/loan_default_dashboard.pbix)

## Key results

Model quality (first run, notes/day2_metrics.md):
* ROC AUC: logistic regression 0.809, random forest 0.805
* Precision: logistic regression 55 percent, random forest 61 percent
* Recall: logistic regression 77 percent, random forest 65 percent
* Strongest risk factors: education loans, a checking balance below zero, and savings below 100

What the SQL queries show (notes/day4_queries.md):
* Default rate by purpose is highest for education loans at 44.0 percent and lowest for retraining at 11.1 percent (only 9 applicants)
* Default rate by checking account: 49.3 percent for balances below zero, 11.7 percent for no checking account
* Default rate by age: 40.9 percent for under 25 and about 28.1 percent for 25 and over
* Defaulters borrowed more (average 3,938 versus 2,985) over longer terms (24.9 versus 19.2 months)

## Fairness check

The first model rejected 54.2 percent of applicants under 25 and 39.6 percent of those 25 and over. I then tested different decision cutoffs (notes/day5_thresholds.md). On a fresh train and test split (ROC AUC 0.802 for logistic regression, 0.795 for random forest), logistic regression at a cutoff of 0.4 gave the best balance:
* Recall 0.75 and precision 0.61
* Rejection rates of 41.0 percent for under 25 and 36.0 percent for 25 and over
* Good applicants wrongly rejected at 20.0 percent for under 25 and 20.8 percent for 25 and over

The default 0.5 cutoff was less fair: good applicants under 25 were wrongly rejected at 20.0 percent, compared with 10.8 percent for older applicants. The random forest also wrongly rejected more good applicants under 25 at cutoffs of 0.3 to 0.5.

## Limits

* The test set has only 200 applicants and about 39 under 25, so a few people can move the numbers a lot
* Age was used as a model feature, and a stricter test would remove it
* Results come from one dataset and are for learning, not for real lending decisions

## Repository layout

* data: the cleaned dataset
* sql: MySQL schema and analysis queries
* src: Python scripts
* notes: written results for each day
* exports: CSV files used by Power BI
* dashboard: the Power BI file
* images: dashboard screenshot

## How to run

1. Create and activate a virtual environment, then run: pip install -r requirements.txt
2. Run the models: python src/loan_default_project.py
3. Run the threshold analysis: python src/threshold_analysis.py
4. Create the MySQL database with sql/01_schema.sql, then load it with python src/load_to_mysql.py
5. Run the queries in sql/02_analysis.sql in MySQL Workbench
6. Open dashboard/loan_default_dashboard.pbix in Power BI Desktop
