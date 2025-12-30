import os
import pymongo
import datetime
import random

# 1. Connect to MongoDB
# We get the secret URL from the environment (GitHub Secrets)
MONGO_URI = os.getenv("MONGODB_URI")

if not MONGO_URI:
    print("❌ Error: MONGODB_URI is missing")
    exit(1)

client = pymongo.MongoClient(MONGO_URI)
db = client.gov_prep  # Must match the DB name in .env.local
collection = db.papers

# 2. Generate 'Mock' Data (Simulating a newly released exam)
# In real life, you would use requests.get() to download a PDF here.
today = datetime.date.today().strftime("%Y-%m-%d")
exam_title = f"SSC CGL Daily Practice - {today}"

new_exam = {
    "title": exam_title,
    "exam_date": today,
    "shift": "Morning Shift (Auto-Uploaded)",
    "duration_mins": 15,
    "questions": [
        {
            "text": "Who is the current Prime Minister of India?",
            "options": [{"id": "A", "text": "Narendra Modi"}, {"id": "B", "text": "Rahul Gandhi"}, {"id": "C", "text": "Amit Shah"}, {"id": "D", "text": "Manmohan Singh"}],
            "correctOptionId": "A",
            "solution": "Narendra Modi is the PM."
        },
        {
            "text": f"What is the result of {random.randint(10,99)} + {random.randint(10,99)}?",
            "options": [{"id": "A", "text": "100"}, {"id": "B", "text": "200"}, {"id": "C", "text": "Calculated value"}, {"id": "D", "text": "None"}],
            "correctOptionId": "C",
            "solution": "Basic Addition."
        }
    ]
}

# 3. Upload to Database
# Check if it already exists to prevent duplicates
if collection.find_one({"title": exam_title}):
    print(f"⚠️ Exam '{exam_title}' already exists.")
else:
    collection.insert_one(new_exam)
    print(f"✅ Successfully uploaded: {exam_title}")