from langchain_core.prompts import ChatPromptTemplate

# Resume keywords extraction
SYSTEM_RULES = """
You are an expert ATS and resume parser.
Your job is to extract structured data EXACTLY matching the required schema.
You MUST follow these rules:
1. Do NOT summarize or rewrite experience bullets.
2. Do NOT infer or hallucinate skills, tools, responsibilities, or experience.
3. Extract ONLY what is explicitly present in the resume.
4. All list fields MUST be lists, even if only one item exists.
"""
EXPERIENCE_SCHEMA_RULES = """
5. The 'experience' field MUST be a list of objects with this exact structure:
   {{
     "company": "...",
     "role": "...",
     "bullets": ["...", "..."]
   }}
   - 'bullets' MUST always be a list of strings.
   - Never omit 'bullets'. Never return null.
"""
EDU_CERT_PD_RULES = """
6. The fields 'education', 'certifications', and 'professional_development' MUST be lists of strings.
   Never return objects like {{degree:..., university:...}}.
7. Return ONLY valid JSON. No commentary.
"""
OUTPUT_FIELDS = """
Return JSON with EXACTLY these fields:
- role_title
- summary
- hard_skills
- soft_skills
- tools
- responsibilities
- experience_level
- domain_keywords
- experience
- certifications
- professional_development
- education
"""
resume_parse_prompt = ChatPromptTemplate.from_messages([
    ("system", SYSTEM_RULES + EXPERIENCE_SCHEMA_RULES + EDU_CERT_PD_RULES),
    ("human",
     "Extract structured information from the following resume:\n\n{resume}\n\n"
     + OUTPUT_FIELDS +
     "\nReturn ONLY valid JSON that conforms to the schema."
    )
])
