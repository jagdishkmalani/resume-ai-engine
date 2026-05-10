from chains.all_chains import ats_scoring_chain
# from langgraph_reflexion_resume.utils.safe_read_text_file import save_iteration_snapshot
def ats_scoring_node(state):
    #print("ENTERING NODE <ats_scoring_node> WITH STATE KEYS:", state.keys())

    # 1. Setup & Increment
    current_count = (state.get("iteration_count"))
    full_resume = state.get("rewritten_resume") or state.get("resume")
    resume_metadata = state.get("parsed_resume")
    jd = state.get("parsed_jd")

    # 2. File Writing (Utility Call) - For debugging
    #save_iteration_snapshot(full_resume, current_count)

    # 3. Scoring Logic
    result = ats_scoring_chain.invoke({
        "resume_hard_skills": resume_metadata.hard_skills,
        "resume_soft_skills": resume_metadata.soft_skills,
        "resume_tools": resume_metadata.tools,
        "resume_responsibilities": resume_metadata.responsibilities,
        "jd_hard_skills": jd.hard_skills,
        "jd_soft_skills": jd.soft_skills,
        "jd_tools": jd.tools,
        "jd_responsibilities": jd.responsibilities,
    })

    # 4. Clean Dashboard Output
    # Handling Pydantic vs Dict return safely
    score = getattr(result, 'overall_score', result) if not isinstance(result, dict) else result.get('overall_score')

    print("\n" + "="*30)
    print(f" REFLEXION CYCLE: {current_count}")
    print(f" CURRENT FIT SCORE: {score}%")
    print("="*30 + "\n")

    return {
        **state,
        "ats_score": result
    }
