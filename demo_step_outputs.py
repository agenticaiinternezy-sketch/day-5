#!/usr/bin/env python3
"""
Demo script showing step-by-step workflow outputs.
This script demonstrates how to capture and display outputs at each step of the workflow.
"""

from workflow import create_workflow, AgentState
from colorama import init, Fore, Style
import json
from datetime import datetime

# Initialize colorama
init(autoreset=True)


def run_step_by_step_demo(topic: str, save_outputs: bool = True):
    """
    Run the workflow step by step and capture outputs at each stage.

    Args:
        topic (str): The topic to process
        save_outputs (bool): Whether to save outputs to files

    Returns:
        dict: Complete results from all steps
    """
    print(f"{Fore.WHITE}{Style.BRIGHT}🔍 STEP-BY-STEP WORKFLOW DEMO{Style.RESET_ALL}")
    print(f"Topic: {topic}")
    print("=" * 80)

    # Initialize workflow and state
    app = create_workflow()
    initial_state = {
        "topic": topic,
        "research_data": "",
        "draft_content": "",
        "review_feedback": "",
        "final_content": "",
        "messages": [],
    }

    # Track outputs for each step
    step_outputs = {}

    print(f"\n{Fore.CYAN}📋 INITIAL STATE:{Style.RESET_ALL}")
    print(f"Topic: {initial_state['topic']}")
    print("-" * 40)

    # Run workflow and capture intermediate states
    config = {"configurable": {"thread_id": "demo"}}

    # We'll invoke the workflow completely but show each step's output
    result = app.invoke(initial_state, config)

    # Extract and display outputs from each step
    step_outputs["initial"] = initial_state
    step_outputs["research"] = {
        "step": "Research",
        "input": topic,
        "output": result.get("research_data", ""),
        "timestamp": datetime.now().isoformat(),
    }
    step_outputs["draft"] = {
        "step": "Writing",
        "input": result.get("research_data", ""),
        "output": result.get("draft_content", ""),
        "timestamp": datetime.now().isoformat(),
    }
    step_outputs["review"] = {
        "step": "Review",
        "input": result.get("draft_content", ""),
        "output": result.get("review_feedback", ""),
        "timestamp": datetime.now().isoformat(),
    }
    step_outputs["final"] = {
        "step": "Formatting",
        "input": {
            "draft": result.get("draft_content", ""),
            "feedback": result.get("review_feedback", ""),
        },
        "output": result.get("final_content", ""),
        "timestamp": datetime.now().isoformat(),
    }

    # Display detailed step outputs
    display_step_outputs(step_outputs)

    # Save outputs if requested
    if save_outputs:
        save_step_outputs_to_files(topic, step_outputs)

    return step_outputs, result


def display_step_outputs(step_outputs: dict):
    """Display formatted outputs for each step."""

    print(f"\n{Fore.WHITE}{Style.BRIGHT}📊 DETAILED STEP OUTPUTS{Style.RESET_ALL}")
    print("=" * 80)

    # Research Step
    if "research" in step_outputs:
        print(f"\n{Fore.CYAN}🔍 STEP 1: RESEARCH{Style.RESET_ALL}")
        print(f"Timestamp: {step_outputs['research']['timestamp']}")
        print("-" * 60)
        research_output = step_outputs["research"]["output"]
        print(f"Output Length: {len(research_output)} characters")
        print(f"Preview: {research_output[:200]}...")
        print("-" * 60)

    # Writing Step
    if "draft" in step_outputs:
        print(f"\n{Fore.YELLOW}✍️ STEP 2: WRITING{Style.RESET_ALL}")
        print(f"Timestamp: {step_outputs['draft']['timestamp']}")
        print("-" * 60)
        draft_output = step_outputs["draft"]["output"]
        print(f"Output Length: {len(draft_output)} characters")
        print(f"Preview: {draft_output[:200]}...")
        print("-" * 60)

    # Review Step
    if "review" in step_outputs:
        print(f"\n{Fore.MAGENTA}🔍 STEP 3: REVIEW{Style.RESET_ALL}")
        print(f"Timestamp: {step_outputs['review']['timestamp']}")
        print("-" * 60)
        review_output = step_outputs["review"]["output"]
        print(f"Output Length: {len(review_output)} characters")
        print(f"Preview: {review_output[:200]}...")
        print("-" * 60)

    # Final Step
    if "final" in step_outputs:
        print(f"\n{Fore.BLUE}✨ STEP 4: FINAL FORMATTING{Style.RESET_ALL}")
        print(f"Timestamp: {step_outputs['final']['timestamp']}")
        print("-" * 60)
        final_output = step_outputs["final"]["output"]
        print(f"Output Length: {len(final_output)} characters")
        print(f"Preview: {final_output[:200]}...")
        print("-" * 60)


def save_step_outputs_to_files(topic: str, step_outputs: dict):
    """Save each step's output to separate files."""

    # Create safe filename base
    safe_topic = topic.lower().replace(" ", "_").replace(",", "").replace(".", "")
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    try:
        # Save research output
        if "research" in step_outputs:
            filename = f"{safe_topic}_01_research_{timestamp}.md"
            with open(filename, "w", encoding="utf-8") as f:
                f.write(f"# Research Output: {topic}\n\n")
                f.write(f"**Timestamp:** {step_outputs['research']['timestamp']}\n\n")
                f.write("## Research Data\n\n")
                f.write(step_outputs["research"]["output"])
            print(f"{Fore.GREEN}💾 Research saved to: {filename}{Style.RESET_ALL}")

        # Save draft content
        if "draft" in step_outputs:
            filename = f"{safe_topic}_02_draft_{timestamp}.md"
            with open(filename, "w", encoding="utf-8") as f:
                f.write(f"# Draft Content: {topic}\n\n")
                f.write(f"**Timestamp:** {step_outputs['draft']['timestamp']}\n\n")
                f.write("## Draft Article\n\n")
                f.write(step_outputs["draft"]["output"])
            print(f"{Fore.GREEN}💾 Draft saved to: {filename}{Style.RESET_ALL}")

        # Save review feedback
        if "review" in step_outputs:
            filename = f"{safe_topic}_03_review_{timestamp}.md"
            with open(filename, "w", encoding="utf-8") as f:
                f.write(f"# Review Feedback: {topic}\n\n")
                f.write(f"**Timestamp:** {step_outputs['review']['timestamp']}\n\n")
                f.write("## Review Comments\n\n")
                f.write(step_outputs["review"]["output"])
            print(f"{Fore.GREEN}💾 Review saved to: {filename}{Style.RESET_ALL}")

        # Save final content
        if "final" in step_outputs:
            filename = f"{safe_topic}_04_final_{timestamp}.md"
            with open(filename, "w", encoding="utf-8") as f:
                f.write(f"# Final Content: {topic}\n\n")
                f.write(f"**Timestamp:** {step_outputs['final']['timestamp']}\n\n")
                f.write("## Final Article\n\n")
                f.write(step_outputs["final"]["output"])
            print(f"{Fore.GREEN}💾 Final content saved to: {filename}{Style.RESET_ALL}")

        # Save complete workflow data as JSON
        json_filename = f"{safe_topic}_complete_workflow_{timestamp}.json"
        with open(json_filename, "w", encoding="utf-8") as f:
            json.dump(step_outputs, f, indent=2, ensure_ascii=False)
        print(
            f"{Fore.GREEN}💾 Complete workflow data saved to: {json_filename}{Style.RESET_ALL}"
        )

    except Exception as e:
        print(f"{Fore.RED}❌ Error saving files: {e}{Style.RESET_ALL}")


def show_full_step_output(step_outputs: dict, step_name: str):
    """Show the complete output for a specific step."""

    if step_name not in step_outputs:
        print(f"{Fore.RED}❌ Step '{step_name}' not found{Style.RESET_ALL}")
        return

    step = step_outputs[step_name]
    print(
        f"\n{Fore.WHITE}{Style.BRIGHT}📋 COMPLETE OUTPUT FOR: {step['step']}{Style.RESET_ALL}"
    )
    print(f"Timestamp: {step['timestamp']}")
    print("=" * 80)
    print(step["output"])
    print("=" * 80)


def interactive_step_demo():
    """Interactive demo allowing users to explore step outputs."""

    print(f"{Fore.CYAN}🎯 INTERACTIVE STEP-BY-STEP DEMO{Style.RESET_ALL}")
    print("=" * 60)

    # Get topic from user
    topic = input(f"{Fore.YELLOW}💡 Enter a topic: {Style.RESET_ALL}").strip()

    if not topic:
        print(f"{Fore.RED}⚠️ No topic provided. Exiting.{Style.RESET_ALL}")
        return

    # Ask about saving
    save = (
        input(f"{Fore.CYAN}💾 Save step outputs to files? (y/n): {Style.RESET_ALL}")
        .strip()
        .lower()
    )
    save_outputs = save in ["y", "yes", "1", "true"]

    # Run the demo
    step_outputs, result = run_step_by_step_demo(topic, save_outputs)

    # Interactive exploration
    while True:
        print(f"\n{Fore.WHITE}🔍 EXPLORE OUTPUTS:{Style.RESET_ALL}")
        print("1. Show research output")
        print("2. Show draft output")
        print("3. Show review output")
        print("4. Show final output")
        print("5. Show all previews again")
        print("6. Exit")

        choice = input(
            f"\n{Fore.YELLOW}Choose an option (1-6): {Style.RESET_ALL}"
        ).strip()

        if choice == "1":
            show_full_step_output(step_outputs, "research")
        elif choice == "2":
            show_full_step_output(step_outputs, "draft")
        elif choice == "3":
            show_full_step_output(step_outputs, "review")
        elif choice == "4":
            show_full_step_output(step_outputs, "final")
        elif choice == "5":
            display_step_outputs(step_outputs)
        elif choice == "6":
            print(f"{Fore.GREEN}👋 Thanks for exploring the workflow!{Style.RESET_ALL}")
            break
        else:
            print(f"{Fore.RED}⚠️ Invalid choice. Please select 1-6.{Style.RESET_ALL}")


if __name__ == "__main__":
    try:
        interactive_step_demo()
    except KeyboardInterrupt:
        print(f"\n\n{Fore.YELLOW}👋 Demo interrupted. Goodbye!{Style.RESET_ALL}")
    except Exception as e:
        print(f"\n{Fore.RED}❌ An error occurred: {e}{Style.RESET_ALL}")
