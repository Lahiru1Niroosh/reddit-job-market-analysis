import pandas as pd

# Load data
df = pd.read_csv("data/skill_trends.csv")

# Let's look at Python specifically
python_mentions = df[df['Skill'] == 'Python']['Mentions'].values[0]

# Simple Growth Formula: Future_Value = Present_Value * (1 + growth_rate)^time
growth_rate = 0.10 # 10%
months = 12

future_python = python_mentions * (1 + growth_rate)**months

print(f"Current Python Mentions: {python_mentions}")
print(f"Predicted Mentions in 1 year (at 10% monthly growth): {round(future_python, 2)}")