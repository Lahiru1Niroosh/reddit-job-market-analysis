import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load the "Silver" data we created in the last step
df = pd.read_csv("data/skill_trends.csv")

# 2. Set the visual style
sns.set_theme(style="whitegrid")
plt.figure(figsize=(10, 6))

# 3. Create the bar chart
# We sort the values so the highest bar is on the left
df = df.sort_values(by="Mentions", ascending=False)
plot = sns.barplot(x="Skill", y="Mentions", data=df, palette="viridis")

# 4. Add titles and labels (Crucial for professionalism!)
plt.title("Most In-Demand Skills on r/datascience", fontsize=16)
plt.xlabel("Technical Skill", fontsize=12)
plt.ylabel("Number of Mentions", fontsize=12)

# 5. Save the chart as an image for your portfolio
plt.savefig("data/skill_demand_chart.png")

print("--- Success! Chart saved to data/skill_demand_chart.png ---")
plt.show() # This will open a window showing your chart