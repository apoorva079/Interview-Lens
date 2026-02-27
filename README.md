# 🔍 Interview Lens: AI-Powered Gap Analyzer

**Interview Lens** is an intelligent tool designed to help job seekers bridge the gap between their resumes and specific Job Descriptions (JD). Powered by the **Groq Llama-3 API**, it provides instant feedback to increase hiring chances.

### 🚀 Features
- **Semantic Match Score:** Calculates how well your resume aligns with the JD using AI logic.
- **Missing Keyword Analysis:** Identifies critical skills or tools mentioned in the JD that are missing from your resume.
- **Custom Interview Questions:** Generates 5 personalized interview questions based on your specific projects and the JD requirements.

### 🛠️ Tech Stack
- **Frontend:** Streamlit
- **AI Brain:** Groq (Llama-3.3-70b-versatile)
- **Library:** PyPDF2 (for PDF text extraction)
- **Environment:** Python 3.x

### 📂 How to Run
1. Clone the repo: `git clone https://github.com/apoorva079/Interview-Lens.git`
2. Install dependencies: `pip install -r requirements.txt`
3. Add your `GROQ_API_KEY` to a `.env` file.
4. Run the app: `streamlit run app.py`
