from flask import Flask, render_template, request
import PyPDF2

app = Flask(__name__)

# -------- Load Skills --------
def load_skills():
    with open("skills.txt", "r") as f:
        return f.read().splitlines()


# -------- Extract Skills --------
def extract_skills(text, skills_list):
    found_skills = []

    for skill in skills_list:
        if skill.lower() in text.lower():
            found_skills.append(skill)

    return found_skills


# -------- Missing Skills --------
def missing_skills(found_skills, skills_list):
    missing = []

    for skill in skills_list:
        if skill not in found_skills:
            missing.append(skill)

    return missing


# -------- Score --------
def calculate_score(found_skills, total_skills):
    return int((len(found_skills) / total_skills) * 100)


# -------- Job Recommendation --------
def recommend_jobs(skills):
    if "python" in skills:
        return "Software Developer, Data Analyst"
    elif "html" in skills:
        return "Frontend Developer"
    elif "java" in skills:
        return "Backend Developer"
    else:
        return "General IT Roles"


# -------- Feedback --------
def resume_feedback(score):
    if score > 75:
        return "Excellent Resume 👍"
    elif score > 50:
        return "Good but can improve"
    else:
        return "Needs improvement"


# -------- Home --------
@app.route('/')
def home():
    return render_template('index.html')


# -------- Analyze --------
@app.route('/analyze', methods=['POST'])
def analyze():
    file = request.files['resume']

    pdf = PyPDF2.PdfReader(file)
    text = ""

    for page in pdf.pages:
        if page.extract_text():
            text += page.extract_text()

    # Load skills
    skills_list = load_skills()

    # Process
    skills = extract_skills(text, skills_list)
    missing = missing_skills(skills, skills_list)
    score = calculate_score(skills, len(skills_list))
    jobs = recommend_jobs(skills)
    feedback = resume_feedback(score)

    # Convert skills to UI badges
    skills_html = "".join([f'<span class="badge bg-success m-1">{s}</span>' for s in skills])
    missing_html = "".join([f'<span class="badge bg-danger m-1">{s}</span>' for s in missing])

    # -------- Result UI --------
    return f"""
    <html>
    <head>
    <title>Result</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    </head>

    <body style="background:#f5f7fa;">
    <div class="container mt-5">

    <div class="card p-4 shadow">
    <h2 class="text-center mb-4">📊 Resume Analysis Result</h2>

    <h5>✅ Skills Found:</h5>
    <div>{skills_html}</div>

    <h5 class="mt-3">❌ Missing Skills:</h5>
    <div>{missing_html}</div>

    <p class="mt-3"><strong>Resume Score:</strong> {score}%</p>

    <div class="progress mb-3">
      <div class="progress-bar bg-success" style="width:{score}%">{score}%</div>
    </div>

    <p><strong>Recommended Jobs:</strong> {jobs}</p>

    <p><strong>Feedback:</strong> {feedback}</p>

    <div class="text-center mt-3">
        <a href="/" class="btn btn-primary">Analyze Another Resume</a>
    </div>

    </div>

    </div>
    </body>
    </html>
    """


# -------- Run --------
if __name__ == '__main__':
    app.run(debug=True)