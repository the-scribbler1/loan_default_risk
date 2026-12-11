# Day 4: What the SQL Queries Show

## Overall picture (Query 1)
Out of 1000 applicants, 300 defaulted, a default rate of 30.0%. This is the baseline every other number gets compared against.

## Loan purpose (Query 2)
Education loans have the highest default rate at 44.0% (50 applicants), followed by new car loans at 38.0% (234 applicants) and business loans at 35.1% (97 applicants). The lowest rates are used cars at 16.5% (103 applicants) and radio or TV at 22.1% (280 applicants). A few purposes, such as other, domestic appliance and retraining, have 12 or fewer applicants, so their rates are too shaky to lean on. It is reassuring that education also showed up as the top risk factor in my logistic regression, so the model and the raw data agree.

## Checking account status (Query 3)
Applicants with a balance below zero default 49.3% of the time, compared with only 11.7% for applicants with no checking account, so the first group is about four times riskier. Default rates fall steadily as checking balances improve: 39.0% for balances from 0 to 200 and 22.2% for balances of 200 or more. It surprised me that having no checking account at all is the safest group in this dataset.

## Age groups (Query 4)
Applicants under 25 default 40.9% of the time (149 applicants), while applicants 25 and over default 28.1% of the time (851 applicants).
What this means for the model's age gap: younger applicants really do default more often in this data, so the model rejecting more of them has a real basis. The gap still deserves scrutiny, though. The model rejected 54.2% of the under 25 group, but only 40.9% of them actually defaulted, so many good young borrowers were turned away.

## Savings status (Query 5)
The riskiest group is savings below 100 at 36.0% (603 applicants), followed closely by savings from 100 to 500 at 33.0%. Default rates drop sharply for higher savings: 17.5% for savings from 500 to 1000 and 12.5% for savings of 1000 or more. Applicants with no known savings sit at 17.5%.

## Loan length (Query 6)
Default risk climbs with every step up in loan length: 21.2% for loans of 12 months or less, 29.7% for 13 to 24 months, 39.9% for 25 to 36 months, and 51.7% for loans over 36 months (87 applicants). Longer loans leave more time for something to go wrong.

## Riskiest combinations (Query 7)
The riskiest group with at least 20 applicants is new car loans paired with a checking balance below zero, at 53.8% (78 applicants). Next come new car loans with a balance from 0 to 200 at 51.7% (60 applicants) and radio or TV loans with a balance below zero at 50.0% (54 applicants). Checking account status shows up in most of the top combinations, which matches how strongly it separated risky from safe applicants in Query 3.

## Age and loan amount together (Query 8)
Applicants under 25 default more often than applicants 25 and over in every loan size group: 39.2% versus 25.7% for loans under 2000, 37.0% versus 24.8% for loans from 2000 to 4999, and 57.1% versus 39.5% for loans of 5000 or more. Bigger loans are riskier for both age groups. The 57.1% figure comes from only 21 applicants, so I treat it as a warning sign rather than a firm number. One more detail stands out: older applicants taking large loans (39.5%) default about as often as young applicants taking small loans (39.2%), so loan size matters about as much as age.