from langchain.tools import tool
from data import PROGRAMS, DEADLINES, APPLICATIONS


@tool
def get_program_info(program_name: str) -> dict | str:
    """
    Look up university programs.

    Args:
        program_name: Either a category (e.g. "computer science") to list all programs
                      in that category, or an exact program key
                      (e.g. "cybersecurity", "software engineering").
    """

    query = program_name.lower()

    matching_programs = []

    for program, details in PROGRAMS.items():
        if details["category"] == query:
            matching_programs.append(program.title())

    if matching_programs:
        return {
            "category": query,
            "available_programs": matching_programs
        }

    if query in PROGRAMS:
        return PROGRAMS[query]

    return "Program information not found."


@tool
def get_deadlines(program_name: str):
    """
    Get application deadlines for programs.
    Supports both category-based and exact program searches.
    """

    query = program_name.lower()

    # Category search
    matching_deadlines = {}

    for program, details in PROGRAMS.items():
        if details["category"] == query:
            matching_deadlines[program.title()] = DEADLINES.get(program)

    if matching_deadlines:
        return matching_deadlines

    if query in DEADLINES:
        return DEADLINES[query]

    return "Deadline information not found."


@tool
def check_application_status(applicant_id: str):
    """
    Check application status using applicant ID (e.g. APP-1042).

    Returns status, next_step, and missing_documents when available.
    Use for status questions and what documents are still required.
    """

    applicant_id = applicant_id.upper()

    if applicant_id in APPLICATIONS:
        return APPLICATIONS[applicant_id]

    return "Application not found."