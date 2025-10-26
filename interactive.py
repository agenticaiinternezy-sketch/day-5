from workflow import run_workflow
from colorama import Fore, Style, init

init(autoreset=True)

def interactive_workflow():
    """Interactive version of the multi-agent workflow."""
    
    print(f"{Fore.CYAN}🤖 INTERACTIVE MULTI-AGENT CONTENT CREATOR{Style.RESET_ALL}")
    print("=" * 60)
    print("Enter a topic and watch 4 AI agents collaborate to create content!")
    print("Type quit to exit.")
    print()
    
    while True:
        # Get topic from user
        topic = input(f"{Fore.YELLOW}💡 Enter a topic: {Style.RESET_ALL}").strip()
        
        if topic.lower() in [quit, exit, q]:
            print(f"{Fore.GREEN}👋 Thanks for using the AI workflow! Goodbye!{Style.RESET_ALL}")
            break
        
        if not topic:
            print(f"{Fore.RED}⚠️ Please enter a valid topic.{Style.RESET_ALL}")
            continue
        
        # Ask if user wants to save output
        save_output = input(f"{Fore.CYAN}💾 Save output to file? (y/n): {Style.RESET_ALL}").strip().lower()
        
        print(f"\\n{Fore.BLUE}🚀 Starting workflow for: {topic}{Style.RESET_ALL}")
        print("=" * 60)
        
        # Run the workflow
        result = run_workflow(topic)
        
        if result and save_output in [y, yes]:
            filename = topic.lower().replace(" ", "_").replace(",", "") + "_content.md"
            try:
                with open(filename, w) as f:
                    f.write(f"# {topic}\\n\\n")
                    f.write(result[final_content])
                print(f"\\n{Fore.GREEN}💾 Content saved to: {filename}{Style.RESET_ALL}")
            except Exception as e:
                print(f"\\n{Fore.RED}❌ Error saving file: {e}{Style.RESET_ALL}")
        
        print(f"\\n{Fore.CYAN}{=*60}{Style.RESET_ALL}")
        print(f"{Fore.WHITE}Ready for next topic!{Style.RESET_ALL}\\n")

if __name__ == "__main__":
    try:
        interactive_workflow()
    except KeyboardInterrupt:
        print(f"\\n\\n{Fore.YELLOW}👋 Workflow interrupted. Goodbye!{Style.RESET_ALL}")
    except Exception as e:
        print(f"\\n{Fore.RED}❌ An error occurred: {e}{Style.RESET_ALL}")

