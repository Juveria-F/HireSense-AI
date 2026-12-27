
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



SKILL_ALIASES = {'Python': ['python programming'], 'Java': ['java programming', 'core java'], 'C': ['c programming', 'c language'], 'C++': ['cpp'], 'C#': ['c sharp'], 'JavaScript': ['javascript', 'js'], 'TypeScript': ['typescript'], 'HTML': ['html5'], 'CSS': ['css3'], 'React': ['reactjs', 'react.js'], 'Node.js': ['nodejs'], 'SQL': ['structured query language'], 'MySQL': [], 'PostgreSQL': ['postgres'], 'MongoDB': [], 'Git': ['version control'], 'GitHub': [], 'REST API': ['restful api', 'restful services'], 'Linux': [], 'Docker': [], 'Kubernetes': [], 'AWS': ['amazon web services'], 'Azure': ['microsoft azure'], 'Cybersecurity': ['cyber security'], 'Networking': ['computer networking'], 'Data Structures': ['data structure'], 'Algorithms': ['algorithm'], 'Problem Solving': ['analytical problem solving'], 'OOP': ['oops', 'object oriented programming'], 'Software Testing': ['manual testing'], 'Machine Learning': ['ml'], 'Deep Learning': [], 'Artificial Intelligence': ['ai'], 'NLP': ['natural language processing'], 'Computer Vision': [], 'Excel': ['microsoft excel', 'ms excel'], 'Power BI': ['powerbi'], 'Tableau': [], 'Pandas': [], 'NumPy': [], 'Matplotlib': [], 'Seaborn': [], 'Data Analysis': ['data analytics'], 'Data Visualization': ['data visualisation'], 'Statistics': ['statistical analysis'], 'Probability': [], 'EDA': ['exploratory data analysis'], 'Data Cleaning': ['data cleansing'], 'Data Mining': [], 'Data Science': [], 'Big Data': [], 'ETL': ['extract transform load'], 'Business Intelligence': ['bi'], 'Dashboard Development': ['dashboard creation'], 'Patient Care': ['patient assistance'], 'Clinical Assessment': ['patient assessment'], 'First Aid': [], 'CPR': ['cardiopulmonary resuscitation'], 'BLS': ['basic life support'], 'ACLS': ['advanced cardiac life support'], 'Medication Administration': ['administering medication'], 'Wound Care': ['wound dressing'], 'Vital Signs Monitoring': ['vital signs'], 'Patient Monitoring': [], 'Nursing Care': [], 'Emergency Care': [], 'Medical Records': ['electronic medical records'], 'Infection Control': [], 'Phlebotomy': ['blood collection'], 'Medical Terminology': [], 'Diagnostic Imaging': [], 'Laboratory Testing': ['lab testing'], 'Pharmacology': [], 'Clinical Documentation': [], 'Teaching': ['classroom teaching'], 'Lesson Planning': ['lesson preparation'], 'Classroom Management': [], 'Curriculum Development': [], 'Student Assessment': ['student evaluation'], 'Educational Technology': ['edtech'], 'Tutoring': ['academic tutoring'], 'Communication': ['communication skills'], 'Public Speaking': [], 'Research': ['academic research'], 'Construction': ['construction work'], 'Masonry': ['bricklaying'], 'Carpentry': ['woodworking'], 'Plumbing': ['plumber'], 'Electrical Work': ['electrician skills'], 'Welding': [], 'Painting': ['wall painting'], 'Equipment Operation': ['operating machinery'], 'Heavy Machinery': ['heavy equipment'], 'Site Safety': ['construction safety'], 'Material Handling': [], 'Blueprint Reading': ['technical drawings'], 'Maintenance': ['equipment maintenance'], 'Physical Stamina': ['physical fitness'], 'Quality Control': ['quality inspection'], 'Accounting': [], 'Bookkeeping': [], 'Financial Analysis': [], 'Financial Reporting': [], 'Taxation': ['tax preparation'], 'Auditing': ['audit'], 'Payroll': ['payroll management'], 'Budgeting': ['budget management'], 'Tally': ['tally prime'], 'GST': ['goods and services tax'], 'Accounts Payable': [], 'Accounts Receivable': [], 'Digital Marketing': [], 'SEO': ['search engine optimization', 'search engine optimisation'], 'SEM': ['search engine marketing'], 'Social Media Marketing': [], 'Content Writing': ['content creation'], 'Copywriting': [], 'Email Marketing': [], 'Google Analytics': ['ga4'], 'Market Research': [], 'Sales': ['sales management'], 'Lead Generation': [], 'CRM': ['customer relationship management'], 'Negotiation': ['negotiation skills'], 'Customer Service': ['customer support'], 'Data Entry': ['data typing'], 'Typing': ['fast typing'], 'Documentation': ['document management'], 'Microsoft Word': ['ms word'], 'PowerPoint': ['microsoft powerpoint'], 'Scheduling': ['appointment scheduling'], 'Administration': ['administrative support'], 'Time Management': [], 'Teamwork': ['team collaboration'], 'Leadership': ['team leadership'], 'Organization': ['organisational skills', 'organization skills'], 'Attention to Detail': ['detail oriented'], 'Graphic Design': [], 'UI Design': ['user interface design'], 'UX Design': ['user experience design'], 'Figma': [], 'Photoshop': ['adobe photoshop'], 'Illustrator': ['adobe illustrator'], 'Video Editing': [], 'Canva': []}


JOB_ROLES = {'Software Developer': ['Python', 'Java', 'JavaScript', 'SQL', 'Git', 'Data Structures', 'Algorithms', 'Problem Solving'], 'Web Developer': ['HTML', 'CSS', 'JavaScript', 'React', 'Node.js', 'Git'], 'Data Analyst': ['Python', 'Excel', 'SQL', 'Power BI', 'Pandas', 'Data Analysis', 'Statistics', 'Data Visualization'], 'Data Scientist': ['Python', 'Pandas', 'NumPy', 'Statistics', 'Machine Learning', 'Data Science', 'SQL'], 'Machine Learning Engineer': ['Python', 'Machine Learning', 'Deep Learning', 'Statistics', 'NumPy', 'Pandas', 'Algorithms'], 'AI Developer': ['Python', 'Artificial Intelligence', 'Machine Learning', 'Deep Learning', 'NLP', 'Computer Vision'], 'Database Administrator': ['SQL', 'MySQL', 'PostgreSQL', 'MongoDB', 'Linux'], 'Cybersecurity Analyst': ['Cybersecurity', 'Networking', 'Linux', 'Python'], 'Registered Nurse': ['Patient Care', 'Nursing Care', 'Clinical Assessment', 'CPR', 'BLS', 'Medication Administration', 'Vital Signs Monitoring', 'Infection Control'], 'Doctor / Medical Officer': ['Clinical Assessment', 'Patient Care', 'Medical Terminology', 'Emergency Care', 'Clinical Documentation', 'Research'], 'Pharmacist': ['Pharmacology', 'Medication Administration', 'Patient Care', 'Medical Terminology'], 'Medical Laboratory Technician': ['Laboratory Testing', 'Phlebotomy', 'Medical Terminology', 'Quality Control'], 'Teacher': ['Teaching', 'Lesson Planning', 'Classroom Management', 'Communication', 'Student Assessment'], 'Tutor': ['Teaching', 'Tutoring', 'Communication', 'Research'], 'Construction Worker': ['Construction', 'Material Handling', 'Physical Stamina', 'Site Safety'], 'Electrician': ['Electrical Work', 'Maintenance', 'Site Safety', 'Problem Solving'], 'Plumber': ['Plumbing', 'Maintenance', 'Material Handling'], 'Carpenter': ['Carpentry', 'Blueprint Reading', 'Maintenance'], 'Welder': ['Welding', 'Site Safety', 'Quality Control'], 'Accountant': ['Accounting', 'Excel', 'Tally', 'GST', 'Financial Reporting', 'Bookkeeping', 'Taxation'], 'Financial Analyst': ['Financial Analysis', 'Excel', 'Statistics', 'Budgeting'], 'Digital Marketing Executive': ['Digital Marketing', 'SEO', 'SEM', 'Social Media Marketing', 'Google Analytics'], 'Sales Executive': ['Sales', 'Communication', 'Negotiation', 'Lead Generation', 'Customer Service'], 'Customer Support Executive': ['Customer Service', 'Communication', 'Problem Solving', 'Documentation'], 'Data Entry Operator': ['Data Entry', 'Typing', 'Excel', 'Documentation', 'Attention to Detail'], 'Administrative Assistant': ['Administration', 'Microsoft Word', 'PowerPoint', 'Excel', 'Scheduling', 'Communication'], 'Graphic Designer': ['Graphic Design', 'Canva', 'Photoshop', 'Illustrator'], 'UI/UX Designer': ['UI Design', 'UX Design', 'Figma', 'Graphic Design'], 'Video Editor': ['Video Editing', 'Graphic Design', 'Photoshop']}


JOB_CATEGORIES = {'All Industries': list(JOB_ROLES.keys()), 'IT & Software': ['Software Developer', 'Web Developer', 'Database Administrator', 'Cybersecurity Analyst'], 'Data Science & Analytics': ['Data Analyst', 'Data Scientist', 'Machine Learning Engineer', 'AI Developer'], 'Healthcare': ['Registered Nurse', 'Doctor / Medical Officer', 'Pharmacist', 'Medical Laboratory Technician'], 'Education': ['Teacher', 'Tutor'], 'Construction & Labour': ['Construction Worker', 'Electrician', 'Plumber', 'Carpenter', 'Welder'], 'Finance & Accounting': ['Accountant', 'Financial Analyst'], 'Marketing & Sales': ['Digital Marketing Executive', 'Sales Executive'], 'Customer Support & Administration': ['Customer Support Executive', 'Data Entry Operator', 'Administrative Assistant'], 'Design & Creative': ['Graphic Designer', 'UI/UX Designer', 'Video Editor']}


LEARNING_SUGGESTIONS = {'SQL': 'Learn queries, joins, grouping and database management.', 'Data Visualization': 'Learn charts, graphs and visual storytelling.', 'Statistics': 'Study probability, descriptive statistics and hypothesis testing.', 'Python': 'Practice Python, functions, OOP and data structures.', 'Excel': 'Learn formulas, pivot tables and lookup functions.', 'Power BI': 'Learn Power Query, DAX and dashboard development.', 'Machine Learning': 'Study supervised and unsupervised learning.', 'Git': 'Learn repositories, commits, branching and version control.', 'Java': 'Practice object-oriented programming and Java fundamentals.', 'Communication': 'Improve professional communication and presentations.', 'Patient Care': 'Develop patient assistance and clinical care knowledge.', 'CPR': 'Complete recognised CPR training.', 'First Aid': 'Learn emergency response through certified training.', 'Teaching': 'Develop lesson planning and classroom management.', 'Digital Marketing': 'Learn SEO and social media marketing.', 'Accounting': 'Practice financial statements and bookkeeping.', 'Customer Service': 'Improve listening and complaint handling.', 'Data Entry': 'Practice typing accuracy and spreadsheet handling.', 'Construction': 'Learn construction safety and practical trade skills.'}


def extract_text_from_pdf(uploaded_file):
    try:
        reader = PdfReader(uploaded_file)
        if reader.is_encrypted:
            return (None, 'Password-protected PDF is not supported.')
        pages = []
        for page in reader.pages:
            text = page.extract_text()
            if text:
                pages.append(text)
        result = re.sub('\\s+', ' ', ' '.join(pages)).strip()
        if not result:
            return (None, 'No readable text found in PDF.')
        return (result, None)
    except Exception as error:
        return (None, str(error))


def extract_skills(text):
    if not text:
        return []
    text = text.lower()
    found = []
    for skill, aliases in SKILL_ALIASES.items():
        terms = [skill.lower()] + aliases
        for term in terms:
            pattern = '(?<![a-z0-9])' + re.escape(term) + '(?![a-z0-9])'
            if re.search(pattern, text):
                found.append(skill)
                break
    return sorted(set(found))


def detect_industries(skills):
    detected = []
    for category, roles in JOB_CATEGORIES.items():
        if category == 'All Industries':
            continue
        category_skills = set()
        for role in roles:
            category_skills.update(JOB_ROLES[role])
        if set(skills).intersection(category_skills):
            detected.append(category)
    return detected


def calculate_text_similarity(resume, job):
    if not resume or not job:
        return 0.0
    try:
        vectorizer = TfidfVectorizer(stop_words='english', ngram_range=(1, 2), sublinear_tf=True, max_features=5000)
        matrix = vectorizer.fit_transform([resume, job])
        score = cosine_similarity(matrix[0:1], matrix[1:2])[0][0]
        return round(float(score) * 100, 2)
    except ValueError:
        return 0.0


def calculate_match(resume, job):
    resume_skills = extract_skills(resume)
    job_skills = extract_skills(job)
    matched = sorted(set(resume_skills) & set(job_skills))
    missing = sorted(set(job_skills) - set(resume_skills))
    coverage = len(matched) / len(job_skills) * 100 if job_skills else 0
    similarity = calculate_text_similarity(resume, job)
    score = 0.8 * coverage + 0.2 * similarity if job_skills else similarity
    return {'resume_skills': resume_skills, 'job_skills': job_skills, 'matched_skills': matched, 'missing_skills': missing, 'skill_coverage': round(coverage, 2), 'text_similarity': similarity, 'match_score': round(min(100, max(0, score)), 2)}


def recommend_jobs(resume_skills, category='All Industries'):
    available = JOB_CATEGORIES.get(category, list(JOB_ROLES.keys()))
    resume_set = set(resume_skills)
    recommendations = []
    for role in available:
        required = set(JOB_ROLES[role])
        matched = sorted(required & resume_set)
        missing = sorted(required - resume_set)
        coverage = len(matched) / len(required) * 100 if required else 0
        recommendations.append({'role': role, 'coverage': round(coverage, 2), 'matched': matched, 'missing': missing})
    return sorted(recommendations, key=lambda x: x['coverage'], reverse=True)


def generate_learning_suggestions(missing):
    return [{'skill': skill, 'suggestion': LEARNING_SUGGESTIONS.get(skill, f'Learn the fundamentals of {skill} and practise it.')} for skill in missing]


def generate_pdf_report(file_name, result, recommendations, learning):
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4, rightMargin=45, leftMargin=45)
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(name='ReportTitle', parent=styles['Title'], fontSize=23, textColor=colors.HexColor('#312E81'), alignment=1))
    styles.add(ParagraphStyle(name='SectionTitle', parent=styles['Heading2'], textColor=colors.HexColor('#4338CA'), spaceBefore=15))

    def p(text, style='Normal'):
        return Paragraph(html.escape(str(text)), styles[style])
    story = [p('HireSense AI', 'ReportTitle'), p('Resume Screening & Job Matching Report'), Spacer(1, 15), p('Resume: ' + file_name), p('Date: ' + datetime.now().strftime('%d %B %Y')), p('Job Matching Overview', 'SectionTitle')]
    data = [['Metric', 'Result'], ['Overall Match Score', f"{result['match_score']}%"], ['Skill Coverage', f"{result['skill_coverage']}%"], ['Text Similarity', f"{result['text_similarity']}%"], ['Matched Skills', len(result['matched_skills'])], ['Missing Skills', len(result['missing_skills'])]]
    table = Table(data, colWidths=[260, 180])
    table.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#312E81')), ('TEXTCOLOR', (0, 0), (-1, 0), colors.white), ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#CBD5E1')), ('PADDING', (0, 0), (-1, -1), 9)]))
    story.append(table)
    sections = [('Resume Skills', result['resume_skills']), ('Job Required Skills', result['job_skills']), ('Matched Skills', result['matched_skills']), ('Missing Skills', result['missing_skills'])]
    for heading, values in sections:
        story.append(p(heading, 'SectionTitle'))
        story.append(p(', '.join(values) if values else 'None identified.'))
    story.append(p('Career Recommendations', 'SectionTitle'))
    for item in recommendations[:10]:
        story.append(p(f"{item['role']} - {item['coverage']}% coverage"))
        story.append(p('Matching: ' + ', '.join(item['matched'])))
    story.append(p('Learning Suggestions', 'SectionTitle'))
    for item in learning:
        story.append(p(item['skill'] + ': ' + item['suggestion']))
    story.append(Spacer(1, 15))
    story.append(p('Disclaimer: Results are based on automated skill extraction and text similarity. Recommendations do not guarantee employment or verify professional licences. Regulated occupations require independent qualification and licence verification.'))
    doc.build(story)
    buffer.seek(0)
    return buffer
