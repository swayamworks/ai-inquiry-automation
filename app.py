import json
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load data
with open("faqs.json") as f:
    data = json.load(f)

all_variations = []
answers = []
intents = []

for item in data:
    for q in item["variations"]:
        all_variations.append(q.lower())
        answers.append(item["answer"])
        intents.append(item["intent"])

vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(all_variations)

# Lead state
lead_mode = False
lead_step = None
lead_data = {}

def save_lead(data):
    with open("leads.json", "r+") as f:
        leads = json.load(f)
        leads.append(data)
        f.seek(0)
        json.dump(leads, f, indent=2)

def ask_bot(user_input):
    global lead_mode, lead_step, lead_data

    user_input = user_input.lower()

    # --- LEAD FLOW ---
    if lead_mode:
        if lead_step == "name":
            lead_data["name"] = user_input
            lead_step = "phone"
            return "Nice to meet you 👍 What's your phone number?"

        elif lead_step == "phone":
            lead_data["phone"] = user_input
            save_lead(lead_data)

            lead_mode = False
            lead_step = None
            lead_data = {}

            return "Perfect. Our team will contact you soon."

    # If user says yes → start lead capture
    if user_input in ["yes", "yeah", "yep", "ok", "sure", "haan"]:
        lead_mode = True
        lead_step = "name"
        return "Great! What's your name?"

    # --- NORMAL BOT ---
    user_vec = vectorizer.transform([user_input])
    similarity = cosine_similarity(user_vec, X)

    best_match = similarity.argmax()
    score = similarity[0][best_match]
    matched_intent = intents[best_match]

    if matched_intent == "greeting":
        return answers[best_match]

    if matched_intent == "goodbye":
        return answers[best_match]

    if score < 0.35:
        return "I can help with fees, courses, timings, and more. What would you like to know?"

    # Soft CTA only for high intent
    if matched_intent in ["fees", "demo", "admission"]:
        return answers[best_match] + "\n\nWant help getting started?"

    return answers[best_match]

