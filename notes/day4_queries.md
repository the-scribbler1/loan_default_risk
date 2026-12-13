# Day 4 notes: SQL analysis queries (December 2026)

Queries are in sql/02_analysis.sql. View created: v_default_by_age_group.

## Results

Query 1, overall default rate: 1000 applicants, 300 defaults, 30.0 percent.

Query 2, default rate by loan purpose (highest to lowest):
* education 44.0 percent (50 applicants)
* other 41.7 percent (12)
* new car 38.0 percent (234)
* repairs 36.4 percent (22)
* business 35.1 percent (97)
* domestic appliance 33.3 percent (12)
* furniture/equipment 32.0 percent (181)
* radio/tv 22.1 percent (280)
* used car 16.5 percent (103)
* retraining 11.1 percent (9)

Query 3, default rate by age group:
* Under 25: 40.9 percent (149 applicants)
* 25 to 34: 32.8 percent (399)
* 50 and over: 27.2 percent (125)
* 35 to 49: 22.6 percent (327)

Query 4, default rate by checking account status:
* `<0`: 49.3 percent (274 applicants)
* `0<=X<200`: 39.0 percent (269)
* `>=200`: 22.2 percent (63)
* no checking: 11.7 percent (394)

Query 5, default rate by savings status:
* `<100`: 36.0 percent (603 applicants)
* `100<=X<500`: 33.0 percent (103)
* no known savings: 17.5 percent (183)
* `500<=X<1000`: 17.5 percent (63)
* `>=1000`: 12.5 percent (48)

Query 6, loan size and length:
* non defaulters (is_default = 0): 700 applicants, average amount 2985, average 19.2 months
* defaulters (is_default = 1): 300 applicants, average amount 3938, average 24.9 months

## Does the SQL agree with the model?

Yes. The model's top risk factors match the data. Education loans have the highest purpose default rate (44.0 percent), a negative checking balance has the highest checking rate (49.3 percent), and savings below 100 has the highest savings rate (36.0 percent). Defaulters also borrowed more (3938 versus 2985) over a longer term (24.9 versus 19.2 months).

Caution: several groups are very small (retraining 9, other 12, domestic appliance 12, education 50), so their rates are not stable.

## Age and fairness, for Day 5

Under 25 applicants default at 40.9 percent. Applicants 25 and over default at about 28.1 percent (calculated from the age groups above: 239 defaults out of 851). The model rejected under 25 applicants at 54.2 percent versus 39.6 percent for 25 and over. Day 5 will check whether the model's gap is explained by this real difference in default rates or goes beyond it.
