USE loan_default;

# Query 1: overall default rate
SELECT COUNT(*) AS applicants,
       SUM(is_default) AS defaults,
       ROUND(100 * AVG(is_default), 1) AS default_rate_pct
FROM credit_applications;

# Query 2: default rate by loan purpose
SELECT purpose,
       COUNT(*) AS applicants,
       ROUND(100 * AVG(is_default), 1) AS default_rate_pct
FROM credit_applications
GROUP BY purpose
ORDER BY default_rate_pct DESC;

# Query 3: default rate by age group
SELECT CASE
         WHEN age < 25 THEN 'Under 25'
         WHEN age < 35 THEN '25 to 34'
         WHEN age < 50 THEN '35 to 49'
         ELSE '50 and over'
       END AS age_group,
       COUNT(*) AS applicants,
       ROUND(100 * AVG(is_default), 1) AS default_rate_pct
FROM credit_applications
GROUP BY age_group
ORDER BY MIN(age);

# Query 4: default rate by checking account status
SELECT checking_status,
       COUNT(*) AS applicants,
       ROUND(100 * AVG(is_default), 1) AS default_rate_pct
FROM credit_applications
GROUP BY checking_status
ORDER BY default_rate_pct DESC;

# Query 5: default rate by savings status
SELECT savings_status,
       COUNT(*) AS applicants,
       ROUND(100 * AVG(is_default), 1) AS default_rate_pct
FROM credit_applications
GROUP BY savings_status
ORDER BY default_rate_pct DESC;

# Query 6: average loan size and length for defaulters versus non defaulters
SELECT is_default,
       COUNT(*) AS applicants,
       ROUND(AVG(credit_amount), 0) AS avg_credit_amount,
       ROUND(AVG(duration), 1) AS avg_duration_months
FROM credit_applications
GROUP BY is_default;

# The view: default rate by age group, ready for Power BI later
CREATE OR REPLACE VIEW v_default_by_age_group AS
SELECT CASE
         WHEN age < 25 THEN 'Under 25'
         WHEN age < 35 THEN '25 to 34'
         WHEN age < 50 THEN '35 to 49'
         ELSE '50 and over'
       END AS age_group,
       COUNT(*) AS applicants,
       SUM(is_default) AS defaults,
       ROUND(100 * AVG(is_default), 1) AS default_rate_pct
FROM credit_applications
GROUP BY age_group;

SELECT * FROM v_default_by_age_group;

SHOW FULL TABLES IN loan_default WHERE Table_type = 'VIEW';