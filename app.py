from flask import Flask, render_template, request, redirect, session
from deep_translator import GoogleTranslator
from data_base import create_table, insert_data, fetch_data

app = Flask(__name__)
app.secret_key = "secret123"

# ✅ Create DB table
create_table()

# 🌍 BUTTON TRANSLATIONS
translations = {
    "English": {"yes": "Yes", "no": "No", "review": "Review Your Answers", "submit": "Submit to Doctor"},
    "Hindi": {"yes": "हाँ", "no": "नहीं", "review": "अपने उत्तर देखें", "submit": "डॉक्टर को भेजें"},
    "Kannada": {"yes": "ಹೌದು", "no": "ಇಲ್ಲ", "review": "ನಿಮ್ಮ ಉತ್ತರಗಳನ್ನು ಪರಿಶೀಲಿಸಿ", "submit": "ಡಾಕ್ಟರ್‌ಗೆ ಕಳುಹಿಸಿ"},
    "Tamil": {"yes": "ஆம்", "no": "இல்லை", "review": "உங்கள் பதில்களை சரிபார்க்கவும்", "submit": "மருத்துவருக்கு அனுப்பு"},
    "Telugu": {"yes": "అవును", "no": "కాదు", "review": "మీ సమాధానాలను పరిశీలించండి", "submit": "డాక్టర్‌కు పంపండి"},
    "Malayalam": {"yes": "അതെ", "no": "ഇല്ല", "review": "നിങ്ങളുടെ ഉത്തരങ്ങൾ പരിശോധിക്കുക", "submit": "ഡോക്ടറിലേക്ക് അയക്കുക"},
    "Marathi": {"yes": "होय", "no": "नाही", "review": "आपली उत्तरे तपासा", "submit": "डॉक्टरकडे पाठवा"}
}

# 🌍 LANGUAGE MAP
lang_map = {
    "Hindi": "hi",
    "Kannada": "kn",
    "Tamil": "ta",
    "Telugu": "te",
    "Malayalam": "ml",
    "Marathi": "mr"
}

#  CACHE (FASTER)
cache = {}

def translate_text(text, lang):
    clean = text.replace("_", " ").capitalize()

    if lang == "English":
        return clean

    key = text + lang
    if key in cache:
        return cache[key]

    try:
        translated = GoogleTranslator(source='auto', target=lang_map[lang]).translate(clean)
        cache[key] = translated
        return translated
    except:
        return clean


#  DEPARTMENTS + SYMPTOMS
department_symptoms = {

    "General": [
        "fever","cough","fatigue","headache","nausea",
        "vomiting","dizziness","body_pain","loss_of_appetite","weight_loss"
    ],

    "Gynecology": [
        "irregular_periods","missed_periods","heavy_bleeding","spotting",
        "pelvic_pain","abdominal_pain","vaginal_discharge","pain_intercourse",
        "breast_pain","hormonal_imbalance"
    ],

    "Orthopedic": [
        "joint_pain","back_pain","neck_pain","muscle_pain",
        "stiffness","swelling","difficulty_walking","bone_pain",
        "limited_movement","posture_problem"
    ],

    "Cardiology": [
        "chest_pain","shortness_of_breath","palpitations","high_bp",
        "low_bp","fatigue","dizziness","swelling",
        "chest_tightness","irregular_heartbeat"
    ],

    "Neurology": [
        "headache","dizziness","memory_loss","confusion",
        "seizures","numbness","weakness","blurred_vision",
        "speech_problem","balance_issue"
    ],

    "Pediatric": [
        "fever","cough","runny_nose","vomiting","diarrhea",
        "rash","irritability","loss_of_appetite",
        "sleep_problem","weight_loss"
    ],

    "ENT": [
        "ear_pain","hearing_loss","ringing_ears","sore_throat",
        "runny_nose","sinus_pressure","nose_bleed",
        "voice_change","difficulty_swallowing","cold"
    ],

    "Oncology": [
        "unexplained_weight_loss","fatigue","lump","pain",
        "persistent_cough","bleeding","skin_changes",
        "difficulty_swallowing","chronic_fever","night_sweats"
    ]
}


# 🏠 HOME
@app.route("/")
def home():
    return render_template("index.html")


# 🔹 SAVE LANGUAGE + DEPARTMENT
@app.route("/save_selection", methods=["POST"])
def save_selection():
    session.clear()
    session["language"] = request.form["language"]
    session["department"] = request.form["department"]
    return redirect("/details")


# 🔹 DETAILS PAGE
@app.route("/details")
def details():
    return render_template("details.html")


# 🔹 START QUESTIONS
@app.route("/save_details", methods=["POST"])
def save_details():
    session["answers"] = []
    session["q_index"] = 0
    return redirect("/questions")


# ❓ QUESTIONS FLOW
@app.route("/questions", methods=["GET", "POST"])
def questions():

    dept = session.get("department")
    lang = session.get("language", "English")
    questions_list = department_symptoms.get(dept, [])

    index = session.get("q_index", 0)

    if request.method == "POST":
        ans = request.form.get("answer")

        if index < len(session["answers"]):
            session["answers"][index] = ans
        else:
            session["answers"].append(ans)

        session["q_index"] += 1
        index = session["q_index"]

    if index >= len(questions_list):
        return redirect("/review")

    question = translate_text(questions_list[index], lang)
    t = translations.get(lang, translations["English"])

    return render_template(
        "questions.html",
        question=question,
        index=index + 1,
        total=len(questions_list),
        t=t
    )


# 🔍 REVIEW PAGE
@app.route("/review")
def review():

    dept = session.get("department")
    lang = session.get("language", "English")
    t = translations.get(lang, translations["English"])

    questions_list = department_symptoms.get(dept, [])
    answers = session.get("answers", [])

    review_data = []

    for i, symptom in enumerate(questions_list):
        answer = t["yes"] if i < len(answers) and answers[i] == "yes" else t["no"]

        review_data.append({
            "symptom": translate_text(symptom, lang),
            "answer": answer
        })

    return render_template("review.html", review_data=review_data, t=t)


# ✏️ EDIT ANSWER
@app.route("/edit/<int:index>")
def edit(index):
    session["q_index"] = index
    return redirect("/questions")


# ✅ FINAL SUBMIT → SAVE TO DATABASE
@app.route("/result")
def result():

    dept = session.get("department")
    answers = session.get("answers", [])
    questions_list = department_symptoms.get(dept, [])

    symptoms_text = ""
    for i, symptom in enumerate(questions_list):
        ans = "Yes" if i < len(answers) and answers[i] == "yes" else "No"
        symptoms_text += f"{symptom}: {ans}, "

    insert_data(dept, symptoms_text)

    return render_template("submitted.html")


# 👨‍⚕️ DOCTOR DASHBOARD
@app.route("/doctor")
def doctor():
    data = fetch_data()
    return render_template("doctor.html", data=data)


# 🚀 RUN APP
if __name__ == "__main__":
    app.run(debug=True)
