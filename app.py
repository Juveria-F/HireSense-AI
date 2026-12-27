
import streamlit as st
import re
import io
import html
from datetime import datetime

from PyPDF2 import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
)

# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="HireSense AI",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================================
# 2. PREMIUM DARK THEME
# =====================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
    --bg: #0B1120;
    --sidebar: #111C30;
    --card: #172338;
    --border: #293A55;
    --heading: #F8FAFC;
    --text: #E2E8F0;
    --muted: #A5B4C8;
    --purple: #8B5CF6;
}

/* MAIN BACKGROUND */

.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"],
[data-testid="stMainBlockContainer"] {
    background: #0B1120 !important;
    color: #E2E8F0 !important;
    font-family: 'Inter', sans-serif !important;
}

[data-testid="stHeader"] {
    background: #0B1120 !important;
}

.block-container {
    max-width: 1450px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* ALL TEXT */

.stApp p,
.stApp li,
.stApp label,
.stMarkdown,
.stMarkdown p,
.stMarkdown li,
[data-testid="stWidgetLabel"] p,
[data-testid="stCaptionContainer"] p {
    color: #E2E8F0 !important;
}

h1, h2, h3, h4, h5, h6 {
    color: #F8FAFC !important;
    font-weight: 750 !important;
}

/* SIDEBAR */

[data-testid="stSidebar"],
[data-testid="stSidebar"] > div {
    background: #111C30 !important;
}

[data-testid="stSidebar"] {
    border-right: 1px solid #293A55 !important;
}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] span {
    color: #DCE5F2 !important;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #C4B5FD !important;
}

/* HEADINGS */

.main-title {
    color: #F8FAFC !important;
    font-size: 38px;
    font-weight: 800;
    letter-spacing: -1px;
}

.subtitle {
    color: #A5B4C8 !important;
    font-size: 15px;
    margin-bottom: 28px;
}

.section-title {
    color: #C4B5FD !important;
    font-size: 24px;
    font-weight: 750;
    margin: 24px 0 16px;
}

/* CARDS */

[data-testid="stVerticalBlockBorderWrapper"] {
    background: #172338 !important;
    border: 1px solid #293A55 !important;
    border-radius: 15px !important;
}

.metric-card {
    background: #172338 !important;
    border: 1px solid #293A55;
    border-radius: 15px;
    padding: 23px;
    min-height: 125px;
    box-shadow: 0 5px 18px rgba(0,0,0,0.18);
}

.metric-label {
    color: #A5B4C8 !important;
    font-size: 14px;
    font-weight: 600;
}

.metric-value {
    color: #A78BFA !important;
    font-size: 34px;
    font-weight: 800;
    margin-top: 10px;
}

/* SKILL TAGS */

.skill-tag,
.success-tag,
.missing-tag {
    display: inline-block;
    padding: 8px 13px;
    border-radius: 20px;
    margin: 4px;
    font-size: 13px;
    font-weight: 700;
}

.skill-tag {
    background: #312E81 !important;
    color: #DDD6FE !important;
}

.success-tag {
    background: #14532D !important;
    color: #BBF7D0 !important;
}

.missing-tag {
    background: #7F1D1D !important;
    color: #FECACA !important;
}

/* BUTTONS */

.stButton > button,
.stDownloadButton > button {
    background: #7C3AED !important;
    color: #FFFFFF !important;
    border: 1px solid #8B5CF6 !important;
    border-radius: 10px !important;
    font-weight: 700 !important;
    min-height: 44px;
}

.stButton > button *,
.stDownloadButton > button * {
    color: #FFFFFF !important;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    background: #6D28D9 !important;
    border-color: #A78BFA !important;
}

/* INPUTS */

.stTextInput input,
.stTextArea textarea {
    background: #172338 !important;
    color: #F8FAFC !important;
    border: 1px solid #40516D !important;
    border-radius: 9px !important;
    caret-color: #FFFFFF !important;
}

.stTextInput input::placeholder,
.stTextArea textarea::placeholder {
    color: #94A3B8 !important;
    opacity: 1 !important;
}

/* DROPDOWNS */

[data-baseweb="select"] > div {
    background: #172338 !important;
    border-color: #40516D !important;
}

[data-baseweb="select"] * {
    color: #F8FAFC !important;
}

/* FILE UPLOADER */

[data-testid="stFileUploader"] {
    background: #172338 !important;
    border: 2px dashed #8B5CF6 !important;
    border-radius: 14px !important;
    padding: 15px;
}

[data-testid="stFileUploader"] * {
    color: #E2E8F0 !important;
}

/* EXPANDERS */

[data-testid="stExpander"] {
    background: #172338 !important;
    border: 1px solid #293A55 !important;
    border-radius: 12px !important;
}

[data-testid="stExpander"] summary,
[data-testid="stExpander"] summary * {
    color: #F8FAFC !important;
}

/* RADIO BUTTONS */

[data-testid="stRadio"] label {
    color: #E2E8F0 !important;
}

/* PROGRESS BAR */

.stProgress > div > div {
    background: #293A55 !important;
}

.stProgress > div > div > div {
    background: #8B5CF6 !important;
}

/* DIVIDERS */

hr {
    border-color: #293A55 !important;
}

/* ALERTS */

[data-testid="stAlert"] {
    border-radius: 10px;
}

/* FOOTER */

.footer {
    color: #94A3B8 !important;
    text-align: center;
    padding: 25px;
}

#MainMenu, footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# 3. UNIVERSAL SKILL DATABASE
# =====================================================

SKILL_ALIASES = {
    "Python": ["python programming"],
    "Java": ["java programming", "core java"],
    "C": ["c programming", "c language"],
    "C++": ["cpp"],
    "C#": ["c sharp"],
    "JavaScript": ["javascript", "js"],
    "TypeScript": ["typescript"],
    "HTML": ["html5"],
    "CSS": ["css3"],
    "React": ["reactjs", "react.js"],
    "Node.js": ["nodejs"],
    "SQL": ["structured query language"],
    "MySQL": [],
    "PostgreSQL": ["postgres"],
    "MongoDB": [],
    "Git": ["version control"],
    "GitHub": [],
    "REST API": ["restful api", "restful services"],
    "Linux": [],
    "Docker": [],
    "Kubernetes": [],
    "AWS": ["amazon web services"],
    "Azure": ["microsoft azure"],
    "Cybersecurity": ["cyber security"],
    "Networking": ["computer networking"],
    "Data Structures": ["data structure"],
    "Algorithms": ["algorithm"],
    "Problem Solving": ["analytical problem solving"],
    "OOP": ["oops", "object oriented programming"],
    "Software Testing": ["manual testing"],
    "Machine Learning": ["ml"],
    "Deep Learning": [],
    "Artificial Intelligence": ["ai"],
    "NLP": ["natural language processing"],
    "Computer Vision": [],

    "Excel": ["microsoft excel", "ms excel"],
    "Power BI": ["powerbi"],
    "Tableau": [],
    "Pandas": [],
    "NumPy": [],
    "Matplotlib": [],
    "Seaborn": [],
    "Data Analysis": ["data analytics"],
    "Data Visualization": ["data visualisation"],
    "Statistics": ["statistical analysis"],
    "Probability": [],
    "EDA": ["exploratory data analysis"],
    "Data Cleaning": ["data cleansing"],
    "Data Mining": [],
    "Data Science": [],
    "Big Data": [],
    "ETL": ["extract transform load"],
    "Business Intelligence": ["bi"],
    "Dashboard Development": ["dashboard creation"],

    "Patient Care": ["patient assistance"],
    "Clinical Assessment": ["patient assessment"],
    "First Aid": [],
    "CPR": ["cardiopulmonary resuscitation"],
    "BLS": ["basic life support"],
    "ACLS": ["advanced cardiac life support"],
    "Medication Administration": ["administering medication"],
    "Wound Care": ["wound dressing"],
    "Vital Signs Monitoring": ["vital signs"],
    "Patient Monitoring": [],
    "Nursing Care": [],
    "Emergency Care": [],
    "Medical Records": ["electronic medical records"],
    "Infection Control": [],
    "Phlebotomy": ["blood collection"],
    "Medical Terminology": [],
    "Diagnostic Imaging": [],
    "Laboratory Testing": ["lab testing"],
    "Pharmacology": [],
    "Clinical Documentation": [],

    "Teaching": ["classroom teaching"],
    "Lesson Planning": ["lesson preparation"],
    "Classroom Management": [],
    "Curriculum Development": [],
    "Student Assessment": ["student evaluation"],
    "Educational Technology": ["edtech"],
    "Tutoring": ["academic tutoring"],
    "Communication": ["communication skills"],
    "Public Speaking": [],
    "Research": ["academic research"],

    "Construction": ["construction work"],
    "Masonry": ["bricklaying"],
    "Carpentry": ["woodworking"],
    "Plumbing": ["plumber"],
    "Electrical Work": ["electrician skills"],
    "Welding": [],
    "Painting": ["wall painting"],
    "Equipment Operation": ["operating machinery"],
    "Heavy Machinery": ["heavy equipment"],
    "Site Safety": ["construction safety"],
    "Material Handling": [],
    "Blueprint Reading": ["technical drawings"],
    "Maintenance": ["equipment maintenance"],
    "Physical Stamina": ["physical fitness"],
    "Quality Control": ["quality inspection"],

    "Accounting": [],
    "Bookkeeping": [],
    "Financial Analysis": [],
    "Financial Reporting": [],
    "Taxation": ["tax preparation"],
    "Auditing": ["audit"],
    "Payroll": ["payroll management"],
    "Budgeting": ["budget management"],
    "Tally": ["tally prime"],
    "GST": ["goods and services tax"],
    "Accounts Payable": [],
    "Accounts Receivable": [],

    "Digital Marketing": [],
    "SEO": ["search engine optimization", "search engine optimisation"],
    "SEM": ["search engine marketing"],
    "Social Media Marketing": [],
    "Content Writing": ["content creation"],
    "Copywriting": [],
    "Email Marketing": [],
    "Google Analytics": ["ga4"],
    "Market Research": [],
    "Sales": ["sales management"],
    "Lead Generation": [],
    "CRM": ["customer relationship management"],
    "Negotiation": ["negotiation skills"],

    "Customer Service": ["customer support"],
    "Data Entry": ["data typing"],
    "Typing": ["fast typing"],
    "Documentation": ["document management"],
    "Microsoft Word": ["ms word"],
    "PowerPoint": ["microsoft powerpoint"],
    "Scheduling": ["appointment scheduling"],
    "Administration": ["administrative support"],
    "Time Management": [],
    "Teamwork": ["team collaboration"],
    "Leadership": ["team leadership"],
    "Organization": ["organisational skills", "organization skills"],
    "Attention to Detail": ["detail oriented"],

    "Graphic Design": [],
    "UI Design": ["user interface design"],
    "UX Design": ["user experience design"],
    "Figma": [],
    "Photoshop": ["adobe photoshop"],
    "Illustrator": ["adobe illustrator"],
    "Video Editing": [],
    "Canva": []
}


# =====================================================
# 4. UNIVERSAL CAREER DATABASE
# =====================================================

JOB_ROLES = {
    "Software Developer": [
        "Python", "Java", "JavaScript", "SQL", "Git",
        "Data Structures", "Algorithms", "Problem Solving"
    ],
    "Web Developer": [
        "HTML", "CSS", "JavaScript", "React", "Node.js", "Git"
    ],
    "Data Analyst": [
        "Python", "Excel", "SQL", "Power BI", "Pandas",
        "Data Analysis", "Statistics", "Data Visualization"
    ],
    "Data Scientist": [
        "Python", "Pandas", "NumPy", "Statistics",
        "Machine Learning", "Data Science", "SQL"
    ],
    "Machine Learning Engineer": [
        "Python", "Machine Learning", "Deep Learning",
        "Statistics", "NumPy", "Pandas", "Algorithms"
    ],
    "AI Developer": [
        "Python", "Artificial Intelligence", "Machine Learning",
        "Deep Learning", "NLP", "Computer Vision"
    ],
    "Database Administrator": [
        "SQL", "MySQL", "PostgreSQL", "MongoDB", "Linux"
    ],
    "Cybersecurity Analyst": [
        "Cybersecurity", "Networking", "Linux", "Python"
    ],
    "Registered Nurse": [
        "Patient Care", "Nursing Care", "Clinical Assessment",
        "CPR", "BLS", "Medication Administration",
        "Vital Signs Monitoring", "Infection Control"
    ],
    "Doctor / Medical Officer": [
        "Clinical Assessment", "Patient Care",
        "Medical Terminology", "Emergency Care",
        "Clinical Documentation", "Research"
    ],
    "Pharmacist": [
        "Pharmacology", "Medication Administration",
        "Patient Care", "Medical Terminology"
    ],
    "Medical Laboratory Technician": [
        "Laboratory Testing", "Phlebotomy",
        "Medical Terminology", "Quality Control"
    ],
    "Teacher": [
        "Teaching", "Lesson Planning", "Classroom Management",
        "Communication", "Student Assessment"
    ],
    "Tutor": [
        "Teaching", "Tutoring", "Communication", "Research"
    ],
    "Construction Worker": [
        "Construction", "Material Handling",
        "Physical Stamina", "Site Safety"
    ],
    "Electrician": [
        "Electrical Work", "Maintenance",
        "Site Safety", "Problem Solving"
    ],
    "Plumber": [
        "Plumbing", "Maintenance", "Material Handling"
    ],
    "Carpenter": [
        "Carpentry", "Blueprint Reading", "Maintenance"
    ],
    "Welder": [
        "Welding", "Site Safety", "Quality Control"
    ],
    "Accountant": [
        "Accounting", "Excel", "Tally", "GST",
        "Financial Reporting", "Bookkeeping", "Taxation"
    ],
    "Financial Analyst": [
        "Financial Analysis", "Excel", "Statistics", "Budgeting"
    ],
    "Digital Marketing Executive": [
        "Digital Marketing", "SEO", "SEM",
        "Social Media Marketing", "Google Analytics"
    ],
    "Sales Executive": [
        "Sales", "Communication", "Negotiation",
        "Lead Generation", "Customer Service"
    ],
    "Customer Support Executive": [
        "Customer Service", "Communication",
        "Problem Solving", "Documentation"
    ],
    "Data Entry Operator": [
        "Data Entry", "Typing", "Excel",
        "Documentation", "Attention to Detail"
    ],
    "Administrative Assistant": [
        "Administration", "Microsoft Word", "PowerPoint",
        "Excel", "Scheduling", "Communication"
    ],
    "Graphic Designer": [
        "Graphic Design", "Canva", "Photoshop", "Illustrator"
    ],
    "UI/UX Designer": [
        "UI Design", "UX Design", "Figma", "Graphic Design"
    ],
    "Video Editor": [
        "Video Editing", "Graphic Design", "Photoshop"
    ]
}


# =====================================================
# 5. INDUSTRY CATEGORIES
# =====================================================

JOB_CATEGORIES = {
    "All Industries": list(JOB_ROLES.keys()),
    "IT & Software": [
        "Software Developer", "Web Developer",
        "Database Administrator", "Cybersecurity Analyst"
    ],
    "Data Science & Analytics": [
        "Data Analyst", "Data Scientist",
        "Machine Learning Engineer", "AI Developer"
    ],
    "Healthcare": [
        "Registered Nurse", "Doctor / Medical Officer",
        "Pharmacist", "Medical Laboratory Technician"
    ],
    "Education": ["Teacher", "Tutor"],
    "Construction & Labour": [
        "Construction Worker", "Electrician",
        "Plumber", "Carpenter", "Welder"
    ],
    "Finance & Accounting": ["Accountant", "Financial Analyst"],
    "Marketing & Sales": [
        "Digital Marketing Executive", "Sales Executive"
    ],
    "Customer Support & Administration": [
        "Customer Support Executive",
        "Data Entry Operator", "Administrative Assistant"
    ],
    "Design & Creative": [
        "Graphic Designer", "UI/UX Designer", "Video Editor"
    ]
}


# =====================================================
# 6. LEARNING SUGGESTIONS
# =====================================================

LEARNING_SUGGESTIONS = {
    "SQL": "Learn queries, joins, grouping and database management.",
    "Data Visualization": "Learn charts, graphs and visual storytelling.",
    "Statistics": "Study probability, descriptive statistics and hypothesis testing.",
    "Python": "Practice Python, functions, OOP and data structures.",
    "Excel": "Learn formulas, pivot tables and lookup functions.",
    "Power BI": "Learn Power Query, DAX and dashboard development.",
    "Machine Learning": "Study supervised and unsupervised learning.",
    "Git": "Learn repositories, commits, branching and version control.",
    "Java": "Practice object-oriented programming and Java fundamentals.",
    "Communication": "Improve professional communication and presentations.",
    "Patient Care": "Develop patient assistance and clinical care knowledge.",
    "CPR": "Complete recognised CPR training.",
    "First Aid": "Learn emergency response through certified training.",
    "Teaching": "Develop lesson planning and classroom management.",
    "Digital Marketing": "Learn SEO and social media marketing.",
    "Accounting": "Practice financial statements and bookkeeping.",
    "Customer Service": "Improve listening and complaint handling.",
    "Data Entry": "Practice typing accuracy and spreadsheet handling.",
    "Construction": "Learn construction safety and practical trade skills."
}


# =====================================================
# 7. PDF EXTRACTION
# =====================================================

def extract_text_from_pdf(uploaded_file):
    try:
        reader = PdfReader(uploaded_file)

        if reader.is_encrypted:
            return None, "Password-protected PDF is not supported."

        pages = []

        for page in reader.pages:
            text = page.extract_text()
            if text:
                pages.append(text)

        result = re.sub(
            r"\s+", " ", " ".join(pages)
        ).strip()

        if not result:
            return None, "No readable text found in PDF."

        return result, None

    except Exception as error:
        return None, str(error)


# =====================================================
# 8. SKILL EXTRACTION
# =====================================================

def extract_skills(text):

    if not text:
        return []

    text = text.lower()
    found = []

    for skill, aliases in SKILL_ALIASES.items():

        terms = [skill.lower()] + aliases

        for term in terms:

            pattern = (
                r"(?<![a-z0-9])"
                + re.escape(term)
                + r"(?![a-z0-9])"
            )

            if re.search(pattern, text):
                found.append(skill)
                break

    return sorted(set(found))


# =====================================================
# 9. INDUSTRY DETECTION
# =====================================================

def detect_industries(skills):

    detected = []

    for category, roles in JOB_CATEGORIES.items():

        if category == "All Industries":
            continue

        category_skills = set()

        for role in roles:
            category_skills.update(JOB_ROLES[role])

        if set(skills).intersection(category_skills):
            detected.append(category)

    return detected


# =====================================================
# 10. TEXT SIMILARITY
# =====================================================

def calculate_text_similarity(resume, job):

    if not resume or not job:
        return 0.0

    try:
        vectorizer = TfidfVectorizer(
            stop_words="english",
            ngram_range=(1, 2),
            sublinear_tf=True,
            max_features=5000
        )

        matrix = vectorizer.fit_transform([resume, job])

        score = cosine_similarity(
            matrix[0:1], matrix[1:2]
        )[0][0]

        return round(float(score) * 100, 2)

    except ValueError:
        return 0.0


# =====================================================
# 11. JOB MATCHING
# =====================================================

def calculate_match(resume, job):

    resume_skills = extract_skills(resume)
    job_skills = extract_skills(job)

    matched = sorted(
        set(resume_skills) & set(job_skills)
    )

    missing = sorted(
        set(job_skills) - set(resume_skills)
    )

    coverage = (
        len(matched) / len(job_skills) * 100
        if job_skills else 0
    )

    similarity = calculate_text_similarity(resume, job)

    score = (
        0.80 * coverage + 0.20 * similarity
        if job_skills else similarity
    )

    return {
        "resume_skills": resume_skills,
        "job_skills": job_skills,
        "matched_skills": matched,
        "missing_skills": missing,
        "skill_coverage": round(coverage, 2),
        "text_similarity": similarity,
        "match_score": round(min(100, max(0, score)), 2)
    }


# =====================================================
# 12. CAREER RECOMMENDATIONS
# =====================================================

def recommend_jobs(resume_skills, category="All Industries"):

    available = JOB_CATEGORIES.get(
        category, list(JOB_ROLES.keys())
    )

    resume_set = set(resume_skills)
    recommendations = []

    for role in available:

        required = set(JOB_ROLES[role])

        matched = sorted(required & resume_set)
        missing = sorted(required - resume_set)

        coverage = (
            len(matched) / len(required) * 100
            if required else 0
        )

        recommendations.append({
            "role": role,
            "coverage": round(coverage, 2),
            "matched": matched,
            "missing": missing
        })

    return sorted(
        recommendations,
        key=lambda x: x["coverage"],
        reverse=True
    )


# =====================================================
# 13. LEARNING SUGGESTIONS
# =====================================================

def generate_learning_suggestions(missing):

    return [
        {
            "skill": skill,
            "suggestion": LEARNING_SUGGESTIONS.get(
                skill,
                f"Learn the fundamentals of {skill} and practise it."
            )
        }
        for skill in missing
    ]


# =====================================================
# 14. PDF REPORT
# =====================================================

def generate_pdf_report(
    file_name, result, recommendations, learning
):

    buffer = io.BytesIO()

    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=45,
        leftMargin=45
    )

    styles = getSampleStyleSheet()

    styles.add(ParagraphStyle(
        name="ReportTitle",
        parent=styles["Title"],
        fontSize=23,
        textColor=colors.HexColor("#312E81"),
        alignment=1
    ))

    styles.add(ParagraphStyle(
        name="SectionTitle",
        parent=styles["Heading2"],
        textColor=colors.HexColor("#4338CA"),
        spaceBefore=15
    ))

    def p(text, style="Normal"):
        return Paragraph(html.escape(str(text)), styles[style])

    story = [
        p("HireSense AI", "ReportTitle"),
        p("Resume Screening & Job Matching Report"),
        Spacer(1, 15),
        p("Resume: " + file_name),
        p("Date: " + datetime.now().strftime("%d %B %Y")),
        p("Job Matching Overview", "SectionTitle")
    ]

    data = [
        ["Metric", "Result"],
        ["Overall Match Score", f"{result['match_score']}%"],
        ["Skill Coverage", f"{result['skill_coverage']}%"],
        ["Text Similarity", f"{result['text_similarity']}%"],
        ["Matched Skills", len(result["matched_skills"])],
        ["Missing Skills", len(result["missing_skills"])]
    ]

    table = Table(data, colWidths=[260, 180])

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0),
         colors.HexColor("#312E81")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5,
         colors.HexColor("#CBD5E1")),
        ("PADDING", (0, 0), (-1, -1), 9)
    ]))

    story.append(table)

    sections = [
        ("Resume Skills", result["resume_skills"]),
        ("Job Required Skills", result["job_skills"]),
        ("Matched Skills", result["matched_skills"]),
        ("Missing Skills", result["missing_skills"])
    ]

    for heading, values in sections:
        story.append(p(heading, "SectionTitle"))
        story.append(p(", ".join(values) if values else "None identified."))

    story.append(p("Career Recommendations", "SectionTitle"))

    for item in recommendations[:10]:
        story.append(p(
            f"{item['role']} - {item['coverage']}% coverage"
        ))
        story.append(p(
            "Matching: " + ", ".join(item["matched"])
        ))

    story.append(p("Learning Suggestions", "SectionTitle"))

    for item in learning:
        story.append(p(
            item["skill"] + ": " + item["suggestion"]
        ))

    story.append(Spacer(1, 15))

    story.append(p(
        "Disclaimer: Results are based on automated skill "
        "extraction and text similarity. Recommendations do not "
        "guarantee employment or verify professional licences. "
        "Regulated occupations require independent qualification "
        "and licence verification."
    ))

    doc.build(story)
    buffer.seek(0)

    return buffer


# =====================================================
# 15. DISPLAY HELPERS
# =====================================================

def display_skill_tags(skills, tag_class="skill-tag"):

    if not skills:
        st.info("No skills identified.")
        return

    tags = "".join(
        f'<span class="{tag_class}">{html.escape(skill)}</span>'
        for skill in skills
    )

    st.markdown(tags, unsafe_allow_html=True)


def metric_card(label, value):

    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">{html.escape(str(label))}</div>
            <div class="metric-value">{html.escape(str(value))}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


# =====================================================
# 16. SESSION STATE
# =====================================================

defaults = {
    "analysis": None,
    "recommendations": [],
    "learning": [],
    "resume_text": "",
    "resume_name": "",
    "job_text": "",
    "selected_category": "All Industries"
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# =====================================================
# 17. SIDEBAR
# =====================================================

with st.sidebar:

    st.markdown(
        "<h2 style='color:#C4B5FD;'>🎯 HireSense AI</h2>",
        unsafe_allow_html=True
    )

    st.caption("Resume Intelligence Platform")

    st.divider()

    page = st.radio(
        "Navigation",
        [
            "Dashboard",
            "Resume Analysis",
            "Job Matching",
            "Career Recommendations",
            "Learning Suggestions"
        ]
    )

    st.divider()

    st.markdown("### Supported Industries")

    for category in list(JOB_CATEGORIES.keys())[1:]:
        st.caption("• " + category)

    st.divider()

    st.caption("HireSense AI | Version 3.0")


# =====================================================
# 18. MAIN HEADER
# =====================================================

st.markdown(
    '<div class="main-title">HireSense AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Intelligent Resume Screening, Job Matching & Career Insights'
    '</div>',
    unsafe_allow_html=True
)


# =====================================================
# 19. DASHBOARD
# =====================================================

if page == "Dashboard":

    st.markdown(
        '<div class="section-title">Welcome to your dashboard</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Analyse your resume, identify your strengths and "
        "discover career opportunities across industries."
    )

    c1, c2, c3 = st.columns(3)

    with c1:
        metric_card("Career Roles", len(JOB_ROLES))

    with c2:
        metric_card("Industry Categories", len(JOB_CATEGORIES) - 1)

    with c3:
        metric_card("Recognised Skills", len(SKILL_ALIASES))

    st.markdown("### How HireSense AI Works")

    steps = [
        ("01", "Upload Resume", "Upload your PDF resume."),
        ("02", "Skill Extraction", "Identify your professional skills."),
        ("03", "Job Matching", "Compare skills against job descriptions."),
        ("04", "Career Recommendations", "Discover potential career paths."),
        ("05", "Learning Suggestions", "Find skills to improve.")
    ]

    for number, title, description in steps:

        with st.container(border=True):
            st.markdown(f"**{number} | {title}**")
            st.caption(description)

    if st.session_state.analysis:
        st.success("Your previous analysis is available.")


# =====================================================
# 20. RESUME ANALYSIS AND JOB MATCHING
# =====================================================

elif page in ["Resume Analysis", "Job Matching"]:

    st.markdown(
        '<div class="section-title">Resume & Job Analysis</div>',
        unsafe_allow_html=True
    )

    uploaded = st.file_uploader(
        "Upload your resume (PDF only)",
        type=["pdf"]
    )

    if uploaded is not None:

        if uploaded.name != st.session_state.resume_name:

            text, error = extract_text_from_pdf(uploaded)

            if error:
                st.error(error)
            else:
                st.session_state.resume_text = text
                st.session_state.resume_name = uploaded.name
                st.session_state.analysis = None
                st.success("Resume uploaded successfully!")

        else:
            st.success("Resume loaded: " + uploaded.name)

    if st.session_state.resume_text:

        with st.expander("Preview extracted resume text"):
            st.write(st.session_state.resume_text[:5000])

        st.markdown("### Job Description")

        job = st.text_area(
            "Paste the job description",
            value=st.session_state.job_text,
            height=220,
            placeholder="Enter the complete job description here..."
        )

        category = st.selectbox(
            "Industry for career recommendations",
            list(JOB_CATEGORIES.keys())
        )

        if st.button(
            "Analyze Resume",
            type="primary",
            use_container_width=True
        ):

            if not job.strip():
                st.warning("Please enter a job description.")

            else:

                with st.spinner("Analysing resume..."):

                    result = calculate_match(
                        st.session_state.resume_text,
                        job
                    )

                    recommendations = recommend_jobs(
                        result["resume_skills"],
                        category
                    )

                    learning = generate_learning_suggestions(
                        result["missing_skills"]
                    )

                    st.session_state.analysis = result
                    st.session_state.recommendations = recommendations
                    st.session_state.learning = learning
                    st.session_state.job_text = job
                    st.session_state.selected_category = category

                st.success("Analysis completed successfully!")

    elif uploaded is None:
        st.info("Upload your PDF resume to begin.")

    if st.session_state.analysis:

        result = st.session_state.analysis

        st.divider()

        st.markdown("### Analysis Overview")

        c1, c2, c3 = st.columns(3)

        with c1:
            metric_card("Match Score", f"{result['match_score']}%")

        with c2:
            metric_card("Matched Skills", len(result["matched_skills"]))

        with c3:
            metric_card("Missing Skills", len(result["missing_skills"]))

        st.markdown("### Job Match Score")

        st.progress(result["match_score"] / 100)

        st.caption(
            f"Skill coverage: {result['skill_coverage']}% | "
            f"Text similarity: {result['text_similarity']}%"
        )

        st.markdown("### Skills in Your Resume")
        display_skill_tags(result["resume_skills"])

        st.markdown("### Matched Skills")
        display_skill_tags(result["matched_skills"], "success-tag")

        st.markdown("### Missing Skills")
        display_skill_tags(result["missing_skills"], "missing-tag")

        if not result["job_skills"]:
            st.warning(
                "No recognised skills were detected in the job "
                "description. Text similarity is being used alone."
            )


# =====================================================
# 21. CAREER RECOMMENDATIONS
# =====================================================

elif page == "Career Recommendations":

    st.markdown(
        '<div class="section-title">Recommended Career Paths</div>',
        unsafe_allow_html=True
    )

    if not st.session_state.analysis:

        st.info("Analyse your resume first.")

    else:

        category = st.selectbox(
            "Choose an industry",
            list(JOB_CATEGORIES.keys())
        )

        recommendations = recommend_jobs(
            st.session_state.analysis["resume_skills"],
            category
        )

        for index, item in enumerate(recommendations[:10], 1):

            with st.container(border=True):

                st.markdown(f"### {index}. {item['role']}")

                st.write(
                    f"Role Skill Coverage: {item['coverage']}%"
                )

                st.progress(item["coverage"] / 100)

                st.markdown("**Matching Skills**")
                display_skill_tags(item["matched"], "success-tag")

                if item["missing"]:
                    st.markdown("**Skills to Improve**")
                    display_skill_tags(item["missing"], "missing-tag")

        st.caption(
            "Recommendations are based on predefined skill mappings "
            "and do not guarantee employment or professional eligibility."
        )


# =====================================================
# 22. LEARNING SUGGESTIONS
# =====================================================

elif page == "Learning Suggestions":

    st.markdown(
        '<div class="section-title">Skill Improvement Suggestions</div>',
        unsafe_allow_html=True
    )

    if not st.session_state.analysis:

        st.info("Analyse your resume first.")

    else:

        learning = generate_learning_suggestions(
            st.session_state.analysis["missing_skills"]
        )

        if not learning:
            st.success("No missing recognised skills identified.")

        for item in learning:

            with st.container(border=True):

                st.markdown(f"### Learn {item['skill']}")
                st.write(item["suggestion"])


# =====================================================
# 23. PDF DOWNLOAD
# =====================================================

if st.session_state.analysis:

    st.divider()

    st.markdown(
        '<div class="section-title">Download Your Analysis Report</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Download a PDF containing your complete resume analysis, "
        "matching results, career recommendations and learning suggestions."
    )

    report = generate_pdf_report(
        st.session_state.resume_name,
        st.session_state.analysis,
        st.session_state.recommendations,
        st.session_state.learning
    )

    st.download_button(
        "Download Analysis Report (PDF)",
        data=report.getvalue(),
        file_name="HireSense_AI_Analysis_Report.pdf",
        mime="application/pdf",
        use_container_width=True
    )


# =====================================================
# 24. FOOTER
# =====================================================

st.divider()

st.markdown(
    """
    <div class="footer">
        <strong style="color:#C4B5FD;">HireSense AI</strong><br>
        AI Resume Screening & Job Matching System<br>
        Developed using Python, Streamlit and Machine Learning.
    </div>
    """,
    unsafe_allow_html=True
)
