from chains.revise_resume_chain import revise_resume_chain

def revise_resume_node(state):
    """
    Node 2:
    - Takes draft + critique from state
    - Runs the revision chain
    - Returns improved leadership summary + technical snapshot
    """

    draft = state["draft"]
    critique = state["critique"]

    # Convert critique object to a readable string for the prompt
    critique_text = critique.model_dump_json(indent=2)

    revision = revise_resume_chain.invoke(
        {
            "leadership_summary": draft.leadership_summary,
            "technical_snapshot": draft.technical_snapshot,
            "critique": critique_text,
        }
    )

    return {
        **state,
        "revision": revision,
    }
