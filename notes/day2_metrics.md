# Day 2: What My Models Are Telling Me

## How well the models rank risk (ROC AUC)
Logistic regression scored 0.809 and random forest scored 0.805. A score of 0.5 would mean the model is guessing, and 1.0 would be perfect, so both models are doing a solid job of telling apart people who repay from people who default. The gap between them is so small that I treat them as tied on this measure. The real differences show up in precision and recall.

## When the model says "default," how often is it right? (Precision)
Logistic regression: 55%. Random forest: 61%.
For every 100 applicants random forest flags as risky, about 61 actually defaulted and 39 would have paid back. Logistic regression flags more people who would have been fine. In real life, those are customers a bank turns away for no good reason.

## How many actual defaulters does the model catch? (Recall)
Logistic regression: 77%. Random forest: 65%.
Out of every 100 people who really defaulted, logistic regression catches 77 and random forest catches 65. For a bank, a missed default usually costs more than a rejected application, so I lean toward logistic regression here. It is also easier to explain to a regulator or a customer.

## What pushes predicted risk up? (Top risk factors)
1. Loan purpose is education (coefficient 1.077)
2. Checking account balance below zero (0.612)
3. Savings below 100 (0.604)

These come from the logistic regression model. Each one is compared against a baseline category, not against every other option, and the numbers show direction and relative strength rather than a percentage increase. They show patterns linked to higher risk, not proof that these things cause default.

## Does the model treat age groups differently? (Fairness check)
Applicants 25 and over: 202 people in the test set. The model would reject 39.6% of them, and 27.0% of the good borrowers in this group were wrongly turned down.

Applicants under 25: 48 people in the test set. The model would reject 54.2% of them, and 30.4% of the good borrowers in this group were wrongly turned down.

Younger applicants get rejected about 15 percentage points more often, and good borrowers under 25 are wrongly turned down slightly more often too. That gap is worth flagging. However, the under 25 group has only 48 people, so a handful of applicants could move these numbers a lot. I would want more data before calling it unfair, but it is exactly the kind of result a lender should investigate.
