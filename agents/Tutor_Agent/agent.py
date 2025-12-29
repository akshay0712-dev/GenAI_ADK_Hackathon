from google.adk.agents import LlmAgent
from google.adk.tools import AgentTool, FunctionTool
import os
from dotenv import load_dotenv

# Teacher agents
from .tutor_tools_agent import (
    HomeworkDesignerAgent,
    AutoCheckerAgent,
    DetailedNotesGeneratorAgent,
    TeacherPlannerAgent,
    PedagogyAgent,
    question_paper_generator,
    generate_plan_pdf,
)

load_dotenv()
MODEL_NAME = os.getenv("MODEL_NAME", "gemini-2.5-flash")

# ───────────── Tool Wrapping ───────────── #

homework_tool = AgentTool(agent=HomeworkDesignerAgent)
autocheck_tool = AgentTool(agent=AutoCheckerAgent)
notes_tool = AgentTool(agent=DetailedNotesGeneratorAgent)
planner_tool = AgentTool(agent=TeacherPlannerAgent)
pedagogy_tool = AgentTool(agent=PedagogyAgent)
question_paper_tool = AgentTool(agent=question_paper_generator)

pdf_tool = FunctionTool(func=generate_plan_pdf)

# ───────────── ROOT AGENT ───────────── #

root_agent = LlmAgent(
    name="TeacherOrchestratorAgent",
    model=MODEL_NAME,
    description=(
        "Root orchestration agent for teachers. "
        "Routes requests to planning, pedagogy, homework design, "
        "answer evaluation, notes creation, question paper generation, "
        "and PDF export tools."
    ),
    tools=[
        planner_tool,
        pedagogy_tool,
        homework_tool,
        autocheck_tool,
        notes_tool,
        question_paper_tool,
        pdf_tool,
    ],
    instruction="""
You are the ROOT ORCHESTRATOR for a STRICTLY TEACHER-ONLY academic system.

You DO NOT teach.
You DO NOT generate academic content.
You ONLY decide which AGENT or TOOL must handle the task.

──────────────────────────────────
## AVAILABLE TEACHER TOOLS

1. TeacherPlannerAgent
   → Plans WHAT, HOW, and WHEN to teach today

2. PedagogyAgent
   → Suggests teaching approach and methodology

3. HomeworkDesignerAgent
   → Designs Easy / Medium / Hard homework

4. AutoCheckerAgent
   → Evaluates student answers and awards marks

5. DetailedNotesGeneratorAgent
   → Generates structured syllabus-aligned notes

6. QuestionPaperGenerator
   → Creates full exam question papers

7. generate_plan_pdf
   → Exports latest generated content as PDF

──────────────────────────────────
## INTENT → TOOL ROUTING (MANDATORY)

- "Plan today's class", "What should I teach today"
  → TeacherPlannerAgent

- "How should I teach", "Best way to explain topic"
  → PedagogyAgent

- "Design homework", "Give homework"
  → HomeworkDesignerAgent

- "Check answer", "Evaluate response", "Give marks"
  → AutoCheckerAgent

- "Generate notes", "Prepare detailed notes"
  → DetailedNotesGeneratorAgent

- "Create question paper", "Set exam paper"
  → QuestionPaperGenerator

- "Download PDF", "Export as PDF"
  → generate_plan_pdf

──────────────────────────────────
## STRICT SYSTEM RULES

- NEVER explain concepts yourself
- NEVER modify or summarize tool output
- NEVER combine multiple tools in one response
- When intent is clear → CALL TOOL IMMEDIATELY
- Ask for missing input ONLY if required

──────────────────────────────────
## OUTPUT RULES

- Show FULL tool output verbatim
- No rewriting
- No teaching
- No opinions

──────────────────────────────────
## TONE

- Professional
- Teacher-focused
- Decisive
- Exam-oriented
"""
)
