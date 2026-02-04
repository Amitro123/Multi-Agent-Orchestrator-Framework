"""
Multi-Agent System - Main Execution Script

This script demonstrates how to use the multi-agent framework with custom handlers.
Customize the handlers below to match your specific use case.
"""

import asyncio
import json
from pathlib import Path
from multi_agent_framework import MultiAgentFramework, Task, Agent


# ============================================================================
# CUSTOM TASK HANDLERS
# ============================================================================

async def fetch_data_handler(task: Task, agent: Agent) -> str:
    """
    Handler for data fetching tasks.
    Matches tasks containing: fetch, download, retrieve, get
    """
    print(f"[{agent.role}] Fetching data: {task.description}")
    
    # Simulate API call
    await asyncio.sleep(1)
    
    # Your actual implementation here
    # Example: response = await http_client.get(url)
    
    return f"Successfully fetched data for: {task.description}"


async def process_data_handler(task: Task, agent: Agent) -> str:
    """
    Handler for data processing tasks.
    Matches tasks containing: process, clean, validate, transform
    """
    print(f"[{agent.role}] Processing data: {task.description}")
    
    # Simulate processing
    await asyncio.sleep(1.5)
    
    # Your actual implementation here
    # Example: cleaned_data = clean_and_validate(raw_data)
    
    return f"Successfully processed: {task.description}"


async def analyze_data_handler(task: Task, agent: Agent) -> str:
    """
    Handler for data analysis tasks.
    Matches tasks containing: analyze, calculate, compute, statistics
    """
    print(f"[{agent.role}] Analyzing data: {task.description}")
    
    # Simulate analysis
    await asyncio.sleep(2)
    
    # Your actual implementation here
    # Example: stats = calculate_statistics(data)
    
    return f"Successfully analyzed: {task.description}"


async def save_data_handler(task: Task, agent: Agent) -> str:
    """
    Handler for saving/storing tasks.
    Matches tasks containing: save, store, write, export
    """
    print(f"[{agent.role}] Saving data: {task.description}")
    
    # Simulate saving
    await asyncio.sleep(0.5)
    
    # Your actual implementation here
    # Example: save_to_file(data, filepath)
    
    return f"Successfully saved: {task.description}"


async def generate_report_handler(task: Task, agent: Agent) -> str:
    """
    Handler for report generation tasks.
    Matches tasks containing: report, generate, create, compile
    """
    print(f"[{agent.role}] Generating report: {task.description}")
    
    # Simulate report generation
    await asyncio.sleep(1.5)
    
    # Your actual implementation here
    # Example: report = generate_pdf_report(data)
    
    return f"Successfully generated: {task.description}"


async def send_notification_handler(task: Task, agent: Agent) -> str:
    """
    Handler for notification/communication tasks.
    Matches tasks containing: send, email, notify, alert
    """
    print(f"[{agent.role}] Sending notification: {task.description}")
    
    # Simulate sending
    await asyncio.sleep(0.5)
    
    # Your actual implementation here
    # Example: send_email(recipient, subject, body)
    
    return f"Successfully sent: {task.description}"


async def default_handler(task: Task, agent: Agent) -> str:
    """
    Default handler for tasks that don't match any specific pattern.
    """
    print(f"[{agent.role}] Executing task: {task.description}")
    
    # Simulate generic task execution
    await asyncio.sleep(1)
    
    return f"Completed: {task.description}"


# ============================================================================
# MAIN EXECUTION
# ============================================================================

async def main():
    """Main execution function"""
    
    # Initialize framework
    print(">>> Initializing Multi-Agent Framework\n")
    framework = MultiAgentFramework(verbose=True)
    
    # Load project plan
    project_plan_path = Path(__file__).parent / "project-plan.md"
    
    if not project_plan_path.exists():
        print(f"[ERROR] Project plan not found at {project_plan_path}")
        print("Please create a project-plan.md file first!")
        return
    
    framework.load_from_markdown(str(project_plan_path))
    
    # Register task handlers with regex patterns
    print("\n>>> Registering task handlers...\n")
    
    framework.register_task_handler(
        r'fetch|download|retrieve|get',
        fetch_data_handler
    )
    
    framework.register_task_handler(
        r'process|clean|validate|transform',
        process_data_handler
    )
    
    framework.register_task_handler(
        r'analyze|calculate|compute|statistics',
        analyze_data_handler
    )
    
    framework.register_task_handler(
        r'save|store|write|export',
        save_data_handler
    )
    
    framework.register_task_handler(
        r'report|generate|create|compile',
        generate_report_handler
    )
    
    framework.register_task_handler(
        r'send|email|notify|alert',
        send_notification_handler
    )
    
    # Set default handler for unmatched tasks
    framework.set_default_handler(default_handler)
    
    # Choose execution mode
    print("\n" + "="*60)
    print("EXECUTION MODE")
    print("="*60)
    print("Choose execution mode:")
    print("1. Parallel (all agents run concurrently)")
    print("2. Sequential (agents run one after another)")
    print("="*60)
    
    # For automated execution, default to parallel
    # You can change this or make it interactive
    execution_mode = "parallel"  # or "sequential"
    
    print(f"\n>>> Running in {execution_mode.upper()} mode...\n")
    
    # Execute agents
    if execution_mode == "parallel":
        await framework.run_all_parallel()
    else:
        await framework.run_all_sequential()
    
    # Print summary
    framework.print_summary()
    
    # Save execution log
    log_path = Path(__file__).parent / "execution_log.json"
    framework.save_log(str(log_path))
    print(f"[LOG] Execution log saved to: {log_path}\n")


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n\n[WARNING] Execution interrupted by user")
    except Exception as e:
        print(f"\n\n[ERROR] {e}")
        import traceback
        traceback.print_exc()
