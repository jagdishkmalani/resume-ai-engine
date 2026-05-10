def format_resume_to_text(resume):
    lines = []

    # Executive Summary
    lines.append("EXECUTIVE SUMMARY")
    lines.append(resume.executive_summary)
    lines.append("")

    # Core Skills
    lines.append("CORE SKILLS")
    for skill in resume.core_skills:
        lines.append(f"- {skill}")
    lines.append("")

    # Experience
    lines.append("PROFESSIONAL EXPERIENCE")
    for exp in resume.experience:
        lines.append(f"{exp.role} — {exp.company}")
        for b in exp.bullets:
            lines.append(f"• {b}")
        lines.append("")

    # Certifications
    lines.append("CERTIFICATIONS")
    for c in resume.certifications:
        lines.append(f"- {c}")
    lines.append("")

    # Professional Development
    lines.append("PROFESSIONAL DEVELOPMENT")
    for p in resume.professional_development:
        lines.append(f"- {p}")
    lines.append("")

    # Education
    lines.append("EDUCATION")
    for e in resume.education:
        lines.append(f"- {e}")
    lines.append("")

    return "\n".join(lines)
