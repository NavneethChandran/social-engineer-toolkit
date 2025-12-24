import pandas as pd

# 1. LOAD THE "DIRTY" DATA
data = {
    'Applicant_ID': [101, 102, 103, 104, 105],
    'Name': ['Raju', 'Sita', 'Vikram', 'Meena', 'Rahul'],
    'Family_Income': [50000, 45000, 5000000, 30000, 1500000],
    'Exam_Score': [85, 92, 70, 88, 35],
    'Original_Status': ['Approved', 'Approved', 'Approved', 'Approved', 'Approved']
}
df = pd.read_csv(data) if isinstance(data, str) else pd.DataFrame(data)

# 2. DEFINE THE POLICY (The Function)
def enforce_policy(row):
    # If Income > 2L OR Score < 40 -> REJECT
    if row['Family_Income'] > 200000:
        return 'REJECTED (Income Fraud)'
    elif row['Exam_Score'] < 40:
        return 'REJECTED (Merit Failure)'
    else:
        return 'APPROVED'

# 3. APPLY THE POLICY (The Cleaning)
print("--- APPLYING ALGORITHMIC GOVERNANCE ---")
# This runs the function on every single row instantly
df['Final_Status'] = df.apply(enforce_policy, axis=1)

# 4. EXPORT THE EVIDENCE (The "File")
# We remove the fraudsters from the final list
clean_list = df[df['Final_Status'] == 'APPROVED']
fraud_list = df[df['Final_Status'] != 'APPROVED']

print("\n--- FRAUD LIST (TO BE BLOCKED) ---")
print(fraud_list[['Name', 'Final_Status']])

# Save the reports to your computer (Real Files!)
clean_list.to_csv('final_scholarship_list.csv', index=False)
fraud_list.to_csv('blocked_applicants.csv', index=False)

print("\nSYSTEM STATUS: FILES GENERATED. JUSTICE SERVED.")