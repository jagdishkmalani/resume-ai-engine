from chains.all_chains import rewrite_chain

def rewrite_resume_node(state):
    #print("ENTERING NODE <rewrite_resume_node> WITH STATE KEYS:", state.keys())

    parsed_resume = state["parsed_resume"]
    parsed_jd = state["parsed_jd"]
    ats = state["ats_score"]

    result = rewrite_chain.invoke({
    "resume_summary": parsed_resume.summary,
    "resume_skills": parsed_resume.hard_skills + parsed_resume.soft_skills + parsed_resume.tools,
    "resume_experience": parsed_resume.experience,
    "resume_education": parsed_resume.education,
    "resume_professional_development": parsed_resume.professional_development,
    "resume_certifications": parsed_resume.certifications,
    "jd_keywords": parsed_jd,
    "missing_skills": ats.missing_skills,
    "missing_tools": ats.missing_tools,
    "missing_responsibilities": ats.missing_responsibilities,
    "critique": state.get("critique")
    })

    # increment iteration count HERE (not in ATS node)
    new_count = (state.get("iteration_count") or 0) + 1

    return {
        **state,
        "rewritten_resume": result,
        "iteration_count": new_count
    }
