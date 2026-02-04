# Multi-Agent Framework - Quick Reference

## 🚀 Quick Start (30 seconds)

### 1. Create Project Plan
```markdown
# project-plan.md

## Agent 1: [Role Name]
- Task description 1
- Task description 2
- Task description 3

## Agent 2: [Another Role]
- Different task 1
- Different task 2
```

### 2. Create Execution Script
```python
# run_orchestration.py
import asyncio
from multi_agent_framework import MultiAgentFramework

async def handler(task, agent):
    print(f"Working on: {task.description}")
    # Your logic here
    return "Completed"

async def main():
    framework = MultiAgentFramework(verbose=True)
    framework.load_from_markdown('project-plan.md')
    framework.register_task_handler(r'pattern', handler)
    await framework.run_all_parallel()
    framework.print_summary()

asyncio.run(main())
```

### 3. Run
```bash
python run_orchestration.py
```

---

## 📋 Core Concepts

### Framework Class
```python
framework = MultiAgentFramework(verbose=True)
```

### Loading Agents
```python
# From markdown file
framework.load_from_markdown('project-plan.md')

# Programmatically
agent = Agent(role="Developer")
agent.add_task("Build feature")
framework.agents.append(agent)
```

### Task Handlers
```python
async def my_handler(task: Task, agent: Agent) -> Any:
    """
    task.description - What to do
    agent.role - Who is doing it
    agent.metadata - Custom data
    """
    # Your implementation
    result = await do_work()
    return result

# Register with regex pattern
framework.register_task_handler(r'build|create|implement', my_handler)
```

### Execution Modes

**Parallel** (fastest):
```python
await framework.run_all_parallel()
```

**Sequential** (safest):
```python
await framework.run_all_sequential()
```

**Custom Phased**:
```python
# Phase 1: Foundation
await framework._execute_agent(framework.agents[0])

# Phase 2: Parallel work
await asyncio.gather(
    framework._execute_agent(framework.agents[1]),
    framework._execute_agent(framework.agents[2])
)

# Phase 3: Finalization
await framework._execute_agent(framework.agents[3])
```

---

## 🎯 Pattern Matching

### Common Patterns

**Data Operations**:
```python
framework.register_task_handler(r'fetch|download|get|retrieve', fetch_handler)
framework.register_task_handler(r'save|store|write|export', save_handler)
framework.register_task_handler(r'load|read|import', load_handler)
```

**Processing**:
```python
framework.register_task_handler(r'process|transform|clean|validate', process_handler)
framework.register_task_handler(r'analyze|calculate|compute', analyze_handler)
```

**Development**:
```python
framework.register_task_handler(r'build|create|implement|code', build_handler)
framework.register_task_handler(r'test|validate|verify|check', test_handler)
framework.register_task_handler(r'deploy|publish|release', deploy_handler)
```

**Documentation**:
```python
framework.register_task_handler(r'document|write.*doc|readme', doc_handler)
framework.register_task_handler(r'report|generate.*report', report_handler)
```

### Pattern Tips
- Use `|` for alternatives: `build|create|make`
- Case-insensitive by default
- Matches anywhere in task description
- First matching pattern wins

---

## 💡 Handler Examples

### File Operations
```python
async def file_handler(task: Task, agent: Agent) -> str:
    from pathlib import Path
    
    # Extract filename from task description
    # e.g., "Save data to output.json"
    filename = extract_filename(task.description)
    
    # Do file operation
    Path(filename).write_text(data)
    
    return f"Saved to {filename}"
```

### API Calls
```python
async def api_handler(task: Task, agent: Agent) -> dict:
    import aiohttp
    
    url = extract_url(task.description)
    
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as response:
            data = await response.json()
    
    return data
```

### Command Execution
```python
async def command_handler(task: Task, agent: Agent) -> str:
    import subprocess
    
    cmd = extract_command(task.description)
    
    result = subprocess.run(
        cmd.split(),
        capture_output=True,
        text=True
    )
    
    return result.stdout
```

### Database Operations
```python
async def db_handler(task: Task, agent: Agent) -> int:
    import asyncpg
    
    conn = await asyncpg.connect('postgresql://...')
    
    result = await conn.fetch('SELECT * FROM table')
    
    await conn.close()
    
    return len(result)
```

---

## 📊 Results & Logging

### Get Summary
```python
summary = framework.get_summary()
# {
#   'total_agents': 3,
#   'total_tasks': 12,
#   'completed': 10,
#   'failed': 2,
#   'pending': 0,
#   'success_rate': '83.3%'
# }
```

### Print Summary
```python
framework.print_summary()
# ============================================================
# EXECUTION SUMMARY
# ============================================================
# Total Agents: 3
# Total Tasks: 12
# [OK] Completed: 10
# [FAIL] Failed: 2
# [PENDING] Pending: 0
# Success Rate: 83.3%
# ============================================================
```

### Save Log
```python
framework.save_log('execution_log.json')
# Creates detailed JSON log with:
# - All agents and their tasks
# - Execution timeline
# - Results and errors
# - Duration for each task
```

---

## 🏗️ Project Plan Format

### Basic Structure
```markdown
# Project: Your Project Name

## Agent 1: Role Name
- Task description (action verb + details)
- Another task
- More tasks

## Agent 2: Another Role
- Different tasks
- More tasks
```

### Best Practices

**Good Task Descriptions** (specific, actionable):
```markdown
## Agent 1: Backend Developer
- Create user authentication API endpoint
- Implement JWT token validation
- Add password reset functionality
```

**Bad Task Descriptions** (vague):
```markdown
## Agent 1: Backend Developer
- Do backend stuff
- Make it work
- Fix things
```

**Use Action Verbs**:
- Build, Create, Implement, Write
- Fetch, Download, Retrieve, Get
- Process, Transform, Clean, Validate
- Test, Verify, Check, Validate
- Deploy, Publish, Release

---

## 🎨 Agent Design Patterns

### Web Application
```markdown
## Agent 1: Frontend Developer
- Build React components
- Implement responsive design
- Connect to API endpoints

## Agent 2: Backend Developer
- Create REST API
- Implement business logic
- Database operations

## Agent 3: Database Manager
- Design schema
- Create migrations
- Optimize queries

## Agent 4: Testing Engineer
- Write unit tests
- Integration tests
- E2E tests
```

### Data Pipeline
```markdown
## Agent 1: Data Collector
- Fetch from API sources
- Read CSV files
- Validate input data

## Agent 2: Data Processor
- Clean and normalize
- Apply transformations
- Enrich with external data

## Agent 3: Data Loader
- Save to database
- Generate reports
- Update dashboards
```

### CLI Tool
```markdown
## Agent 1: Core Logic
- Implement main functionality
- Handle arguments
- Process input

## Agent 2: Interface Designer
- Create command structure
- Add help text
- Implement output formatting

## Agent 3: Testing & Validation
- Write tests
- Validate edge cases
- Performance testing
```

---

## ⚡ Performance Tips

### Use Async/Await
```python
# Good - Non-blocking
async def handler(task, agent):
    data = await fetch_data()  # Other tasks can run
    result = await process_data(data)
    return result

# Bad - Blocking
def handler(task, agent):
    data = fetch_data()  # Blocks everything
    result = process_data(data)
    return result
```

### Parallel for I/O
```python
# I/O-bound tasks (API, files, DB) - use parallel
await framework.run_all_parallel()
```

### Sequential for Dependencies
```python
# Tasks with dependencies - use sequential
await framework.run_all_sequential()
```

### Phased for Complex
```python
# Complex workflows - use phased
# Database first
await framework._execute_agent(db_agent)

# Then API and UI in parallel
await asyncio.gather(
    framework._execute_agent(api_agent),
    framework._execute_agent(ui_agent)
)
```

---

## 🔧 Error Handling

### In Handlers
```python
async def safe_handler(task: Task, agent: Agent) -> str:
    try:
        result = await risky_operation()
        return result
    except SpecificError as e:
        # Handle gracefully
        return f"Handled error: {e}"
    except Exception as e:
        # Framework will catch and log
        raise
```

### Check Results
```python
# After execution
for agent in framework.agents:
    for task in agent.tasks:
        if task.status == TaskStatus.FAILED:
            print(f"Failed: {task.description}")
            print(f"Error: {task.error}")
```

---

## 📦 Complete Example

```python
import asyncio
from pathlib import Path
from multi_agent_framework import MultiAgentFramework, Task, Agent

# Handlers
async def build_handler(task: Task, agent: Agent) -> str:
    print(f"[BUILD] {task.description}")
    await asyncio.sleep(1)  # Simulate work
    return f"Built: {task.description}"

async def test_handler(task: Task, agent: Agent) -> str:
    print(f"[TEST] {task.description}")
    await asyncio.sleep(0.5)
    return f"Tested: {task.description}"

async def deploy_handler(task: Task, agent: Agent) -> str:
    print(f"[DEPLOY] {task.description}")
    await asyncio.sleep(0.3)
    return f"Deployed: {task.description}"

async def main():
    # Initialize
    framework = MultiAgentFramework(verbose=True)
    
    # Load plan
    framework.load_from_markdown('project-plan.md')
    
    # Register handlers
    framework.register_task_handler(r'build|create|implement', build_handler)
    framework.register_task_handler(r'test|validate|verify', test_handler)
    framework.register_task_handler(r'deploy|publish|release', deploy_handler)
    
    # Execute
    print("\n>>> Starting orchestration...\n")
    await framework.run_all_parallel()
    
    # Results
    framework.print_summary()
    framework.save_log('execution_log.json')
    
    print("\n>>> Orchestration complete!")

if __name__ == "__main__":
    asyncio.run(main())
```

---

## 🎯 Quick Checklist

Before running:
- [ ] Created `project-plan.md` with clear tasks
- [ ] Defined handlers for each task type
- [ ] Registered handlers with appropriate patterns
- [ ] Chose execution strategy (parallel/sequential/phased)
- [ ] Added error handling in handlers

After running:
- [ ] Check `framework.print_summary()` for results
- [ ] Review `execution_log.json` for details
- [ ] Validate all tasks completed successfully
- [ ] Check for any failed tasks and errors

---

## 📚 See Also

- `README.md` - Full documentation
- `USE_CASES.md` - Real-world examples
- `ORCHESTRATOR_GUIDE.md` - AI orchestrator patterns
- `PERFORMANCE_GUIDE.md` - Optimization tips
