import streamlit as st
from utils import *

# 1. GLOBAL SETTINGS
st.set_page_config(page_title="Stitch AI | Career Engine", page_icon="🧵", layout="wide")

# 2. THE ULTIMATE STITCH DESIGN SYSTEM (CSS)
st.markdown("""
<style>
    /* Dark Mode Foundations */
    .main { background-color: #0e1117; font-family: 'Inter', sans-serif; }
    
    /* Branding Header */
    .brand-header {
        text-align: center;
        padding: 20px;
        background: linear-gradient(90deg, transparent, rgba(0, 212, 255, 0.1), transparent);
        border-radius: 15px;
        margin-bottom: 30px;
    }

    /* THE AWESOME EXECUTIVE SUMMARY BOX */
    .summary-box {
        background: rgba(0, 212, 255, 0.05);
        border-left: 6px solid #00d4ff;
        padding: 30px;
        border-radius: 12px;
        margin-bottom: 25px;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.3);
        backdrop-filter: blur(15px);
        border-top: 1px solid rgba(255,255,255,0.05);
        border-right: 1px solid rgba(255,255,255,0.05);
        border-bottom: 1px solid rgba(255,255,255,0.05);
    }
    
    .summary-header {
        color: #00d4ff;
        font-weight: 800;
        font-size: 1.4rem;
        letter-spacing: 2px;
        margin-bottom: 15px;
        text-transform: uppercase;
    }

    .summary-content {
        color: #f0f0f0;
        line-height: 1.8;
        font-size: 1.05rem;
    }

    /* Stitch Card for other modules */
    .stitch-card {
        background: rgba(255, 255, 255, 0.03);
        backdrop-filter: blur(12px);
        border-radius: 15px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        padding: 25px;
    }

    /* Skill Tags */
    .skill-tag {
        display: inline-block;
        padding: 6px 14px;
        border-radius: 20px;
        margin: 4px;
        font-size: 11px;
        font-weight: bold;
        text-transform: uppercase;
    }
    .match { background: rgba(0, 255, 127, 0.1); color: #00ff7f; border: 1px solid #00ff7f; }
    .miss { background: rgba(255, 75, 75, 0.1); color: #ff4b4b; border: 1px solid #ff4b4b; }

    /* Metric Customization */
    [data-testid="stMetricValue"] { color: #00d4ff !important; font-size: 3.5rem !important; font-weight: 800 !important; }
</style>
""", unsafe_allow_html=True)

# 3. GLOBAL BRANDING
st.markdown("""
    <div class="brand-header">
        <h1 style="color: #00d4ff; margin: 0; letter-spacing: 4px;">STITCH <span style="font-weight: 200;">AI</span></h1>
        <p style="color: #888; margin: 5px 0 0 0; text-transform: uppercase; font-size: 0.7rem; letter-spacing: 2px;">Precision Career Engineering</p>
    </div>
""", unsafe_allow_html=True)

# 4. SIDEBAR
st.sidebar.title("🧵 Control Center")
page = st.sidebar.radio("Navigate Suite:", ["📊 Skill Analysis", "📝 Resume Optimizer", "🌐 LinkedIn SEO", "💬 AI Strategist"])

# --- PAGE 1: SKILL ANALYSIS ---
if page == "📊 Skill Analysis":
    st.title("📊 DNA Skill Mapping")
    
    with st.sidebar:
        st.markdown("### Data Inputs")
        res_file = st.file_uploader("Candidate Resume (PDF)", type="pdf")
        jd_file = st.file_uploader("Job Benchmark (PDF)", type="pdf")
    
    if st.sidebar.button("EXECUTE ANALYSIS"):
        if res_file and jd_file:
            with st.spinner("Stitching data points..."):
                res_text = extract_pdf_text(res_file)
                jd_text = extract_pdf_text(jd_file)
                report = analyze_skills_with_ai(res_text, jd_text)
                score, matched, missing = parse_ai_report(report)
                
                # Context persistence for Chatbot
                st.session_state['report'] = report
                
                # Top Row: Metric and the AWESOME SUMMARY
                col_metric, col_summary = st.columns([1, 2.5])
                with col_metric:
                    st.metric("MATCH SCORE", f"{score}%")
                    st.progress(score / 100)
                
                with col_summary:
                    st.markdown(f"""
                    <div class="summary-box">
                        <div class="summary-header">📑 EXECUTIVE INTELLIGENCE SUMMARY</div>
                        <div class="summary-content">
                            {report.replace('SUMMARY REPORT', '').replace('\n', '<br>')}
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
                
                st.markdown("---")
                # Bottom Row: Tags
                sk1, sk2 = st.columns(2)
                with sk1:
                    st.markdown("#### ✅ Validated Competencies")
                    st.markdown("".join([f'<span class="skill-tag match">{s}</span>' for s in matched]), unsafe_allow_html=True)
                with sk2:
                    st.markdown("#### ❌ Identified Gaps")
                    st.markdown("".join([f'<span class="skill-tag miss">{s}</span>' for s in missing]), unsafe_allow_html=True)

# --- PAGE 2: RESUME OPTIMIZER ---
elif page == "📝 Resume Optimizer":
    st.title("📝 Resume Optimizer")
    user_input = st.text_area("Paste a boring task:", placeholder="e.g., I did data entry in Excel.")
    if st.button("Transform with AI"):
        if user_input:
            result = optimize_resume_bullet(user_input)
            st.markdown(f"""
            <div class="summary-box">
                <div class="summary-header">🚀 AI OPTIMIZED BULLET</div>
                <div class="summary-content">{result}</div>
            </div>
            """, unsafe_allow_html=True)

# --- PAGE 3: LINKEDIN SEO ---
elif page == "🌐 LinkedIn SEO":
    st.title("🌐 LinkedIn SEO")
    col1, col2 = st.columns(2)
    with col1: t = st.text_input("Target Role")
    with col2: s = st.text_input("Top Skills")
    if st.button("Generate Headline"):
        res = generate_linkedin_seo(t, s.split(","))
        st.info(res["Professional"])

# --- PAGE 4: AI STRATEGIST ---
elif page == "💬 AI Strategist":
    st.title("💬 Career Advisor")
    user_q = st.text_input("Ask a question about your match or career path:")
    if user_q:
        ctx = st.session_state.get('report', "No analysis context available.")
        with st.spinner("Analyzing context..."):
            ans = career_chatbot(user_q, ctx)
            st.markdown(f"""
            <div class="summary-box">
                <div class="summary-header">💬 ADVISOR RESPONSE</div>
                <div class="summary-content">{ans}</div>
            </div>
            """, unsafe_allow_html=True)