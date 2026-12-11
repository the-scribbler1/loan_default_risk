USE loan_default;

/* Query 1: overall picture */
SELECT COUNT(*) AS applicants,
       SUM(is_default) AS defaults,
       ROUND(AVG(is_default) * 100, 1) AS default_rate_pct
FROM credit_applications;

/* Query 2: which loan purposes default most? */
SELECT purpose,
       COUNT(*) AS applicants,
       ROUND(AVG(is_default) * 100, 1) AS default_rate_pct,
       ROUND(AVG(credit_amount), 0) AS avg_loan_amount
FROM credit_applications
GROUP BY purpose
ORDER BY default_rate_pct DESC;

/* Query 3: default rate by checking account status */
SELECT checking_status,
       COUNT(*) AS applicants,
       ROUND(AVG(is_default) * 100, 1) AS default_rate_pct
FROM credit_applications
GROUP BY checking_status
ORDER BY default_rate_pct DESC;

/* Query 4: default rate by age group, linking back to the fairness check */
SELECT CASE WHEN age < 25 THEN 'Under 25' ELSE '25 and over' END AS age_group,
       COUNT(*) AS applicants,
       ROUND(AVG(is_default) * 100, 1) AS default_rate_pct
FROM credit_applications
GROUP BY age_group;

/* Query 5: default rate by savings status */
SELECT savings_status,
       COUNT(*) AS applicants,
       ROUND(AVG(is_default) * 100, 1) AS default_rate_pct
FROM credit_applications
GROUP BY savings_status
ORDER BY default_rate_pct DESC;

/* Query 6: default rate by loan length */
SELECT CASE
           WHEN duration <= 12 THEN '12 months or less'
           WHEN duration <= 24 THEN '13 to 24 months'
           WHEN duration <= 36 THEN '25 to 36 months'
           ELSE 'Over 36 months'
       END AS loan_length,
       COUNT(*) AS applicants,
       ROUND(AVG(is_default) * 100, 1) AS default_rate_pct
FROM credit_applications
GROUP BY loan_length
ORDER BY MIN(duration);

/* Query 7: riskiest combinations of purpose and checking status,
   ignoring groups with fewer than 20 applicants so tiny samples do not mislead */
SELECT purpose,
       checking_status,
       COUNT(*) AS applicants,
       ROUND(AVG(is_default) * 100, 1) AS default_rate_pct
FROM credit_applications
GROUP BY purpose, checking_status
HAVING COUNT(*) >= 20
ORDER BY default_rate_pct DESC
LIMIT 10;

/* The view: one tidy row per applicant with age, amount and length groups added.
   Power BI will connect to this on Day 7. */
CREATE OR REPLACE VIEW v_applicant_risk_profile AS
SELECT applicant_id,
       purpose,
       checking_status,
       savings_status,
       credit_amount,
       duration,
       age,
       CASE WHEN age < 25 THEN 'Under 25' ELSE '25 and over' END AS age_group,
       CASE
           WHEN credit_amount < 2000 THEN 'Under 2000'
           WHEN credit_amount < 5000 THEN '2000 to 4999'
           ELSE '5000 and over'
       END AS amount_band,
       is_default
FROM credit_applications;

/* Query 8: using the view, default rate by age group and loan amount */
SELECT age_group,
       amount_band,
       COUNT(*) AS applicants,
       ROUND(AVG(is_default) * 100, 1) AS default_rate_pct
FROM v_applicant_risk_profile
GROUP BY age_group, amount_band
ORDER BY age_group, MIN(credit_amount);