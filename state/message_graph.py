from typing import TypedDict, Any
"""
class ResumeState(TypedDict, total=False):
    resume: str
    job_description: str
    parsed_jd: Any
    parsed_resume: Any
"""

class ResumeState(TypedDict, total=False):
    resume:             str
    job_description:    str

    parsed_jd:          dict
    parsed_resume:      dict
    ats_score:          dict

    draft:              dict
    critique:           dict
    revision:           dict

    rewritten_resume:   dict
    iteration_count :   int
