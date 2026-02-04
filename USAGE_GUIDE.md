# How to Use the Multi-Agent Orchestrator on Any Project

This guide walks you through applying the orchestrator framework to **your specific project**, step by step.

---

## 📋 Table of Contents

1. [Prerequisites](#prerequisites)
2. [Step-by-Step Guide](#step-by-step-guide)
3. [Project Type Templates](#project-type-templates)
4. [Common Scenarios](#common-scenarios)
5. [Troubleshooting](#troubleshooting)
6. [Advanced Usage](#advanced-usage)

---

## Prerequisites

### What You Need
- Python 3.8+ installed
- Your project directory
- 15 minutes of time

### What to Read First
1. **QUICK_REFERENCE.md** (5 min) - Framework basics
2. **AI_ORCHESTRATOR_TEMPLATE.md** (5 min) - Structured approach

---

## Step-by-Step Guide

### Step 1: Copy the Framework (2 min)

```bash
# Navigate to your project
cd /path/to/your/project

# Copy the framework file
cp /path/to/multi-agent-system/multi_agent_framework.py .

# Verify it's there
ls multi_agent_framework.py
```

### Step 2: Analyze Your Project (5 min)

Answer these questions:

**1. What type of project is this?**
- [ ] Web application (frontend + backend)
- [ ] API service
- [ ] CLI tool
- [ ] Data pipeline
- [ ] Python package/library
- [ ] Mobile app
- [ ] Other: ___________

**2. What's your tech stack?**
```
Language: _____________
Framework: _____________
Database: _____________
Other tools: _____________
```

**3. What's the current state?**
- What exists? _____________
- What's working? _____________
- What's missing? _____________

**4. What are your goals?**
1. _____________
2. _____________
3. _____________

### Step 3: Design Your Agents (10 min)

Based on your project type, choose 3-6 agents from the templates below or create custom ones.

**Agent Design Checklist**:
- [ ] Each agent has a clear domain
- [ ] Tasks are specific and actionable
- [ ] Agents can work independently (where possible)
- [ ] Total of 3-6 agents (not too few, not too many)

**Create `project-plan.md`**:

```markdown
# Project: [Your Project Name]

## Agent 1: [Role Name]
- [Specific task with action verb]
- [Another specific task]
- [More tasks]

## Agent 2: [Another Role]
- [Different tasks]
- [More tasks]

## Agent 3: [Third Role]
- [Tasks]
- [More tasks]

# Add 3-6 agents total
```

### Step 4: Choose Execution Strategy (3 min)

**Decision Tree**:

```
Do your tasks have dependencies?
├─ NO → Use PARALLEL (fastest)
│   await framework.run_all_parallel()
│
└─ YES → Do some tasks depend on others?
    ├─ ALL depend on previous → Use SEQUENTIAL (safest)
    │   await framework.run_all_sequential()
    │
    └─ SOME depend, SOME independent → Use PHASED (optimal)
        # Phase 1: Foundation
        await framework._execute_agent(agent_1)
        
        # Phase 2: Parallel work
        await asyncio.gather(
            framework._execute_agent(agent_2),
            framework._execute_agent(agent_3)
        )
```

**Quick Guide**:
- **API calls, file I/O, database queries** → Parallel
- **Database migration → API → UI** → Sequential or Phased
- **Complex workflows** → Phased

### Step 5: Implement Handlers (15 min)

Create `run_orchestration.py` with handlers specific to YOUR project:

```python
import asyncio
from pathlib import Path
from multi_agent_framework import MultiAgentFramework

# ============================================================================
# HANDLERS FOR YOUR PROJECT
# ============================================================================

async def agent_1_handler(task, agent):
    """
    Handler for [Agent 1 Role]
    Customize this for YOUR project's needs
    """
    print(f"[{agent.role}] {task.description}")
    
    # Example: File operation for YOUR project
    if "create" in task.description.lower():
        # YOUR file creation logic
        Path("your/path/file.txt").write_text("content")
        return "File created"
    
    # Example: Command for YOUR project
    elif "build" in task.description.lower():
        # YOUR build command
        import subprocess
        result = subprocess.run(["your", "build", "command"])
        return f"Build: {result.returncode == 0}"
    
    # Add more logic specific to YOUR project
    await asyncio.sleep(0.5)  # Simulate work
    return f"Completed: {task.description}"


async def agent_2_handler(task, agent):
    """Handler for Agent 2 - customize for YOUR project"""
    print(f"[{agent.role}] {task.description}")
    
    # YOUR implementation here
    
    await asyncio.sleep(0.5)
    return f"Completed: {task.description}"


async def agent_3_handler(task, agent):
    """Handler for Agent 3 - customize for YOUR project"""
    print(f"[{agent.role}] {task.description}")
    
    # YOUR implementation here
    
    await asyncio.sleep(0.5)
    return f"Completed: {task.description}"


# Add more handlers as needed

# ============================================================================
# MAIN ORCHESTRATION
# ============================================================================

async def main():
    print("\n" + "="*70)
    print(">>> ORCHESTRATING: [Your Project Name]")
    print("="*70)
    
    # Initialize framework
    framework = MultiAgentFramework(verbose=True)
    
    # Load your project plan
    framework.load_from_markdown('project-plan.md')
    
    # Register handlers with patterns that match YOUR tasks
    framework.register_task_handler(r'pattern1|keyword1', agent_1_handler)
    framework.register_task_handler(r'pattern2|keyword2', agent_2_handler)
    framework.register_task_handler(r'pattern3|keyword3', agent_3_handler)
    
    # Execute with YOUR chosen strategy
    print("\n>>> Starting orchestration...\n")
    
    # OPTION 1: Parallel (fastest)
    await framework.run_all_parallel()
    
    # OPTION 2: Sequential (safest)
    # await framework.run_all_sequential()
    
    # OPTION 3: Phased (optimal)
    # await framework._execute_agent(framework.agents[0])
    # await asyncio.gather(
    #     framework._execute_agent(framework.agents[1]),
    #     framework._execute_agent(framework.agents[2])
    # )
    
    # Results
    print("\n" + "="*70)
    print(">>> ORCHESTRATION COMPLETE")
    print("="*70)
    framework.print_summary()
    framework.save_log('orchestration_log.json')
    
    print("\n>>> All tasks completed!")

if __name__ == "__main__":
    asyncio.run(main())
```

### Step 6: Run and Monitor (5 min)

```bash
# Run orchestration
python run_orchestration.py

# Review results
cat orchestration_log.json

# Check summary
# (automatically printed at the end)
```

**What to Look For**:
- ✅ All tasks completed successfully
- ✅ No errors in the log
- ✅ Execution time is reasonable
- ✅ Results match expectations

---

## Project Type Templates

### Template 1: Web Application

**Use When**: Building a full-stack web app

```markdown
# project-plan.md

## Agent 1: Frontend Developer
- Build React/Vue components for [feature]
- Implement responsive design for [pages]
- Connect to API endpoints
- Add client-side validation

## Agent 2: Backend Developer
- Create REST API endpoints for [resource]
- Implement business logic for [feature]
- Add database operations
- Implement authentication

## Agent 3: Database Manager
- Design database schema for [entities]
- Create migration scripts
- Add indexes for performance
- Write seed data

## Agent 4: Testing Engineer
- Write unit tests for API
- Create integration tests
- Add E2E tests for [flows]
- Run test suite
```

**Handler Example**:
```python
async def frontend_handler(task, agent):
    if "component" in task.description.lower():
        # Create React component
        component_name = extract_name(task.description)
        Path(f"src/components/{component_name}.tsx").write_text(template)
        return f"Component created: {component_name}"
```

### Template 2: Data Pipeline

**Use When**: Processing, transforming, or moving data

```markdown
# project-plan.md

## Agent 1: Data Collector
- Fetch data from [API/source]
- Read CSV/JSON files from [location]
- Validate input data format
- Handle missing data

## Agent 2: Data Processor
- Clean and normalize [fields]
- Apply transformations for [logic]
- Enrich with external data from [source]
- Aggregate data by [dimension]

## Agent 3: Data Loader
- Save processed data to [database]
- Generate reports for [stakeholders]
- Update dashboards
- Archive raw data
```

**Handler Example**:
```python
async def collector_handler(task, agent):
    if "fetch" in task.description.lower():
        import aiohttp
        async with aiohttp.ClientSession() as session:
            async with session.get(api_url) as response:
                data = await response.json()
        return f"Fetched {len(data)} records"
```

### Template 3: CLI Tool

**Use When**: Building a command-line application

```markdown
# project-plan.md

## Agent 1: Core Logic
- Implement main functionality for [feature]
- Handle command-line arguments
- Process input from [source]
- Generate output to [destination]

## Agent 2: Interface Designer
- Create command structure
- Add help text and documentation
- Implement output formatting
- Add progress indicators

## Agent 3: Testing & Validation
- Write unit tests for core logic
- Test edge cases for [scenarios]
- Performance testing
- Validate error handling
```

**Handler Example**:
```python
async def core_handler(task, agent):
    if "implement" in task.description.lower():
        # Implement core functionality
        Path("src/core.py").write_text(implementation)
        return "Core logic implemented"
```

### Template 4: Python Package

**Use When**: Creating a reusable Python library

```markdown
# project-plan.md

## Agent 1: Core Implementation
- Implement main features for [functionality]
- Create public API
- Handle edge cases
- Add type hints

## Agent 2: Testing Engineer
- Write unit tests for [modules]
- Create integration tests
- Achieve 80%+ coverage
- Test on multiple Python versions

## Agent 3: Documentation Specialist
- Write API documentation
- Create usage examples
- Add docstrings to all functions
- Write README and guides

## Agent 4: CI/CD Engineer
- Set up GitHub Actions
- Configure PyPI publishing
- Add version management
- Create release workflow
```

### Template 5: API Service

**Use When**: Building a REST/GraphQL API

```markdown
# project-plan.md

## Agent 1: API Developer
- Create endpoints for [resources]
- Implement request validation
- Add response serialization
- Handle errors gracefully

## Agent 2: Database Developer
- Design database schema
- Implement ORM models
- Add database migrations
- Optimize queries

## Agent 3: Security Engineer
- Implement authentication
- Add authorization rules
- Validate input data
- Add rate limiting

## Agent 4: Testing Engineer
- Write API tests
- Test authentication flows
- Load testing
- Security testing
```

---

## Common Scenarios

### Scenario 1: Adding a New Feature

**Goal**: Add user authentication to existing app

```markdown
## Agent 1: Backend Auth Developer
- Create authentication API endpoints
- Implement JWT token generation
- Add password hashing
- Create user registration flow

## Agent 2: Frontend Auth Developer
- Build login/register forms
- Implement token storage
- Add protected routes
- Handle auth errors

## Agent 3: Testing Engineer
- Test authentication flows
- Test token expiration
- Test error cases
- Security testing
```

**Strategy**: Phased (Backend → Frontend → Testing)

### Scenario 2: Performance Optimization

**Goal**: Improve application performance

```markdown
## Agent 1: Profiling Specialist
- Profile application performance
- Identify bottlenecks
- Measure current metrics
- Create performance baseline

## Agent 2: Optimization Engineer
- Optimize database queries
- Add caching layer
- Improve algorithm efficiency
- Reduce memory usage

## Agent 3: Validation Engineer
- Benchmark improvements
- Validate correctness
- Load testing
- Compare before/after metrics
```

**Strategy**: Sequential (Profile → Optimize → Validate)

### Scenario 3: Bug Fixing Sprint

**Goal**: Fix multiple bugs across codebase

```markdown
## Agent 1: Backend Bug Fixer
- Fix API endpoint bugs
- Resolve database issues
- Handle edge cases
- Update error handling

## Agent 2: Frontend Bug Fixer
- Fix UI rendering issues
- Resolve state management bugs
- Fix responsive design issues
- Update error messages

## Agent 3: Testing Engineer
- Add regression tests
- Verify bug fixes
- Test edge cases
- Update test suite
```

**Strategy**: Parallel (all agents work simultaneously)

---

## Troubleshooting

### Issue: "No handler found for task"

**Problem**: Task description doesn't match any registered pattern

**Solution**:
```python
# Check your task description
"Create user authentication"  # Your task

# Make sure pattern matches
framework.register_task_handler(
    r'create|build|implement',  # Should match "create"
    handler
)
```

### Issue: "Tasks taking too long"

**Problem**: Using sequential when parallel would work

**Solution**:
```python
# Change from sequential
await framework.run_all_sequential()  # Slow

# To parallel
await framework.run_all_parallel()  # Fast (if no dependencies)
```

### Issue: "Tasks failing with dependencies"

**Problem**: Using parallel when tasks have dependencies

**Solution**:
```python
# Use phased execution
# Phase 1: Foundation
await framework._execute_agent(db_agent)

# Phase 2: Dependent work
await framework._execute_agent(api_agent)
```

### Issue: "Handler errors not showing"

**Problem**: Errors being swallowed

**Solution**:
```python
async def handler(task, agent):
    try:
        result = await risky_operation()
        return result
    except Exception as e:
        # Log the error
        print(f"Error: {e}")
        # Re-raise to let framework handle it
        raise
```

---

## Advanced Usage

### Custom Coordination Strategies

```python
async def custom_strategy():
    """Run critical agents first, then others in parallel"""
    
    # Critical agents (sequential)
    for agent in framework.agents:
        if agent.metadata.get('critical'):
            await framework._execute_agent(agent)
    
    # Non-critical (parallel)
    other_agents = [a for a in framework.agents 
                   if not a.metadata.get('critical')]
    await asyncio.gather(*[
        framework._execute_agent(a) for a in other_agents
    ])
```

### Rate Limiting

```python
from asyncio import Semaphore

# Limit to 5 concurrent operations
semaphore = Semaphore(5)

async def rate_limited_handler(task, agent):
    async with semaphore:
        result = await expensive_operation()
    return result
```

### Progress Tracking

```python
from tqdm.asyncio import tqdm

async def main():
    framework = MultiAgentFramework(verbose=True)
    framework.load_from_markdown('project-plan.md')
    
    # Track progress
    total_tasks = sum(len(agent.tasks) for agent in framework.agents)
    
    with tqdm(total=total_tasks) as pbar:
        # Custom execution with progress
        for agent in framework.agents:
            await framework._execute_agent(agent)
            pbar.update(len(agent.tasks))
```

---

## Quick Reference Card

```
┌─────────────────────────────────────────────────────────┐
│ MULTI-AGENT ORCHESTRATOR - QUICK REFERENCE             │
├─────────────────────────────────────────────────────────┤
│ 1. Copy framework:                                      │
│    cp multi_agent_framework.py /your/project/           │
│                                                          │
│ 2. Create project-plan.md:                              │
│    - 3-6 agents with specific tasks                     │
│    - Use action verbs                                   │
│                                                          │
│ 3. Choose strategy:                                     │
│    - Parallel: I/O-bound, no dependencies               │
│    - Sequential: Dependencies, CPU-bound                │
│    - Phased: Complex workflows                          │
│                                                          │
│ 4. Implement handlers:                                  │
│    - Specific to YOUR project                           │
│    - Match patterns to tasks                            │
│                                                          │
│ 5. Run and monitor:                                     │
│    python run_orchestration.py                          │
└─────────────────────────────────────────────────────────┘
```

---

## Next Steps

1. ✅ Read this guide
2. ✅ Analyze your project (Step 2)
3. ✅ Choose a template (or create custom)
4. ✅ Implement handlers
5. ✅ Run orchestration
6. ✅ Review results and iterate

**Need help?** Check:
- `QUICK_REFERENCE.md` - Framework basics
- `PERFORMANCE_GUIDE.md` - Optimization tips
- `USE_CASES.md` - Real-world examples
- `SIMULATION_MCP_AUDITOR.md` - Complete example

---

**Ready to orchestrate your project?** 🚀

Start with Step 1 and work through the guide. You'll have a working multi-agent system in 30-60 minutes!
