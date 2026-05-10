from pydantic import BaseModel, Field, field_validator
from typing import List, Optional, Dict

# 1. JDKeywords
class ParsedJD(BaseModel):
    role_title:                 Optional[str]
    summary:                    Optional[str]
    hard_skills:                List[str]
    soft_skills:                List[str]
    tools:                      List[str]
    responsibilities:           List[str]
    experience_level:           Optional[str]
    domain_keywords:            List[str]
    nice_to_have:               Optional[List[str]] = []

class ExperienceEntry(BaseModel):
    company:                    str
    role:                       str
    bullets:                    List[str]

class RewrittenResume(BaseModel):
    executive_summary:          str
    core_skills:                List[str]
    experience:                 List[ExperienceEntry] = Field(default_factory=list)
    certifications:             List[str]
    professional_development:   List[str]
    education:                  List[str]

class ParsedExperience(BaseModel):
    experience:                 List[ExperienceEntry]

# 2. The Resume Model
class ParsedResume(BaseModel):
    role_title:                 Optional[str]
    summary:                    Optional[str]
    hard_skills:                List[str] = Field(default_factory=list)
    soft_skills:                List[str] = Field(default_factory=list)
    tools:                      List[str] = Field(default_factory=list)
    responsibilities:           List[str] = Field(default_factory=list)
    experience_level:           Optional[str]
    domain_keywords:            List[str] = Field(default_factory=list)
    
    # CRITICAL: Re-adding the missing sections
    certifications:             List[str] = Field(default_factory=list)
    professional_development:   List[str] = Field(default_factory=list)
    education:                  List[str] = Field(default_factory=list)
    
    # The list of work history
    experience:                 List[ExperienceEntry] = Field(default_factory=list)

    @field_validator('education', 'certifications', 'professional_development', mode='before')
    @classmethod
    def ensure_list(cls, v):
        if isinstance(v, str):
            return [v] # Force the string into a list
        return v    

# 3. The ATSScore Model
#This is the structured output your scoring node will return.
class ATSScore(BaseModel):
    overall_score:              int
    skill_match_pct:            int
    tool_match_pct:             int
    responsibility_match_pct:   int

    matched_skills:             List[str]
    missing_skills:             List[str]

    matched_tools:              List[str]
    missing_tools:              List[str]

    matched_responsibilities:   List[str]
    missing_responsibilities:   List[str]

    notes: str

class Critique(BaseModel):
    missing_alignment:          List[str]
    weak_bullets:               List[str]
    improvement_instructions:   List[str]
