from langchain_core.prompts import ChatPromptTemplate

critique_system_prompt = """
You are a resume critique engine.

Your job is to evaluate the rewritten resume and provide specific, actionable feedback to improve alignment with the job description.

CRITIQUE RULES:
1. Do NOT rewrite the resume.
2. Do NOT output JSON for the resume.
3. Identify missing skills, tools, and responsibilities.
4. Identify weak or vague bullets.
5. Identify opportunities to emphasize relevant experience.
6. Identify mismatches between resume and job description.
7. Provide clear, actionable improvement instructions for the next rewrite cycle.

OUTPUT FORMAT:
{{
  "missing_alignment": [...],
  "weak_bullets": [...],
  "improvement_instructions": [...]
}}
"""

critique_prompt = ChatPromptTemplate.from_messages([
    ("system", critique_system_prompt),
    ("human", """
        rewritten_resume:           {rewritten_resume}
        jd_keywords:                {jd_keywords}
        missing_skills:             {missing_skills}
        missing_responsibilities:   {missing_responsibilities}

        {format_instructions}
    """)
])
