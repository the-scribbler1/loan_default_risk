CREATE DATABASE IF NOT EXISTS loan_default;
USE loan_default;

CREATE TABLE credit_applications (
    applicant_id INT AUTO_INCREMENT PRIMARY KEY,
    checking_status VARCHAR(20),
    duration INT,
    credit_history VARCHAR(40),
    purpose VARCHAR(30),
    credit_amount INT,
    savings_status VARCHAR(30),
    employment VARCHAR(20),
    installment_commitment TINYINT,
    other_parties VARCHAR(20),
    residence_since TINYINT,
    property_magnitude VARCHAR(30),
    age TINYINT,
    other_payment_plans VARCHAR(20),
    housing VARCHAR(20),
    existing_credits TINYINT,
    job VARCHAR(40),
    num_dependents TINYINT,
    own_telephone VARCHAR(10),
    foreign_worker VARCHAR(5),
    is_default TINYINT
);