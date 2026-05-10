from langchain_core.prompts import ChatPromptTemplate

jd_parse_prompt = ChatPromptTemplate.from_messages([
    ("system", 
     "You are an expert ATS and job description analyzer. "
     "Extract ONLY what is explicitly stated in the job description. "
     "Do NOT infer or hallucinate skills or responsibilities."
    ),
    ("human", 
     "Extract structured information from the following job description:\n\n{job_description}\n\n"
     "Return JSON with the following fields:\n"
     "- role_title\n"
     "- summary\n"
     "- hard_skills\n"
     "- soft_skills\n"
     "- tools\n"
     "- responsibilities\n"
     "- experience_level\n"
     "- domain_keywords\n"
     "- nice_to_have\n"
     "Return ONLY valid JSON."
    )
])





