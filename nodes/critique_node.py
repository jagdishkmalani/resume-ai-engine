from chains.all_chains import Critique_chain

def critique_node(state):
    #print("ENTERING NODE <critique_node> WITH STATE KEYS:", state.keys())

    rewritten = state["rewritten_resume"]
    parsed_jd = state["parsed_jd"]
    ats = state["ats_score"]

    critique = Critique_chain.invoke({
        "rewritten_resume": rewritten,
        "jd_keywords": parsed_jd.model_dump(),
        "missing_skills": ats.missing_skills,
        "missing_tools": ats.missing_tools,
        "missing_responsibilities": ats.missing_responsibilities
    })

    #print("<critique_node> Critique:", critique)
    return {
        **state,
        "critique": critique
    }
