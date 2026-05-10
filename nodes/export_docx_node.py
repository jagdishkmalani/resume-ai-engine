from utils.doc_exporter import save_as_docx
from utils.resume_formatter import format_resume_to_text

def export_docx_node(state):
    resume_obj = state.get("rewritten_resume")
    iteration = state.get("iteration_count", "final")

    # Convert Pydantic model → text
    final_text = format_resume_to_text(resume_obj)

    filename = f"final_resumes/resume_version_{iteration}.docx"
    save_as_docx(final_text, filename)

    print(f"\n📄 Word document saved: {filename}\n")

    return state

