from chains.all_chains import resume_parse_chain
def resume_parse_node(state):
    #print("ENTERING NODE <resume_parse_node> WITH STATE KEYS:", state.keys())

    resume_text = state.get("rewritten_resume") or state.get("resume")
    parsed = resume_parse_chain.invoke({"resume": resume_text})
    return {
            **state,            # preserve resume + resume_parsed
            "parsed_resume": parsed
        }
