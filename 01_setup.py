import pandas as pd

# 1. Define the Data: The two paths you faced
data = {
    'Path': ['UPSC Aspirant', 'Policy Data Scientist', 'Generic Manager'],
    'Probability_Success': [0.01, 0.85, 0.40],
    'Impact_Scale': ['Low (File Pushing)', 'High (System Design)', 'Medium (Ops)'],
    'Years_to_Master': [3, 2, 5]
}

# 2. Create the DataFrame (The "Social Matrix")
df = pd.read_csv(data) if isinstance(data, str) else pd.DataFrame(data)

# 3. The Analysis: Filter for High Probability AND High Impact
print("\n--- CURRENT PATH ANALYSIS ---")
print(df)

print("\n--- THE OPTIMAL STRATEGY ---")
# Logic: Show me paths where Success > 50%
optimal_path = df[df['Probability_Success'] > 0.5]
print(optimal_path)

print("\nSYSTEM STATUS: SOCIAL ENGINEER ONLINE.")