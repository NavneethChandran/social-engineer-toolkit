import pandas as pd

# 1. THE DATASET (Simulated Government Record)
# Notice the anomalies:
# - Applicant 103 has an income of 50 Lakhs but applied for a "Low Income" scholarship.
# - Applicant 105 has a score of 35% but status is 'Approved'.
data = {
    'Applicant_ID': [101, 102, 103, 104, 105],
    'Name': ['Raju', 'Sita', 'Vikram', 'Meena', 'Rahul'],
    'Family_Income': [50000, 45000, 5000000, 30000, 1500000],
    'Exam_Score': [85, 92, 70, 88, 35],
    'Scholarship_Status': ['Approved', 'Approved', 'Approved', 'Approved', 'Approved']
}

df = pd.read_csv(data) if isinstance(data, str) else pd.DataFrame(data)

print("--- INITIAL GOVT RECORD (ALL APPROVED) ---")
print(df[['Applicant_ID', 'Family_Income', 'Exam_Score', 'Scholarship_Status']])

# 2. THE ALGORITHM (The "Social Engineer" Logic)
# Rule 1: Income Fraud -> Income > 2 Lakhs
# Rule 2: Merit Fraud -> Score < 40%

print("\n--- AUDIT RUNNING... DETECTING FRAUD ---")

# We create a 'Flagged' list based on logic
fraud_income = df[df['Family_Income'] > 200000]
fraud_merit = df[df['Exam_Score'] < 40]

# 3. THE REPORT
print(f"Income Fraud Detected: {len(fraud_income)} cases")
print(fraud_income[['Applicant_ID', 'Name', 'Family_Income']])

print(f"\nMerit Fraud Detected: {len(fraud_merit)} cases")
print(fraud_merit[['Applicant_ID', 'Name', 'Exam_Score']])

print("\nSYSTEM STATUS: ANOMALIES CAUGHT.")