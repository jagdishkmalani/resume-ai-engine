from pydantic                   import BaseModel, Field
from typing                     import List
from langchain_openai           import ChatOpenAI
from schemas.jd_schema          import ParsedJD
from prompts.jd_parse_prompt    import jd_parse_prompt

# -----------------------------
# Extraction function
# -----------------------------
def extract_keywords(job_description: str) -> ParsedJD:
    messages = jd_parse_prompt.format_messages(job_description=job_description)
    llm = ChatOpenAI(model="gpt-4.1-mini",temperature=0)
    structured_llm = llm.with_structured_output(ParsedJD)
    result = structured_llm.invoke(messages)
    return result