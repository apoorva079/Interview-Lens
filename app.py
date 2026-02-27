import streamlit as st
import os
from groq import Groq
import PyPDF2 as pdf
from dotenv import load_dotenv

# 1. Load Environment Variables
load_dotenv()

# ✅ Get API key safely
try:
    api_key = st.secrets["GROQ_API_KEY"]   # Streamlit Cloud
except:
    api_key = os.getenv("GROQ_API_KEY")    # Local .env

client = Groq(api_key=api_key)

# 2. Function to extract text from PDF
def input_pdf_text(uploaded_file):
    reader = pdf.PdfReader(uploaded_file)
    text = ""
    for page in range(len(reader.pages)):
        text += str(reader.pages[page].extract_text())
    return text

# 3. Streamlit UI
st.set_page_config(page_title="Interview Lens", page_icon="🔍")
st.title("🔍 Interview Lens: AI Gap Analyzer")
st.markdown("Analyze your Resume against the Job Description (JD) using Groq Llama-3.")

# Layout
col1, col2 = st.columns(2)
with col1:
    jd_text = st.text_area("Paste Job Description (JD)", height=200)
with col2:
    uploaded_file = st.file_uploader("Upload Resume (PDF)", type="pdf")

submit = st.button("Run Lens Analysis")

# 4. Prompt Logic
input_prompt = """
Act as a Tech Recruiter. Compare the Resume and JD provided below.
1. Give a Match Score (0-100%).
2. List 'Missing Keywords' (important skills in JD but not in Resume).
3. Provide 5 'Interview Questions' based on the resume's specific projects and the JD's requirements.

Format the output clearly with headings and bullet points.

Resume: {resume}
JD: {jd}
"""

# 5. Connectivity & Output
if submit:
    if uploaded_file and jd_text:
        with st.spinner("Processing with Groq..."):
            # Extract text
            resume_content = input_pdf_text(uploaded_file)
            
            # Call Groq API
            chat_completion = client.chat.completions.create(
                messages=[
                    {"role": "user", "content": input_prompt.format(resume=resume_content, jd=jd_text)}
                ],
                model="llama-3.3-70b-versatile",
            )
            
            # Display Result
            result = chat_completion.choices[0].message.content
            st.markdown("---")
            st.subheader("Analysis Results")
            st.info(result)
    else:
        st.warning("Please provide both the Resume and the JD.")