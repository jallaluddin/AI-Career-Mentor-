
from langchain.tools import tool


# ==========================================
# 1. STUDENT HELPER DATA
# ==========================================

SCHEDULE = {
    "python": "Monday & Wednesday, 7-9 PM",
    "langchain": "Saturday, 3-6 PM",
    "javascript": "Tuesday & Thursday, 6-8 PM"
}


GLOSSARY = {
    "agent": "An AI system that can use tools to complete tasks.",
    "tool": "A Python function that an AI agent can call.",
    "llm": "A Large Language Model that understands and generates text.",
    "prompt": "Instructions or input given to an AI model.",
    "langchain": (
        "LangChain is a framework that helps developers "
        "build applications using Large Language Models "
        "by connecting them with tools, data sources, and APIs."
    ),
    "memory": "Memory allows an AI agent to remember previous conversations.",
    "structured output": (
        "Structured output means returning information "
        "in a predefined format, such as JSON."
    )
}


# ==========================================
# 2. STUDENT HELPER TOOLS
# ==========================================

@tool
def course_schedule(course_name: str) -> str:
    """Get the class schedule for a course."""

    course = course_name.lower().strip()

    return SCHEDULE.get(
        course,
        f"Sorry, no schedule found for {course_name}."
    )


@tool
def define_term(term: str) -> str:
    """Explain an AI or programming term in simple words."""

    word = term.lower().strip()

    return GLOSSARY.get(
        word,
        f"Sorry, I don't have a definition for {term}."
    )


@tool
def study_hours(hours_per_day: float, days: int) -> str:
    """Calculate total study hours based on daily hours and number of days."""

    if hours_per_day <= 0 or days <= 0:
        return "Hours and days must be greater than zero."

    total = hours_per_day * days

    return (
        f"You can study {total} hours "
        f"in {days} days."
    )


# ==========================================
# 3. CAREER MENTOR DATA
# ==========================================

CAREER_ROADMAPS = {
    "python developer": [
        "Python Basics",
        "Object-Oriented Programming",
        "SQL and Databases",
        "FastAPI",
        "Git and GitHub",
        "Deployment"
    ],

    "frontend developer": [
        "HTML",
        "CSS",
        "JavaScript",
        "TypeScript",
        "React",
        "Next.js"
    ],

    "ai engineer": [
        "Python",
        "NumPy and Pandas",
        "Machine Learning",
        "LLM Fundamentals",
        "LangChain",
        "Agentic AI"
    ]
}


INTERVIEW_QUESTIONS = {
    "python developer": [
        "What is Python?",
        "What is the difference between a list and a tuple?",
        "What is OOP?",
        "What are Python decorators?"
    ],

    "frontend developer": [
        "What is HTML?",
        "What is the difference between let and const?",
        "What are React hooks?",
        "What is the Virtual DOM?"
    ],

    "ai engineer": [
        "What is an LLM?",
        "What is RAG?",
        "What is an AI agent?",
        "What is the difference between an AI agent and a chatbot?"
    ]
}


# ==========================================
# 4. CAREER MENTOR TOOLS
# ==========================================

@tool
def get_career_roadmap(career: str) -> str:
    """Get a learning roadmap for a specific technical career."""

    career = career.lower().strip()

    roadmap = CAREER_ROADMAPS.get(career)

    if not roadmap:
        return (
            f"No predefined roadmap found for {career}. "
            "Available careers: Python Developer, "
            "Frontend Developer, AI Engineer."
        )

    result = f"Career Roadmap for {career.title()}:\n"

    for number, skill in enumerate(roadmap, start=1):
        result += f"{number}. {skill}\n"

    return result


@tool
def get_interview_questions(career: str) -> str:
    """Get practice interview questions for a technical career."""

    career = career.lower().strip()

    questions = INTERVIEW_QUESTIONS.get(career)

    if not questions:
        return (
            f"No interview questions found for {career}. "
            "Available careers: Python Developer, "
            "Frontend Developer, AI Engineer."
        )

    result = f"Interview Questions for {career.title()}:\n"

    for number, question in enumerate(questions, start=1):
        result += f"{number}. {question}\n"

    return result
