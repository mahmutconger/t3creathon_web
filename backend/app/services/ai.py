import datetime
import random
from typing import List, Dict, Any

# These mock functions mimic the outputs expected from Hasan & Hayrettin's AI modules.
# In Phase 4, these will import and call their actual python scripts/modules.

def analyze_document(file_path: str) -> Dict[str, Any]:
    """
    Hasan's Module Mock: Checks language match, template compliance, and headings.
    """
    # Simulate some variation based on filename
    is_good = "fail" not in file_path.lower() and "draft" not in file_path.lower()
    
    if is_good:
        return {
            "languageTemplate": {
                "score": random.randint(85, 98),
                "summary": "Follows the official template with consistent academic register.",
                "findings": [
                    "All 6 template sections present in the required order.",
                    "Citation style matches the competition handbook (IEEE).",
                    "Two figure captions are missing numbering."
                ]
            },
            "contentHeading": {
                "score": random.randint(80, 95),
                "summary": "Every mandatory heading is present and substantively filled in.",
                "findings": [
                    "Abstract, Methodology, Results, and Discussion all exceed the minimum length.",
                    "Limitations section is present but concise."
                ]
            }
        }
    else:
        return {
            "languageTemplate": {
                "score": random.randint(45, 65),
                "summary": "Substantial deviation from the required template structure.",
                "findings": [
                    "Report submitted as design document instead of the official template.",
                    "No abstract present.",
                    "Section numbering does not match the handbook."
                ]
            },
            "contentHeading": {
                "score": random.randint(40, 60),
                "summary": "Fewer than half of the mandatory headings could be located.",
                "findings": [
                    "Only 'Introduction' and 'Results' headings matched the required set.",
                    "Methodology content is distributed across unlabelled prose."
                ]
            }
        }

def evaluate_criteria(file_path: str, criteria_list: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Hayrettin's Module Mock: Evaluates report against specific criteria rubrics.
    """
    is_good = "fail" not in file_path.lower() and "draft" not in file_path.lower()
    
    if is_good:
        return {
            "suggested_score": random.randint(82, 94),
            "suggested_outcome": "approve",
            "rationale": "Template compliance and originality are both strong. The only minor issue is a thin limitations section, which does not warrant a revision cycle."
        }
    elif "draft" in file_path.lower():
        return {
            "suggested_score": random.randint(55, 70),
            "suggested_outcome": "revise",
            "rationale": "Two mandatory headings are absent and self-overlap is above the comfort threshold. A revision cycle should resolve both."
        }
    else:
        return {
            "suggested_score": random.randint(35, 48),
            "suggested_outcome": "reject",
            "rationale": "Plagiarism/similarity is far above threshold and template was not used. Category fit is insufficient to advance."
        }

def analyze_category_fit(file_path: str, categories: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Hayrettin's Module Mock: Computes alignment against possible categories.
    """
    # Select a category based on the file name or a default
    suggested_cat = "Robotics & Automation"
    for cat in categories:
        cat_name = cat.get("name", "")
        if cat_name.split()[0].lower() in file_path.lower():
            suggested_cat = cat_name
            break

    return {
        "score": random.randint(85, 96),
        "summary": f"Strongly aligned with the {suggested_cat} category.",
        "findings": [
            f"Core contribution fits {suggested_cat} requirements.",
            "Secondary sections do not shift or conflict with the category classification."
        ]
    }

def check_similarity(file_path: str, existing_reports_paths: List[str]) -> Dict[str, Any]:
    """
    Hayrettin's Module Mock: Checks similarity against the database of existing report files.
    """
    is_good = "plag" not in file_path.lower() and "fail" not in file_path.lower()
    
    if is_good:
        return {
            "score": random.randint(3, 12),
            "summary": "No meaningful overlap with prior submissions or public sources.",
            "findings": [
                "Highest single-source overlap is 3% and limited to standard definitions.",
                "No matches against the previous submission corpus."
            ]
        }
    else:
        return {
            "score": random.randint(45, 68),
            "summary": "High similarity overlap detected against prior submissions.",
            "findings": [
                "48% overlap with a publicly published whitepaper.",
                "12% overlap with a 2025 submission from a different team."
            ]
        }


def run_full_analysis(file_path: str, db_categories: List[Dict[str, Any]], existing_files: List[str], criteria_list: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Orchestrates the individual checks into a unified AiAnalysis payload.
    """
    doc_res = analyze_document(file_path)
    cat_res = analyze_category_fit(file_path, db_categories)
    sim_res = check_similarity(file_path, existing_files)
    eval_res = evaluate_criteria(file_path, criteria_list)
    
    return {
        "suggested_score": eval_res["suggested_score"],
        "suggested_outcome": eval_res["suggested_outcome"],
        "rationale": eval_res["rationale"],
        "language_template": doc_res["languageTemplate"],
        "content_heading": doc_res["contentHeading"],
        "category_match": cat_res,
        "similarity": sim_res
    }
