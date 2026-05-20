import json
import re
from typing import Dict, List

class CVMatchPro:
    def __init__(self, user_cv: str, job_desc: str):
        self.user_cv = user_cv
        self.job_desc = job_desc
        self.keywords = self._extract_keywords(job_desc)

    def _extract_keywords(self, text: str) -> List[str]:
        tokens = re.findall(r'\b[A-Z][a-zA-Z+]*\b|\b\w{4,}\b', text)
        return list(set([t.lower() for t in tokens if len(t) > 3]))

    def perform_gap_analysis(self) -> Dict:
        found = [k for k in self.keywords if k in self.user_cv.lower()]
        missing = [k for k in self.keywords if k not in self.user_cv.lower()]
        return {"matched": found, "gaps": missing}

    def generate_tailored_cv(self) -> str:
        analysis = self.perform_gap_analysis()
        cv_content = f"# TAILORED EXPERIENCE\n\n"
        cv_content += "## CORE COMPETENCIES\n"
        cv_content += ", ".join(analysis['matched']) + "\n\n"
        cv_content += "## OPTIMIZED BULLETS\n"
        cv_content += "- Engineered solutions focusing on " + ", ".join(analysis['matched'][:5]) + ".\n"
        cv_content += "- Delivered measurable KPIs aligned with " + ", ".join(analysis['matched'][5:10]) + ".\n"
        return cv_content

    def generate_cover_letter(self) -> str:
        analysis = self.perform_gap_analysis()
        letter = (
            f"To the Hiring Team,\n\n"
            f"Your requirement for {', '.join(analysis['matched'][:3])} directly aligns with my track record. "
            f"I specialize in solving the specific friction points associated with {analysis['matched'][0] if analysis['matched'] else 'your current scale'}. "
            f"\n\nI am prepared to apply my expertise in {', '.join(analysis['matched'][:5])} to drive immediate ROI for your team.\n\n"
            f"Best,\n[Your Name]"
        )
        return letter

def main():
    print("--- CV-MATCH-PRO EXECUTION ---")
    user_cv_input = input("Paste Raw CV Text: ")
    job_desc_input = input("Paste Job Description: ")
    engine = CVMatchPro(user_cv_input, job_desc_input)
    with open("Tailored_CV.md", "w") as f:
        f.write(engine.generate_tailored_cv())
    with open("Cover_Letter.txt", "w") as f:
        f.write(engine.generate_cover_letter())
    print("\nFILES GENERATED: Tailored_CV.md, Cover_Letter.txt")

if __name__ == "__main__":
    main()
