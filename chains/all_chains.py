from langchain_openai import ChatOpenAI
from typing import List, Optional, Dict
from langchain_core.output_parsers   import PydanticOutputParser
from schemas.jd_schema               import ParsedJD, ParsedResume, ATSScore, RewrittenResume, ParsedExperience, Critique
from prompts.jd_parse_prompt         import jd_parse_prompt
from prompts.resume_parse_prompt     import resume_parse_prompt
from prompts.ats_scoring_prompt      import ats_scoring_prompt
from prompts.experience_prompt       import experience_prompt
from prompts.resume_rewrite_prompt   import rewrite_prompt
from prompts.critique_prompt         import critique_prompt

from dotenv import load_dotenv
load_dotenv()

llm = ChatOpenAI(
    model="gpt-4.1-mini",   # deterministic model
    temperature=0
)

# 1. The JD Parser Chain
jd_parser = PydanticOutputParser(pydantic_object=ParsedJD)
jd_parse_chain      = jd_parse_prompt | llm | jd_parser

# 2. The Resume Parser Chain
resume_parser = PydanticOutputParser(pydantic_object=ParsedResume)
resume_parse_chain  = resume_parse_prompt | llm | resume_parser


# 3. The Scoring Chain
ATSScore_parser = PydanticOutputParser(pydantic_object=ATSScore)
format_instructions = ATSScore_parser.get_format_instructions()
# Inject format_instructions here
ats_scoring_prompt = ats_scoring_prompt.partial(format_instructions=format_instructions)
ats_scoring_chain = ats_scoring_prompt | llm | ATSScore_parser

# 4. Extract Experience from Resume
experience_parser = PydanticOutputParser(pydantic_object=ParsedExperience)
format_instructions = experience_parser.get_format_instructions()
experience_prompt = experience_prompt.partial(format_instructions=format_instructions)
experience_chain = experience_prompt | llm | experience_parser


# 5. Resume re-writing Chain
Rewrite_parser = PydanticOutputParser(pydantic_object=RewrittenResume)
format_instructions = Rewrite_parser.get_format_instructions()
rewrite_prompt = rewrite_prompt.partial(format_instructions=format_instructions)
rewrite_chain  = rewrite_prompt | llm | Rewrite_parser

# 6. Critique Chain
Critique_parser = PydanticOutputParser(pydantic_object=Critique)
format_instructions = Critique_parser.get_format_instructions()
critique_prompt = critique_prompt.partial(format_instructions=format_instructions)
Critique_chain  = critique_prompt | llm | Critique_parser

