import duckdb
import pandas as pd

# 1. Load the data we just scraped
df = pd.read_csv("data/raw_reddit_data.csv")

print("--- Starting SQL Analysis ---")

# 2. Use SQL to 'Search' for keywords in the text
# We use 'ILIKE' so it finds 'python', 'Python', and 'PYTHON' (Case-Insensitive)
query = """
SELECT 
    COUNT(CASE WHEN text ILIKE '%Python%' OR title ILIKE '%Python%' THEN 1 END) as Python,
    COUNT(CASE WHEN text ILIKE '%SQL%' OR title ILIKE '%SQL%' THEN 1 END) as SQL,
    COUNT(CASE WHEN text ILIKE '%AWS%' OR title ILIKE '%AWS%' THEN 1 END) as AWS,
    COUNT(CASE WHEN text ILIKE '%Spark%' OR title ILIKE '%Spark%' THEN 1 END) as Spark,
    COUNT(CASE WHEN text ILIKE '%Tableau%' OR title ILIKE '%Tableau%' THEN 1 END) as Tableau,
    COUNT(CASE WHEN text ILIKE '%Excel%' OR title ILIKE '%Excel%' THEN 1 END) as Excel
FROM df
"""

# 3. Run the query and get a new table
skill_counts = duckdb.query(query).df()

# 4. Transpose the data (flip it) so it's easier to read
skill_counts = skill_counts.T.reset_index()
skill_counts.columns = ['Skill', 'Mentions']

# 5. Save the 'Clean' data
skill_counts.to_csv("data/skill_trends.csv", index=False)

print("--- Success! Skill counts saved to data/skill_trends.csv ---")
print(skill_counts)