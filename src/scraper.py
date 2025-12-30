import os
from dotenv import load_dotenv
from pymongo import MongoClient

# 1. LOAD ENVIRONMENT VARIABLES
# This looks for your .env.local file to get the MONGODB_URI
load_dotenv('.env.local') 

MONGO_URI = os.getenv("MONGODB_URI")

if not MONGO_URI:
    print("❌ Error: MONGODB_URI not found. Make sure your .env.local file exists and has the connection string.")
    exit()

# 2. THE 10 GS QUESTIONS DATA
trial_questions = [
    {
        "text": "Who was the first Governor-General of independent India?",
        "options": [
            {"id": "A", "text": "C. Rajagopalachari"},
            {"id": "B", "text": "Lord Mountbatten"},
            {"id": "C", "text": "Dr. Rajendra Prasad"},
            {"id": "D", "text": "Jawaharlal Nehru"}
        ],
        "correctOptionId": "B",
        "solution": "Lord Mountbatten was the first Governor-General of independent India. C. Rajagopalachari succeeded him as the first and last Indian Governor-General."
    },
    {
        "text": "Which gas is known as 'Laughing Gas'?",
        "options": [
            {"id": "A", "text": "Nitrous Oxide"},
            {"id": "B", "text": "Carbon Dioxide"},
            {"id": "C", "text": "Sulfur Dioxide"},
            {"id": "D", "text": "Hydrogen Peroxide"}
        ],
        "correctOptionId": "A",
        "solution": "Nitrous Oxide (N2O) is commonly known as Laughing Gas due to its euphoric effects."
    },
    {
        "text": "The 'Kalinga War' was fought in which year?",
        "options": [
            {"id": "A", "text": "261 BC"},
            {"id": "B", "text": "263 BC"},
            {"id": "C", "text": "232 BC"},
            {"id": "D", "text": "240 BC"}
        ],
        "correctOptionId": "A",
        "solution": "The Kalinga War was fought in 261 BC between the Maurya Empire under Ashoka and the state of Kalinga."
    },
    {
        "text": "Which is the largest organ in the human body?",
        "options": [
            {"id": "A", "text": "Liver"},
            {"id": "B", "text": "Heart"},
            {"id": "C", "text": "Skin"},
            {"id": "D", "text": "Kidney"}
        ],
        "correctOptionId": "C",
        "solution": "The skin is the largest organ of the human body, covering its entire external surface."
    },
    {
        "text": "Where is the headquarters of ISRO located?",
        "options": [
            {"id": "A", "text": "New Delhi"},
            {"id": "B", "text": "Mumbai"},
            {"id": "C", "text": "Chennai"},
            {"id": "D", "text": "Bengaluru"}
        ],
        "correctOptionId": "D",
        "solution": "The headquarters of the Indian Space Research Organisation (ISRO) is located in Bengaluru, Karnataka."
    },
    {
        "text": "Which Vitamin is essential for blood clotting?",
        "options": [
            {"id": "A", "text": "Vitamin A"},
            {"id": "B", "text": "Vitamin K"},
            {"id": "C", "text": "Vitamin C"},
            {"id": "D", "text": "Vitamin D"}
        ],
        "correctOptionId": "B",
        "solution": "Vitamin K is essential for the synthesis of proteins required for blood coagulation (clotting)."
    },
    {
        "text": "Who wrote the book 'Discovery of India'?",
        "options": [
            {"id": "A", "text": "Mahatma Gandhi"},
            {"id": "B", "text": "Sardar Patel"},
            {"id": "C", "text": "Jawaharlal Nehru"},
            {"id": "D", "text": "Subhash Chandra Bose"}
        ],
        "correctOptionId": "C",
        "solution": "'The Discovery of India' was written by Jawaharlal Nehru during his imprisonment in 1942–1946 at Ahmednagar Fort."
    },
    {
        "text": "What is the SI unit of Force?",
        "options": [
            {"id": "A", "text": "Pascal"},
            {"id": "B", "text": "Joule"},
            {"id": "C", "text": "Newton"},
            {"id": "D", "text": "Watt"}
        ],
        "correctOptionId": "C",
        "solution": "The SI unit of Force is the Newton (N), named after Sir Isaac Newton."
    },
    {
        "text": "Which river is known as the 'Sorrow of Bihar'?",
        "options": [
            {"id": "A", "text": "Ganga"},
            {"id": "B", "text": "Kosi"},
            {"id": "C", "text": "Gandak"},
            {"id": "D", "text": "Son"}
        ],
        "correctOptionId": "B",
        "solution": "The Kosi River is known as the 'Sorrow of Bihar' due to its frequent and devastating floods."
    },
    {
        "text": "The constitution of India was adopted on:",
        "options": [
            {"id": "A", "text": "26th January 1950"},
            {"id": "B", "text": "26th November 1949"},
            {"id": "C", "text": "15th August 1947"},
            {"id": "D", "text": "2nd October 1948"}
        ],
        "correctOptionId": "B",
        "solution": "The Constitution was adopted by the Constituent Assembly on 26th November 1949 and came into effect on 26th January 1950."
    }
]

# 3. PREPARE THE EXAM OBJECT
# You can change 'title' and 'shift' here if you want to upload a different paper
exam_paper = {
    "title": "General Studies Mock Test - 01",
    "shift": "Morning Shift",
    "questions": trial_questions
}

# 4. UPLOAD TO MONGODB
try:
    print("Connecting to MongoDB...")
    client = MongoClient(MONGO_URI)
    
    # Access the database (It usually defaults to 'test' or whatever is in your URI)
    # If your URI is ...mongodb.net/exam_db?..., it will use 'exam_db'
    db = client.get_database() 
    
    print(f"Uploading '{exam_paper['title']}'...")
    
    # Insert into the 'papers' collection
    result = db.papers.insert_one(exam_paper)
    
    print("✅ SUCCESS!")
    print(f"Paper inserted with ID: {result.inserted_id}")
    print("Go refresh your website to see the new questions.")

except Exception as e:
    print(f"❌ Error uploading data: {e}")

finally:
    if 'client' in locals():
        client.close()