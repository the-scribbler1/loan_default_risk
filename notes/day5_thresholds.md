# Day 5 notes: decision thresholds, recall, and fairness (December 2026)

Script: src/threshold_analysis.py. Test set of 200 applicants, 39 under 25 and 161 aged 25 and over. Positive class (1) means default. ROC AUC on this split: logistic regression 0.802, random forest 0.795 (Day 2 reported 0.809 and 0.805 on a different split).

## Logistic regression by cutoff

* Cutoff 0.3: precision 0.55, recall 0.80, rejected 53.8 percent under 25 and 41.6 percent 25 and over, good applicants wrongly rejected 30.0 and 28.3 percent
* Cutoff 0.4: precision 0.61, recall 0.75, rejected 41.0 percent under 25 and 36.0 percent 25 and over, good applicants wrongly rejected 20.0 and 20.8 percent
* Cutoff 0.5: precision 0.67, recall 0.57, rejected 38.5 percent under 25 and 22.4 percent 25 and over, good applicants wrongly rejected 20.0 and 10.8 percent
* Cutoff 0.6: precision 0.68, recall 0.38, rejected 28.2 percent under 25 and 14.3 percent 25 and over, good applicants wrongly rejected 15.0 and 6.7 percent

## Random forest by cutoff

* Cutoff 0.3: precision 0.51, recall 0.82, rejected 64.1 percent under 25 and 44.7 percent 25 and over, good applicants wrongly rejected 50.0 and 31.7 percent
* Cutoff 0.4: precision 0.62, recall 0.58, rejected 38.5 percent under 25 and 25.5 percent 25 and over, good applicants wrongly rejected 25.0 and 13.3 percent
* Cutoff 0.5: precision 0.76, recall 0.43, rejected 25.6 percent under 25 and 14.9 percent 25 and over, good applicants wrongly rejected 10.0 and 5.0 percent
* Cutoff 0.6: precision 0.79, recall 0.18, rejected 12.8 percent under 25 and 5.6 percent 25 and over, good applicants wrongly rejected 0.0 and 2.5 percent

## What this shows

* Lowering the cutoff catches more defaulters (recall rises) but rejects more good applicants (precision falls). A lender has to choose where to sit on that tradeoff.
* Logistic regression at cutoff 0.4 is the most balanced option: recall 0.75, precision 0.61, and nearly equal rates of wrongly rejected good applicants (20.0 versus 20.8 percent). The rejection gap between age groups is also smallest there (41.0 versus 36.0 percent).
* At the default cutoff of 0.5, logistic regression wrongly rejects good under 25 applicants at about twice the rate of older applicants (20.0 versus 10.8 percent), so the default cutoff is the less fair choice.
* Random forest wrongly rejects good under 25 applicants more often than older ones at cutoffs 0.3 to 0.5, for example 25.0 versus 13.3 percent at 0.4.
* Real default rates in the data are 40.9 percent for under 25 and about 28.1 percent for 25 and over, so some gap in rejection rates is expected. The fairness question is whether good applicants are treated equally, which is what the wrongly rejected columns measure.

## Limits

* Only about 20 under 25 applicants in the test set did not default, so each person moves a rate by about 5 points. These results are indicative, not conclusive.
* Age was used as a model feature. A stricter fairness approach would test the model without age.
