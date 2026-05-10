# langgraph_reflexion_resume/graph/resume_graph.py
from typing                      import TypedDict
from langgraph.graph             import StateGraph, END
from nodes.jd_parse_node         import jd_parse_node
from nodes.ats_scoring_node      import ats_scoring_node
from nodes.critique_node         import critique_node
from nodes.export_docx_node      import export_docx_node
from nodes.resume_parse_node     import resume_parse_node
from nodes.rewrite_resume_node   import rewrite_resume_node
from state.message_graph         import ResumeState

def should_continue(state: ResumeState):
    """
    # If revision exists, stop
    if "revision" in state:
        return END
    # Otherwise go to revise node
    return "revise"
    """
    # Coalesce the count in case it's None
    count = state.get("iteration_count") or 0
    
    # Stop after 4 iterations
    if count >= 4:
        #return "export_docx_node"
        return END

    # First iteration → rewrite first
    if count == 0:
        return "rewrite_resume_node"

    # Later iterations → critique
    return "critique_node"
    
def build_resume_graph():
    builder = StateGraph(ResumeState)

    # Nodes
    builder.add_node("parse_jd"                     , jd_parse_node)
    builder.add_node("parse_resume"                 , resume_parse_node)
    builder.add_node("critique_node"                , critique_node)
    builder.add_node("ats_scoring_node"             , ats_scoring_node)
    builder.add_node("rewrite_resume_node"          , rewrite_resume_node)
    builder.add_node("export_docx_node"             , export_docx_node)

    
    builder.set_entry_point("parse_jd")

    builder.add_edge("parse_jd"                     ,"parse_resume")
    builder.add_edge("parse_resume"                 ,"ats_scoring_node")
    builder.add_edge("critique_node"                ,"rewrite_resume_node")
    builder.add_edge("rewrite_resume_node"          ,"parse_resume")

    builder.add_conditional_edges(
        "ats_scoring_node",
        should_continue,
        {
            "rewrite_resume_node": "rewrite_resume_node",
            "critique_node": "critique_node",
            "export_docx_node": "export_docx_node",   # final step
            END: END
        }
    ) 
    return builder.compile()




"""
# CONDITIONAL EDGES — THIS IS THE CRITICAL PART
After the "draft" node finishes, LangGraph calls should_continue(state).
That function returns either:
    "revise" → go to the revise node
    END → stop execution
This is the reflexion logic.

builder.add_conditional_edges("draft",should_continue,{"revise": "revise",END: END,})
# Entry point
#builder.set_entry_point("draft")
"""
