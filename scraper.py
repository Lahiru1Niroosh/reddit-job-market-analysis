import requests
import pandas as pd
import os

def fetch_reddit_data(subreddit):
    print(f"--- Starting Extraction for r/{subreddit} ---")
    
    url = f"https://www.reddit.com/r/{subreddit}/hot.json?limit=100"
    # Professional scripts always use a User-Agent to avoid being blocked
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
    
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status() # This checks if the website is "healthy" (200 OK)
        
        data = response.json()
        posts = data['data']['children']
        
        list_of_posts = []
        for post in posts:
            item = {
                'title': post['data']['title'],
                'text': post['data']['selftext'],
                'ups': post['data']['ups'],
                'created': post['data']['created_utc']
            }
            list_of_posts.append(item)
            
        return pd.DataFrame(list_of_posts)
    
    except Exception as e:
        print(f"Error occurred: {e}")
        return None

if __name__ == "__main__":
    # Create the data folder if it doesn't exist
    if not os.path.exists('data'):
        os.makedirs('data')
        
    # Run the function
    df = fetch_reddit_data("datascience")
    
    if df is not None:
        # Save to our data folder
        file_path = "data/raw_reddit_data.csv"
        df.to_csv(file_path, index=False)
        print(f"--- Success! Data saved to {file_path} ---")
        print(df.head(3)) # Show the first 3 rows in the terminal