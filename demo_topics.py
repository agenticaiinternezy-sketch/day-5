from workflow import run_workflow
import time

def demo_multiple_topics():
    """Demonstrate the workflow with multiple topics."""
    
    topics = [
        "Sustainable Energy Solutions",
        "Future of Remote Work",
        "Quantum Computing Basics",
        "Blockchain in Supply Chain Management"
    ]
    
    print("🌟 MULTI-TOPIC DEMONSTRATION")
    print("=" * 80)
    
    for i, topic in enumerate(topics, 1):
        print(f"\\n📝 PROCESSING TOPIC {i}/{len(topics)}")
        print(f"Topic: {topic}")
        print("-" * 60)
        
        # Run workflow
        result = run_workflow(topic)
        
        if result:
            print(f"✅ Successfully processed: {topic}")
            # Save result to file
            filename = f"output_{topic.lower().replace( , _)}.md"
            with open(filename, w) as f:
                f.write(f"# {topic}\\n\\n")
                f.write(result[final_content])
            print(f"📁 Saved to: {filename}")
        else:
            print(f"❌ Failed to process: {topic}")
        
        # Small delay between topics
        if i < len(topics):
            print("\\n⏳ Brief pause before next topic...")
            time.sleep(3)
    
    print("\\n🎉 ALL TOPICS COMPLETED!")

if __name__ == "__main__":
    demo_multiple_topics()

