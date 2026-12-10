
# Day 2: Model Performance and Fairness Metrics

## 1. ROC AUC
- Logistic Regression: 0.809 (80.9%)
- Random Forest: 0.805 (80.5%)
- Interpretation: Logistic Regression performs slightly better at distinguishing between applicants who repay and those who default.

## 2. Precision
- Logistic Regression: 0.55 (55%) for defaulted applicants.
- Random Forest: 0.61 (61%) for defaulted applicants.
- Interpretation: When predicting default, Random Forest is more precise. A higher precision means fewer applicants who would repay are incorrectly flagged as defaulters.

## 3. Recall
- Logistic Regression: 0.77 (77%) for defaulted applicants.
- Random Forest: 0.65 (65%) for defaulted applicants.
- Interpretation: Logistic Regression identifies a larger proportion of actual defaulters. It catches 77% compared with Random Forest's 65%.

## 4. Top Three Risk Factors
1. Purpose: Education (coefficient: 1.077)
2. Checking status: Less than zero (coefficient: 0.612)
3. Savings status: Less than 100 (coefficient: 0.604)

These are the three strongest positive coefficients in the supplied Logistic Regression results. They indicate associations with higher predicted default risk, not proof of causation.

## 5. Age Group Fairness Analysis
- Group 1 (25 and over): 202 applicants; rejection rate 39.6%; wrongly rejected good applicants 27.0%.
- Group 2 (Under 25): 48 applicants; rejection rate 54.2%; wrongly rejected good applicants 30.4%.
- Performance Gap: Under-25 applicants have a 14.6 percentage-point higher rejection rate and a 3.4 percentage-point higher wrongful rejection rate.
- Interpretation: The model rejects a larger proportion of younger applicants. This difference deserves further investigation to determine whether the model treats age groups fairly.
