from workflow import create_workflow
from colorama import Fore, Style, init

init(autoreset=True)

def visualize_workflow():
    """Visualize the workflow structure."""
    
    print(f"{Fore.CYAN}🏗️  MULTI-AGENT WORKFLOW ARCHITECTURE{Style.RESET_ALL}")
    print("=" * 70)
    
    print(f"""
{Fore.WHITE}📊 WORKFLOW STRUCTURE:{Style.RESET_ALL}
    
{Fore.GREEN}START{Style.RESET_ALL}
  ⬇️
{Fore.CYAN}🔍 RESEARCHER AGENT{Style.RESET_ALL}
  │ • Researches the topic
  │ • Gathers key concepts, facts, trends
  │ • Collects examples and case studies
  ⬇️
{Fore.YELLOW}✍️ WRITER AGENT{Style.RESET_ALL}
  │ • Creates engaging article (500-800 words)
  │ • Uses research data as foundation
  │ • Structures content with intro/body/conclusion
  ⬇️
{Fore.MAGENTA}🔍 REVIEWER AGENT{Style.RESET_ALL}
  │ • Reviews draft content
  │ • Evaluates clarity, structure, engagement
  │ • Provides constructive feedback
  ⬇️
{Fore.BLUE}📝 FORMATTER AGENT{Style.RESET_ALL}
  │ • Incorporates reviewer feedback
  │ • Applies proper markdown formatting
  │ • Creates final polished version
  ⬇️
{Fore.GREEN}END{Style.RESET_ALL}

{Fore.WHITE}🔄 DATA FLOW:{Style.RESET_ALL}

AgentState {{
    topic: str                    # Input topic
    research_data: str           # From Researcher
    draft_content: str           # From Writer  
    review_feedback: str         # From Reviewer
    final_content: str          # From Formatter
    messages: List[str]         # Progress tracking
}}

{Fore.WHITE}🛠️  TECHNOLOGIES USED:{Style.RESET_ALL}

• LangGraph: Workflow orchestration
• Gemini 2.0 Flash: Large language model
• Python TypedDict: Type-safe state management
• Colorama: Colored terminal output
• python-dotenv: Environment management

{Fore.WHITE}⚡ WORKFLOW BENEFITS:{Style.RESET_ALL}

✅ Specialized agents for specific tasks
✅ Sequential processing with state sharing
✅ Modular and extensible architecture
✅ Error handling and progress tracking
✅ Professional formatting and review process
    """)

def show_example_output():
    """Show what the output structure looks like."""
    
    print(f"{Fore.YELLOW}📋 EXAMPLE OUTPUT STRUCTURE:{Style.RESET_ALL}")
    print("-" * 50)
    
    example_result = {
        "topic": "Example Topic",
        "research_data": "Comprehensive research findings...",
        "draft_content": "Well-written article draft...", 
        "review_feedback": "Constructive feedback and suggestions...",
        "final_content": "Final polished article with markdown formatting...",
        "messages": [
            "Researcher: Completed research on Example Topic",
            "Writer: Created draft content",
            "Reviewer: Provided feedback", 
            "Formatter: Created final content"
        ]
    }
    
    for key, value in example_result.items():
        if isinstance(value, list):
            print(f"{Fore.CYAN}{key}:{Style.RESET_ALL}")
            for item in value:
                print(f"  • {item}")
        else:
            preview = value[:50] + "..." if len(value) > 50 else value
            print(f"{Fore.CYAN}{key}:{Style.RESET_ALL} {preview}")

if __name__ == "__main__":
    visualize_workflow()
    print()
    show_example_output()

