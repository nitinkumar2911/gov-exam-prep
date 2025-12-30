import pymongo
from datetime import datetime

# --- CONFIGURATION ---
DB_URI = "mongodb+srv://nitinkumar2911:9259430033@m0.9hipwmx.mongodb.net/gov_prep?appName=M0"
EXAM_TITLE = "RRB Technician Grade-I Signal (Mock Test)"
TOTAL_QUESTIONS = 100

# --- CONNECT ---
client = pymongo.MongoClient(DB_URI)
db = client["gov_prep"]
collection = db["papers"]

# --- REAL QUESTIONS (Sample of 10) ---
real_questions = [
    {
        "text": "Which law states that 'Voltage is directly proportional to Current'?",
        "options": [{"id": "A", "text": "Newton's Law"}, {"id": "B", "text": "Ohm's Law"}, {"id": "C", "text": "Pascal's Law"}, {"id": "D", "text": "Boyle's Law"}],
        "correctOptionId": "B",
        "solution": "Ohm's law states that V = IR."
    },
    {
        "text": "What is the unit of Electrical Resistance?",
        "options": [{"id": "A", "text": "Volt"}, {"id": "B", "text": "Ampere"}, {"id": "C", "text": "Ohm"}, {"id": "D", "text": "Watt"}],
        "correctOptionId": "C",
        "solution": "The SI unit of resistance is the Ohm (Ω)."
    },
    {
        "text": "The filament of an electric bulb is made of:",
        "options": [{"id": "A", "text": "Copper"}, {"id": "B", "text": "Aluminum"}, {"id": "C", "text": "Lead"}, {"id": "D", "text": "Tungsten"}],
        "correctOptionId": "D",
        "solution": "Tungsten has a very high melting point."
    },
    {
        "text": "Where is the headquarters of Indian Railways located?",
        "options": [{"id": "A", "text": "Mumbai"}, {"id": "B", "text": "Kolkata"}, {"id": "C", "text": "New Delhi"}, {"id": "D", "text": "Chennai"}],
        "correctOptionId": "C",
        "solution": "The headquarters is in New Delhi."
    },
    {
        "text": "Convert 72 km/hr into m/s.",
        "options": [{"id": "A", "text": "10 m/s"}, {"id": "B", "text": "20 m/s"}, {"id": "C", "text": "25 m/s"}, {"id": "D", "text": "15 m/s"}],
        "correctOptionId": "B",
        "solution": "72 * (5/18) = 20 m/s."
    },
    {
        "text": "Which gas is used in fire extinguishers?",
        "options": [{"id": "A", "text": "Oxygen"}, {"id": "B", "text": "Nitrogen"}, {"id": "C", "text": "Carbon Dioxide"}, {"id": "D", "text": "Hydrogen"}],
        "correctOptionId": "C",
        "solution": "CO2 cuts off the oxygen supply."
    },
    {
        "text": "If A completes work in 10 days and B in 15 days, together they take?",
        "options": [{"id": "A", "text": "5 days"}, {"id": "B", "text": "6 days"}, {"id": "C", "text": "8 days"}, {"id": "D", "text": "9 days"}],
        "correctOptionId": "B",
        "solution": "(10*15) / (10+15) = 150/25 = 6 days."
    },
    {
        "text": "The chemically most active non-metal is:",
        "options": [{"id": "A", "text": "Sulphur"}, {"id": "B", "text": "Oxygen"}, {"id": "C", "text": "Fluorine"}, {"id": "D", "text": "Iodine"}],
        "correctOptionId": "C",
        "solution": "Fluorine is the most electronegative element."
    },
    {
        "text": "Sound travels fastest in:",
        "options": [{"id": "A", "text": "Vacuum"}, {"id": "B", "text": "Air"}, {"id": "C", "text": "Water"}, {"id": "D", "text": "Steel"}],
        "correctOptionId": "D",
        "solution": "Sound requires a medium; it travels fastest in solids like Steel."
    },
    {
        "text": "Who is known as the 'Missile Man of India'?",
        "options": [{"id": "A", "text": "Vikram Sarabhai"}, {"id": "B", "text": "APJ Abdul Kalam"}, {"id": "C", "text": "Homi Bhabha"}, {"id": "D", "text": "CV Raman"}],
        "correctOptionId": "B",
        "solution": "Dr. APJ Abdul Kalam."
    }
]

# --- GENERATE REMAINING QUESTIONS (To reach 100) ---
print(f"Generating {TOTAL_QUESTIONS - len(real_questions)} filler questions...")
all_questions = real_questions.copy()

for i in range(len(real_questions) + 1, TOTAL_QUESTIONS + 1):
    all_questions.append({
        "text": f"Question Number {i}: This is a sample practice question for logic testing.",
        "options": [
            {"id": "A", "text": "Option One"},
            {"id": "B", "text": "Option Two"},
            {"id": "C", "text": "Option Three"},
            {"id": "D", "text": "Option Four"}
        ],
        "correctOptionId": "A",
        "solution": "This is a placeholder solution."
    })

# --- UPLOAD ---
exam_data = {
    "title": EXAM_TITLE,
    "exam_date": "2024-12-15",
    "shift": "Shift 1",
    "duration_mins": 90,
    "questions": all_questions,
    "createdAt": datetime.now()
}

collection.insert_one(exam_data)
print("------------------------------------------------")
print(f"✅ SUCCESS! Added '{EXAM_TITLE}' with {len(all_questions)} questions.")
print("------------------------------------------------")