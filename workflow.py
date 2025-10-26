# Multi-Agent Workflow using LangGraph and Gemini API

import os
from typing import TypedDict, Annotated, List
from dotenv import load_dotenv
import operator
from colorama import init, Fore, Style
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.graph import StateGraph, START, END

# Initialize
init(autoreset=True)
load_dotenv()

# Initialize Gemini
llm = ChatGoogleGenerativeAI(
    model="gemini-2.0-flash",
    google_api_key=os.getenv("GOOGLE_API_KEY"),
    temperature=0.7,
)


# State definition
class AgentState(TypedDict):
    topic: str
    research_data: str
    draft_content: str
    review_feedback: str
    final_content: str
    messages: Annotated[List[str], operator.add]


# Agent 1: Researcher
def researcher_agent(state: AgentState) -> AgentState:
    print(f"{Fore.CYAN}🔍 RESEARCHER WORKING...{Style.RESET_ALL}")
    topic = state["topic"]
    prompt = f"Research {topic}. Provide key concepts, facts, trends, and examples."
    response = llm.invoke(prompt)

    # Display research output
    print(f"{Fore.GREEN}✅ Research completed{Style.RESET_ALL}")
    print(f"{Fore.WHITE}📋 RESEARCH OUTPUT:{Style.RESET_ALL}")
    print("-" * 60)
    print(
        response.content[:500] + "..."
        if len(response.content) > 500
        else response.content
    )
    print("-" * 60)
    print()

    return {
        **state,
        "research_data": response.content,
        "messages": ["Research completed"],
    }


# Agent 2: Writer
def writer_agent(state: AgentState) -> AgentState:
    print(f"{Fore.YELLOW}✍️ WRITER WORKING...{Style.RESET_ALL}")
    topic = state["topic"]
    research = state["research_data"]
    prompt = f"Write an article about {topic} based on: {research}"
    response = llm.invoke(prompt)

    # Display draft content
    print(f"{Fore.GREEN}✅ Article written{Style.RESET_ALL}")
    print(f"{Fore.WHITE}📝 DRAFT CONTENT:{Style.RESET_ALL}")
    print("-" * 60)
    print(
        response.content[:500] + "..."
        if len(response.content) > 500
        else response.content
    )
    print("-" * 60)
    print()

    return {**state, "draft_content": response.content, "messages": ["Article written"]}


# Agent 3: Reviewer
def reviewer_agent(state: AgentState) -> AgentState:
    print(f"{Fore.MAGENTA}🔍 REVIEWER WORKING...{Style.RESET_ALL}")
    draft = state["draft_content"]
    prompt = f"Review this article and provide feedback: {draft}"
    response = llm.invoke(prompt)

    # Display review feedback
    print(f"{Fore.GREEN}✅ Review completed{Style.RESET_ALL}")
    print(f"{Fore.WHITE}🔍 REVIEW FEEDBACK:{Style.RESET_ALL}")
    print("-" * 60)
    print(
        response.content[:500] + "..."
        if len(response.content) > 500
        else response.content
    )
    print("-" * 60)
    print()

    return {
        **state,
        "review_feedback": response.content,
        "messages": ["Review completed"],
    }


# Agent 4: Formatter
def formatter_agent(state: AgentState) -> AgentState:
    print(f"{Fore.BLUE}📝 FORMATTER WORKING...{Style.RESET_ALL}")
    draft = state["draft_content"]
    feedback = state["review_feedback"]
    prompt = f"Create final version incorporating feedback. Draft: {draft} Feedback: {feedback}"
    response = llm.invoke(prompt)

    # Display final formatted content
    print(f"{Fore.GREEN}✅ Formatting completed{Style.RESET_ALL}")
    print(f"{Fore.WHITE}✨ FINAL FORMATTED CONTENT:{Style.RESET_ALL}")
    print("-" * 60)
    print(
        response.content[:500] + "..."
        if len(response.content) > 500
        else response.content
    )
    print("-" * 60)
    print()

    return {
        **state,
        "final_content": response.content,
        "messages": ["Final content ready"],
    }


# Build workflow
def create_workflow():
    workflow = StateGraph(AgentState)
    workflow.add_node("researcher", researcher_agent)
    workflow.add_node("writer", writer_agent)
    workflow.add_node("reviewer", reviewer_agent)
    workflow.add_node("formatter", formatter_agent)

    workflow.add_edge(START, "researcher")
    workflow.add_edge("researcher", "writer")
    workflow.add_edge("writer", "reviewer")
    workflow.add_edge("reviewer", "formatter")
    workflow.add_edge("formatter", END)

    from IPython.display import Image, display
    try:
        display(Image(workflow.get_graph().draw_mermaid_png()))
    except Exception:
        pass
    return workflow.compile()


def run_workflow(topic: str):
    print(f"{Fore.WHITE}{Style.BRIGHT}🚀 MULTI-AGENT WORKFLOW{Style.RESET_ALL}")
    print(f"Topic: {topic}")
    print("=" * 60)

    app = create_workflow()
    initial_state = {
        "topic": topic,
        "research_data": "",
        "draft_content": "",
        "review_feedback": "",
        "final_content": "",
        "messages": [],
    }

    result = app.invoke(initial_state)

    print("\\n" + "=" * 60)
    print(f"{Fore.WHITE}{Style.BRIGHT}🎉 WORKFLOW COMPLETED!{Style.RESET_ALL}")
    print(f"{Fore.WHITE}📄 COMPLETE FINAL CONTENT:{Style.RESET_ALL}")
    print("=" * 60)
    print(result["final_content"])
    print("=" * 60)
    return result


# Function to show full outputs without truncation
def show_full_workflow_output(result: dict):
    """Display the complete output from each step of the workflow."""
    print(f"\n{Fore.CYAN}{Style.BRIGHT}📊 COMPLETE WORKFLOW OUTPUTS{Style.RESET_ALL}")
    print("=" * 80)

    # Research Output
    if result.get("research_data"):
        print(f"\n{Fore.CYAN}🔍 FULL RESEARCH OUTPUT:{Style.RESET_ALL}")
        print("-" * 80)
        print(result["research_data"])
        print("-" * 80)

    # Draft Content
    if result.get("draft_content"):
        print(f"\n{Fore.YELLOW}✍️ FULL DRAFT CONTENT:{Style.RESET_ALL}")
        print("-" * 80)
        print(result["draft_content"])
        print("-" * 80)

    # Review Feedback
    if result.get("review_feedback"):
        print(f"\n{Fore.MAGENTA}🔍 FULL REVIEW FEEDBACK:{Style.RESET_ALL}")
        print("-" * 80)
        print(result["review_feedback"])
        print("-" * 80)

    # Final Content
    if result.get("final_content"):
        print(f"\n{Fore.BLUE}✨ FULL FINAL CONTENT:{Style.RESET_ALL}")
        print("-" * 80)
        print(result["final_content"])
        print("-" * 80)


# Enhanced run function with option to show full outputs
def run_workflow_with_full_output(topic: str, show_full: bool = False):
    """Run workflow and optionally show full outputs at each step."""
    result = run_workflow(topic)

    if show_full:
        show_full_workflow_output(result)

    return result


if __name__ == "__main__":
    run_workflow_with_full_output(
        "Artificial Intelligence in Healthcare", show_full=True
    )
