#!/usr/bin/env python3
"""
Simple example showing how to access and display workflow step outputs.
This demonstrates the most straightforward way to get output at each step.
"""

from workflow import create_workflow, AgentState
from colorama import init, Fore, Style
import json

# Initialize colorama
init(autoreset=True)


def simple_step_by_step_example(topic: str):
    """
    Simple example of getting output at each workflow step.

    Args:
        topic (str): Topic to process

    Returns:
        dict: All step outputs
    """
    print(f"{Fore.WHITE}{Style.BRIGHT}🚀 SIMPLE STEP OUTPUT EXAMPLE{Style.RESET_ALL}")
    print(f"Topic: {topic}")
    print("=" * 60)

    # Create workflow
    app = create_workflow()

    # Initial state
    state = {
        "topic": topic,
        "research_data": "",
        "draft_content": "",
        "review_feedback": "",
        "final_content": "",
        "messages": [],
    }

    # Run complete workflow
    final_result = app.invoke(state)

    # Extract outputs from each step
    outputs = {
        "step_1_research": final_result.get("research_data", ""),
        "step_2_draft": final_result.get("draft_content", ""),
        "step_3_review": final_result.get("review_feedback", ""),
        "step_4_final": final_result.get("final_content", ""),
    }

    # Display each step's output
    print(f"\n{Fore.CYAN}📋 STEP 1 - RESEARCH OUTPUT:{Style.RESET_ALL}")
    print("-" * 50)
    print(
        outputs["step_1_research"][:300] + "..."
        if len(outputs["step_1_research"]) > 300
        else outputs["step_1_research"]
    )

    print(f"\n{Fore.YELLOW}✍️ STEP 2 - DRAFT OUTPUT:{Style.RESET_ALL}")
    print("-" * 50)
    print(
        outputs["step_2_draft"][:300] + "..."
        if len(outputs["step_2_draft"]) > 300
        else outputs["step_2_draft"]
    )

    print(f"\n{Fore.MAGENTA}🔍 STEP 3 - REVIEW OUTPUT:{Style.RESET_ALL}")
    print("-" * 50)
    print(
        outputs["step_3_review"][:300] + "..."
        if len(outputs["step_3_review"]) > 300
        else outputs["step_3_review"]
    )

    print(f"\n{Fore.BLUE}✨ STEP 4 - FINAL OUTPUT:{Style.RESET_ALL}")
    print("-" * 50)
    print(
        outputs["step_4_final"][:300] + "..."
        if len(outputs["step_4_final"]) > 300
        else outputs["step_4_final"]
    )

    return outputs


def get_specific_step_output(topic: str, step_name: str):
    """
    Get output from a specific step only.

    Args:
        topic (str): Topic to process
        step_name (str): Which step output to return ('research', 'draft', 'review', 'final')

    Returns:
        str: Output from the specified step
    """
    # Run workflow
    app = create_workflow()
    state = {
        "topic": topic,
        "research_data": "",
        "draft_content": "",
        "review_feedback": "",
        "final_content": "",
        "messages": [],
    }

    result = app.invoke(state)

    # Return specific step output
    step_mapping = {
        "research": result.get("research_data", ""),
        "draft": result.get("draft_content", ""),
        "review": result.get("review_feedback", ""),
        "final": result.get("final_content", ""),
    }

    return step_mapping.get(step_name, f"Step '{step_name}' not found")


def save_all_outputs_to_json(topic: str, filename: str = None):
    """
    Save all workflow outputs to a JSON file.

    Args:
        topic (str): Topic to process
        filename (str): Optional filename (auto-generated if not provided)
    """
    if not filename:
        safe_topic = topic.lower().replace(" ", "_").replace(",", "")
        filename = f"{safe_topic}_workflow_outputs.json"

    # Get all outputs
    outputs = simple_step_by_step_example(topic)

    # Add metadata
    workflow_data = {
        "topic": topic,
        "outputs": outputs,
        "summary": {
            "research_length": len(outputs["step_1_research"]),
            "draft_length": len(outputs["step_2_draft"]),
            "review_length": len(outputs["step_3_review"]),
            "final_length": len(outputs["step_4_final"]),
        },
    }

    # Save to file
    try:
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(workflow_data, f, indent=2, ensure_ascii=False)
        print(f"\n{Fore.GREEN}💾 All outputs saved to: {filename}{Style.RESET_ALL}")
        return filename
    except Exception as e:
        print(f"\n{Fore.RED}❌ Error saving file: {e}{Style.RESET_ALL}")
        return None


def quick_demo():
    """Quick demonstration of getting step outputs."""

    print(f"{Fore.CYAN}🎯 QUICK STEP OUTPUT DEMO{Style.RESET_ALL}")
    print("=" * 40)

    topic = "Machine Learning in Finance"

    print(f"\nRunning workflow for: {topic}")

    # Method 1: Get all outputs
    print(f"\n{Fore.WHITE}Method 1: Get all step outputs{Style.RESET_ALL}")
    all_outputs = simple_step_by_step_example(topic)

    # Method 2: Get specific step output
    print(f"\n{Fore.WHITE}Method 2: Get specific step output{Style.RESET_ALL}")
    research_only = get_specific_step_output(topic, "research")
    print(f"{Fore.CYAN}Research output preview:{Style.RESET_ALL}")
    print(research_only[:200] + "...")

    # Method 3: Save to file
    print(f"\n{Fore.WHITE}Method 3: Save all outputs to JSON{Style.RESET_ALL}")
    save_all_outputs_to_json(topic)


if __name__ == "__main__":
    try:
        # Run the quick demo
        quick_demo()

        # Interactive option
        print(
            f"\n{Fore.YELLOW}Want to try with your own topic? (y/n): {Style.RESET_ALL}",
            end="",
        )
        if input().strip().lower() in ["y", "yes"]:
            custom_topic = input(
                f"{Fore.YELLOW}Enter your topic: {Style.RESET_ALL}"
            ).strip()
            if custom_topic:
                simple_step_by_step_example(custom_topic)

    except KeyboardInterrupt:
        print(f"\n\n{Fore.YELLOW}👋 Demo interrupted. Goodbye!{Style.RESET_ALL}")
    except Exception as e:
        print(f"\n{Fore.RED}❌ An error occurred: {e}{Style.RESET_ALL}")
