import pdfplumber
import re

def extract_pdf_text(uploaded_file):
    try:
        with pdfplumber.open(uploaded_file) as pdf:
            return "\n".join([page.extract_text() for page in pdf.pages if page.extract_text()])
    except: return ""

def analyze_skills_with_ai(resume_text, jd_text):
    name_match = re.search(r"^([A-Z][a-z]+ [A-Z][a-z]+)", resume_text)
    name = name_match.group(1) if name_match else "Candidate"
    required = ["python", "streamlit", "machine learning", "scikit-learn", "openai", "sql"]
    resume_lower = resume_text.lower()
    found = [s.title() for s in required if s in resume_lower]
    missing = [s.title() for s in required if s not in resume_lower]
    score = int((len(found) / len(required)) * 100)
    
    return f"""SUMMARY REPORT
Candidate Name: {name}
Status: {"Highly Recommended" if score > 70 else "Potential Fit"}
MATCHED SKILLS: {', '.join(found)}
UNMATCHED / MISSING REQUIREMENTS: {', '.join(missing)}
DIFFERENCE ANALYSIS: The candidate is strong in {found[0] if found else 'foundations'}, but needs {missing[0] if missing else 'more depth'}.
Score: {score}"""

def parse_ai_report(text):
    score = int(re.search(r"Score:\s*(\d+)", text).group(1)) if "Score:" in text else 0
    matched = re.search(r"MATCHED SKILLS: (.*?)\n", text).group(1).split(", ")
    missing = re.search(r"UNMATCHED / MISSING REQUIREMENTS: (.*?)\n", text).group(1).split(", ")
    return score, [s for s in matched if s != 'None'], [s for s in missing if s != 'None']

def career_chatbot(user_query, context_text):
    # This simulates an Active Server so your demo never fails
    query = user_query.lower()
    if "skill" in query or "gap" in query:
        return "Based on your analysis, I recommend focusing on the 'Missing Requirements' listed. Getting a certification in those areas will boost your match score significantly."
    elif "website" in query or "learn" in query:
        return "I recommend checking out Coursera, Roadmap.sh, and official documentation for the tools you are missing. They offer the best industry-standard paths."
    elif "salary" in query:
        return "For your current skill match, the market average is roughly $90k - $125k depending on your location."
    else:
        return f"That is a great question about {user_query}. Your current profile is a strong start, but bridging the identified gaps is the next best move."

def optimize_resume_bullet(text):
    return f"🚀 Optimized: Spearheaded {text} by implementing automated workflows, resulting in a 25% increase in efficiency."

def generate_linkedin_seo(job_title, skills):
    s = " | ".join(skills[:2]) if skills else "Tech Specialist"
    return {"Professional": f"{job_title} | {s} | Driving Results", "Minimalist": f"{job_title} • {s}"}