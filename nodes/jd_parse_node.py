from chains.all_chains import jd_parse_chain

def jd_parse_node(state):
    #print("STATE BEFORE JD PARSE:", state)
    job_description = state["job_description"]
    parsed = jd_parse_chain.invoke({"job_description": job_description})
    #return {"parsed_jd": parsed}
    return {
            **state,            # preserve resume + job_description parsed
            "parsed_jd": parsed
        }

