from tkinter import *
import joblib

# load model
model = joblib.load("career_model.pkl")

# helper functions

def clean_text(text):
    return str(text).strip().lower()


branch_keywords = {
    "CSE": ["python", "java", "sql", "machine learning", "react", "ai", "data science", "nlp", "tensorflow", "deep learning"],
    "ECE": ["arduino", "iot", "embedded", "vlsi", "pcb", "matlab", "electronics", "sensor"],
    "EEE": ["plc", "power systems", "automation", "electrical", "circuit", "control"],
    "MECH": ["autocad", "solidworks", "ansys", "mechanical", "cad", "design"],
    "CIVIL": ["staad", "surveying", "construction", "structural", "civil", "building"],
    "MBA": ["marketing", "finance", "management", "leadership", "business", "strategy"]
}


def detect_branch(text):
    text = text.lower()
    for branch, keywords in branch_keywords.items():
        for keyword in keywords:
            if keyword in text:
                return branch
    return "UNKNOWN"


def calculate_resume_score(text, branch):
    text = text.lower()
    keywords = branch_keywords.get(branch, [])
    if not keywords:
        return 0
    matches = sum(1 for word in keywords if word in text)
    return min(100, int((matches / len(keywords)) * 100))


def skill_gap_analyzer(text, branch):
    text = text.lower()
    required_skills = branch_keywords.get(branch, [])
    return [skill for skill in required_skills if skill not in text]


def generate_interview_questions(branch):
    if branch == "CSE":
        return [
            "What is Python?",
            "What is Machine Learning?",
            "What is SQL?"
        ]
    if branch == "ECE":
        return [
            "What is VLSI?",
            "What is IoT?",
            "What is Embedded Systems?"
        ]
    if branch == "EEE":
        return [
            "What is PLC?",
            "What is Electrical Circuit?",
            "What is Automation?"
        ]
    if branch == "MECH":
        return [
            "What is AutoCAD?",
            "What is Mechanical Design?",
            "What is CAD Modeling?"
        ]
    if branch == "CIVIL":
        return [
            "What is Surveying?",
            "What is Construction Planning?",
            "What is Structural Analysis?"
        ]
    if branch == "MBA":
        return [
            "What is Leadership?",
            "What is Marketing?",
            "What is Business Strategy?"
        ]
    return ["No Questions Available"]


def career_insights(branch):
    insights = {
        "CSE": [
            "AI Engineer: Build intelligent systems using machine learning.",
            "Software Developer: Design and develop software applications.",
            "Data Scientist: Analyze data and create predictive models."
        ],
        "ECE": [
            "VLSI Engineer: Design semiconductor chips and circuits.",
            "Embedded Engineer: Build software for hardware devices.",
            "IoT Engineer: Connect devices to the internet for smart systems."
        ],
        "EEE": [
            "Electrical Engineer: Work on power systems and electrical circuits.",
            "Automation Engineer: Create automated control systems."
        ],
        "MECH": [
            "Mechanical Engineer: Design machines and mechanical systems.",
            "CAD Designer: Create engineering drawings and models."
        ],
        "CIVIL": [
            "Structural Engineer: Design building structures and safety systems.",
            "Site Engineer: Manage construction projects on-site."
        ],
        "MBA": [
            "HR Manager: Manage people and organizational processes.",
            "Marketing Manager: Plan and execute marketing campaigns."
        ]
    }
    return insights.get(branch, ["No career insights available."])


def personality_comparison(personality):
    descriptions = {
        "INFJ": "Creative and inspirational personality.",
        "INFP": "Idealistic and empathetic personality.",
        "ENTP": "Curious and inventive personality.",
        "INTP": "Analytical and logical personality.",
        "INTJ": "Strategic and logical thinker.",
        "ESTJ": "Practical and organized personality.",
        "ESFJ": "Supportive and cooperative personality.",
    }
    return descriptions.get(personality, "Balanced and adaptable personality.")


# create window
window = Tk()
window.title("AI Career Guidance System")
window.geometry("700x700")

# heading
heading = Label(
    window,
    text="AI Career Guidance System",
    font=("Arial", 20, "bold")
)
heading.pack(pady=20)

# skills label
skills_label = Label(window, text="Enter Skills")
skills_label.pack()

# skills input
skills_entry = Entry(window, width=70)
skills_entry.pack(pady=10)

# thoughts label
thoughts_label = Label(window, text="Enter Thoughts")
thoughts_label.pack()

# thoughts input
thoughts_entry = Entry(window, width=70)
thoughts_entry.pack(pady=10)

# result label
result_label = Label(window, text="", font=("Arial", 14))
result_label.pack(pady=10)

# report text widget
report_text = Text(window, width=85, height=20, wrap=WORD)
report_text.pack(pady=10)


def analyze():
    skills = skills_entry.get().strip()
    thoughts = thoughts_entry.get().strip()

    if not skills and not thoughts:
        result_label.config(text="Please enter your skills or thoughts first.")
        report_text.delete("1.0", END)
        return

    user_input = skills + " " + thoughts
    cleaned_input = clean_text(user_input)
    try:
        prediction = model.predict([cleaned_input])
        personality = str(prediction[0])
    except Exception as e:
        result_label.config(text=f"Prediction error: {e}")
        report_text.delete("1.0", END)
        return

    branch = detect_branch(user_input)
    resume_score = calculate_resume_score(user_input, branch)
    missing_skills = skill_gap_analyzer(user_input, branch)
    interview_questions = generate_interview_questions(branch)
    career_summaries = career_insights(branch)
    description = personality_comparison(personality)

    sentiment = "Positive" if any(word in thoughts.lower() for word in ["good", "love", "enjoy", "positive", "happy", "excited"]) else ("Negative" if any(word in thoughts.lower() for word in ["bad", "sad", "worried", "tired", "stress"]) else "Neutral")

    try:
        confidence_score = min(abs(model.decision_function([cleaned_input]).max()) * 100, 100)
    except Exception:
        confidence_score = 0.0

    careers = []
    if branch == "CSE":
        careers = ["AI Engineer", "Software Developer", "Data Scientist"]
    elif branch == "ECE":
        careers = ["VLSI Engineer", "Embedded Engineer", "IoT Engineer"]
    elif branch == "EEE":
        careers = ["Electrical Engineer", "Automation Engineer"]
    elif branch == "MECH":
        careers = ["Mechanical Engineer", "CAD Designer"]
    elif branch == "CIVIL":
        careers = ["Structural Engineer", "Site Engineer"]
    elif branch == "MBA":
        careers = ["HR Manager", "Marketing Manager"]
    else:
        careers = ["Not Available"]

    report_lines = [
        "========== AI REPORT ==========",
        "",
        "Predicted Personality:",
        personality,
        "",
        "Description:",
        description,
        "",
        "Sentiment:",
        sentiment,
        "",
        "Prediction Confidence:",
        f"{round(confidence_score, 2)} %",
        "",
        "Detected Branch:",
        branch,
        "",
        "Resume Score:",
        f"{resume_score} /100",
        "",
        "Recommended Careers:",
    ]
    for career in careers:
        report_lines.append(f"- {career}")
    report_lines.extend([
        "",
        "Career Insights:",
    ])
    for insight in career_summaries:
        report_lines.append(f"- {insight}")
    report_lines.extend([
        "",
        "Missing Skills:",
    ])
    for skill in missing_skills:
        report_lines.append(f"- {skill}")
    report_lines.extend([
        "",
        "Interview Questions:",
    ])
    for q in interview_questions:
        report_lines.append(f"- {q}")
    report_lines.extend([
        "",
        f"Comparing personality: {personality}",
        "This would typically involve comparing the predicted personality to average traits or other profiles.",
    ])

    report = "\n".join(report_lines)
    report_text.delete("1.0", END)
    report_text.insert(END, report)
    result_label.config(text=f"Predicted Personality: {personality}")


# analyze button
analyze_button = Button(
    window,
    text="Analyze",
    command=analyze
)
analyze_button.pack(pady=10)

# run app
window.mainloop()
