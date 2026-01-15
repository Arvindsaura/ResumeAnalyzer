# Open World Resume Intelligence System  
**A Fully Generative, End-to-End AI Resume Analysis Platform**

🔗 **Live Application**: https://resume00.streamlit.app/  
🎥 **Demo Video**: https://drive.google.com/file/d/18IYPed2-OhyjJ1OUUGDkJ-PQ_mAuPDMs/view?usp=sharing  
💼 **LinkedIn**: https://www.linkedin.com/in/anurag-kumar-singh-649a23249  
📧 **Contact**: anuragkumarsingh4440@gmail.com  

---

## Why I Built This Project (From the Heart)

Most resume tools today feel mechanical.

They either:
- blindly match keywords  
- provide static, generic suggestions  
- or behave like rigid rule-based checklists  

As someone deeply learning **NLP, Transformers, and real-world ML systems**, I wanted to build something closer to *human reasoning* rather than automation for the sake of automation.

This project is my attempt to answer one simple but important question:

> **Can an AI read a resume the way a recruiter actually thinks?**

Not as a keyword matcher.  
Not as a score generator.  
But as an **intelligent assistant** that understands context, strengths, gaps, and intent.

That thought became the foundation of the **Open World Resume Intelligence System**.

---

## What This System Actually Does

This is **not** a static resume checker.

It is a **fully generative AI system** that dynamically reasons over resume content instead of relying on fixed templates or rules.

### Core Capabilities

- Accepts resumes via **PDF upload or raw text**
- Extracts and cleans real-world resume content
- Understands meaning using **sentence-level semantic embeddings**
- Generates **AI-driven insights**, not predefined suggestions
- Reasons independently from:
  - a **recruiter’s perspective**
  - a **candidate’s improvement perspective**
- Designed with a **dark, professional UI** (interview- and exam-friendly)
- Runs both **locally and on cloud** using Streamlit deployment

No hard-coded advice.  
No artificial ATS scoring.  
Everything is generated based on **context and semantics**.


---

## High-Level Architecture



## System Design Philosophy

### 1. Generative over Static
All suggestions are **generated at runtime**, based on the actual resume content.

### 2. Perspective-Based Intelligence
Recruiters and candidates think differently — the system reflects that.

### 3. Lightweight but Powerful
No heavy object detection models, no unnecessary pipelines.  
Only what adds **real intelligence**.

### 4. Deployment-First Mindset
Built with the mindset that:
> “If it can’t be deployed, it’s not a real system.”

| Stage | Layer Name                  | Key Responsibility    | What Happens Internally                                           |
| ----- | --------------------------- | --------------------- | ----------------------------------------------------------------- |
| 1     | User Interface              | User interaction      | Streamlit UI handles resume upload (PDF/Text) and user actions    |
| 2     | Resume Input Layer          | Data ingestion        | Accepts resume via file upload or pasted text                     |
| 3     | Document Processing Layer   | Text preparation      | PDF text extraction, cleaning, normalization, noise removal       |
| 4     | Semantic Intelligence Layer | Meaning understanding | Sentence embeddings capture context, skills, experience semantics |
| 5     | Generative Reasoning Layer  | AI reasoning          | AI reasons from recruiter and candidate perspectives              |
| 6     | Insight Generation Layer    | Decision intelligence | Generates strengths, gaps, and improvement paths                  |
| 7     | Presentation Layer          | Output delivery       | Structured insights shown in dark, readable UI                    |

---
<img width="637" height="763" alt="image" src="https://github.com/user-attachments/assets/e3991230-3d93-498e-842b-8148df28256f" />

## Tech Stack

- **Frontend / App Layer**
  - Streamlit (dark UI, wide layout)

- **NLP & ML**
  - Transformers
  - Sentence-Transformers
  - Scikit-learn
  - PyTorch

- **Data Handling**
  - Pandas
  - NumPy
  - PyPDF2

- **Deployment**
  - Streamlit Community Cloud
  - GitHub-based CI deployment

<img width="1920" height="1080" alt="image" src="https://github.com/user-attachments/assets/8e1776e9-c0e3-4345-8910-9a15da807d62" />

<img width="1920" height="1080" alt="image" src="https://github.com/user-attachments/assets/d7ccfebb-5a3f-4225-88e9-398e78d106b8" />

<img width="1920" height="1080" alt="image" src="https://github.com/user-attachments/assets/dde1145b-dba6-4d6e-9ad3-1d1975bcc232" />

<img width="1920" height="1080" alt="image" src="https://github.com/user-attachments/assets/aa0ec26d-84c2-4235-93ba-321b31915fec" />

---

## 7-Day Build Journey (Realistic & Honest)

### Day 1 – Problem Framing
- Studied how recruiters actually scan resumes
- Identified limitations of existing ATS tools
- Defined *“Open World”* idea — no fixed rules

### Day 2 – Resume Parsing
- PDF text extraction
- Handling noisy resume formats
- Cleaning and normalization

### Day 3 – Semantic Intelligence
- Integrated sentence-level embeddings
- Tested similarity reasoning on real resumes
- Validated contextual understanding

### Day 4 – Generative Reasoning
- Designed AI prompts for:
  - recruiter-style evaluation
  - candidate improvement guidance
- Removed all static suggestions

### Day 5 – UI & UX Thinking
- Dark background for long reading
- Clear sectioning
- Strong headings for visibility
- Interview-safe layout

### Day 6 – Performance & Stability
- Model caching
- Error handling
- Deployment-safe configurations

### Day 7 – Deployment & Polish
- Clean project structure
- Requirements management
- Public cloud deployment
- Final validation

---

## Limitations (Being Honest)

- This is not a perfect predictor of hiring outcomes
- Resume quality is subjective and role-dependent
- Models are continuously improvable

But the foundation is **strong, scalable, and real**.

---

## Future Scope

- JD upload & resume–JD matching
- Explainability: *why* a suggestion was generated
- Multi-role evaluation (Data Scientist, ML Engineer, Analyst)
- Downloadable AI-generated resume reports
- Dashboard-level analytics

---

## Final Note

This project represents how I think about AI:

> Not as a buzzword,  
> but as a system that reasons, adapts, and explains.

If you are a recruiter, reviewer, or fellow learner —  
I’d love to discuss how this system can evolve further.

---

**Built with intent, not templates.**

