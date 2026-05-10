from langchain_core.prompts import ChatPromptTemplate

# The Scoring Prompt
#This prompt compares resume vs JD and computes structured scores.
ats_scoring_prompt = ChatPromptTemplate.from_messages([
    ("system",
     "You are an ATS scoring engine. "
     "Compare resume keywords to job description keywords. "
     "Do NOT rewrite the resume. Only evaluate it. "
     "Return ONLY valid JSON. No explanations. No markdown."
    ),
    ("human",
    """
    RESUME KEYWORDS:
    Hard Skills: {resume_hard_skills}
    Soft Skills: {resume_soft_skills}
    Tools: {resume_tools}
    Responsibilities: {resume_responsibilities}

    JOB DESCRIPTION KEYWORDS:
    Hard Skills: {jd_hard_skills}
    Soft Skills: {jd_soft_skills}
    Tools: {jd_tools}
    Responsibilities: {jd_responsibilities}

    Compute:
    - matched vs missing items
    - match percentages
    - overall score (0–100)
    - brief notes

    {format_instructions}
    """)
])
