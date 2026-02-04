"""
Quick Start Template - Simplified Multi-Agent Setup

This is a minimal template to get started quickly.
Just define your agents and handlers inline!
"""

import asyncio
from pathlib import Path
from multi_agent_framework import MultiAgentFramework, Task, Agent


# ============================================================================
# QUICK CONFIGURATION
# ============================================================================

# Define your agents and tasks directly here (or use project-plan.md)
AGENTS_CONFIG = [
    {
        "role": "Example Agent 1",
        "tasks": [
            "Fetch data from source",
            "Process the fetched data",
            "Save results to file"
        ]
    },
    {
        "role": "Example Agent 2",
        "tasks": [
            "Analyze processed data",
            "Generate summary report",
            "Send notification"
        ]
    }
]


# ============================================================================
# SIMPLE HANDLERS - Customize these for your use case
# ============================================================================

async def simple_handler(task: Task, agent: Agent) -> str:
    """
    A simple handler that handles all tasks.
    Replace this with your actual logic!
    """
    print(f"[{agent.role}] Working on: {task.description}")
    
    # Simulate work
    await asyncio.sleep(0.5)
    
    # TODO: Add your actual implementation here
    # Examples:
    # - API calls: response = await http_client.get(url)
    # - File operations: data = read_file(path)
    # - Database: result = await db.query(sql)
    # - Processing: result = process_data(input)
    
    result = f"Completed: {task.description}"
    
    return result


# ============================================================================
# MAIN EXECUTION
# ============================================================================

async def main():
    """Quick start main function"""
    
    print(">>> Multi-Agent System - Quick Start\n")
    
    # Initialize framework
    framework = MultiAgentFramework(verbose=True)
    
    # Option 1: Load from markdown file
    # framework.load_from_markdown('project-plan.md')
    
    # Option 2: Define agents programmatically (easier for quick start)
    for agent_config in AGENTS_CONFIG:
        agent = Agent(role=agent_config["role"])
        for task_desc in agent_config["tasks"]:
            agent.add_task(task_desc)
        framework.agents.append(agent)
    
    # Set up a simple default handler
    framework.set_default_handler(simple_handler)
    
    # Or register specific handlers:
    # framework.register_task_handler(r'fetch|download', fetch_handler)
    # framework.register_task_handler(r'process|clean', process_handler)
    # framework.register_task_handler(r'save|store', save_handler)
    
    # Run agents in parallel
    print("\n>>> Starting execution...\n")
    await framework.run_all_parallel()
    
    # Show results
    framework.print_summary()
    
    # Save log
    framework.save_log('execution_log.json')
    print("[LOG] Log saved to execution_log.json\n")


if __name__ == "__main__":
    asyncio.run(main())
