import requests
import time
import json
import os
from datetime import datetime

def fetch_json(url):
    try:
        headers={
            "User-Agent" :"Mozilla/5.0"
        }
        response = requests.get(url, headers=headers, timeout=10)
        print("Status:", response.status_code)
        if response.status_code == 200:
            return response.json()
        else:
            return None
    except Exception as e:
        print("Request failed:", e)
        return None

#API URLs
TOP_STORIES_URL = "https://hacker-news.firebaseio.com/v0/topstories.json"
ITEM_URL = "https://hacker-news.firebaseio.com/v0/item/{}.json"


headers = {"User-Agent":"TrendPulse/1.0"}

#Categories and keywords
categories={
    "technology":['AI','software','tech','code','computer','data','cloud','API','GPU','LLM'],
    "worldnews":['war','government','country','president','election','climate','attack','global'],
    "sports":['NFL','NBA','FIFA','sport','game','team','player','league','championship'],
    "science":['research','study','space','physics','biology','discovery','NASA','genome'],
    "entertainment":['movie','film','music','Netflix','game','book','show','award','streaming']
}

#Function to assign category
def assign_category(title):
    title=title.lower()
    for category, keywords in categories.items():
        for keyword in keywords:
            if keyword.lower() in title:
                return category
    return "other"

#Step 1:Fetch top story IDs
try:
    story_ids = fetch_json(TOP_STORIES_URL)
    print("Story IDs:", story_ids)
    if story_ids:
        story_ids = story_ids[:100]
    else:
        story_ids = []
except:
    print("Failed to fetch the story IDs")
    story_ids=[] 

stories=[]

#Step 2:Fetch each story details
for sid in story_ids:
    try:
        url=ITEM_URL.format(sid)
        data = fetch_json(url)
        
        if data is None:
            continue

        title=data.get("title", "")
        story={
            "post_id":data.get("id"),
            "title":title,
            "category":assign_category(title),
            "score": data.get("score",0),
            "num_comments":data.get("descendants",0),
            "author":data.get("by", "")
        }
        stories.append(story)
    
    except:
        print(f"Failed for ID {sid}")
        continue

#Step 3:Save JSON
if not os.path.exists("data"):
    os.makedirs("data")

filename=f"data/trends_{datetime.now().strftime('%Y%m%d')}.json"
with open(filename, "w") as f:
    json.dump(stories, f, indent=4)

print(f"collected {len(stories)} stories. Saved to {filename}")
