from langchain_core.prompts import ChatPromptTemplate

experience_prompt = ChatPromptTemplate.from_messages([
    ("system",
     "Extract the candidate's professional experience into structured JSON. "
     "For each job in the resume, extract: company name, role title, and bullet points. "
     "Rules: "
     "- Do NOT fabricate any companies, roles, or bullets. "
     "- Preserve the order of jobs. "
     "- Preserve the exact number of bullets per job. "
     "- Only extract what is present in the resume."
    ),
    ("human",
    """
    RESUME TEXT:
    {resume_text}

    {format_instructions}
    """)
])


