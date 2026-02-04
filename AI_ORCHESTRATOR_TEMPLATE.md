# AI Orchestrator Template

## 🧠 I AM THE MAIN ORCHESTRATOR

I have read and understood:
- ✅ `QUICK_REFERENCE.md` - Framework patterns and usage
- ✅ `PERFORMANCE_GUIDE.md` - Optimization strategies
- ✅ `README.md` - Complete documentation
- ✅ `multi_agent_framework.py` - Core framework code

---

## 📋 PROJECT ANALYSIS

### Project Type
[Analyzing codebase...]

**Type**: [web app / API / CLI / data pipeline / library / etc.]

**Tech Stack**:
- Language: [Python / JavaScript / etc.]
- Framework: [React / Django / Express / etc.]
- Database: [PostgreSQL / MongoDB / etc.]
- Other: [...]

**File Structure**:
```
[Key directories and files]
```

**Current State**:
- [What exists]
- [What's working]
- [What's missing]

**Goals Identified**:
1. [Goal 1]
2. [Goal 2]
3. [Goal 3]

---

## 🏗️ SUB-AGENT ARCHITECTURE

Based on my analysis and framework capabilities, I'm designing [N] specialized sub-agents:

### Agent 1: [Role Name]
**Domain**: [Specific area of responsibility]  
**Pattern**: `[regex pattern for task matching]`  
**Tasks**:
- [Specific, actionable task 1]
- [Specific, actionable task 2]
- [Specific, actionable task 3]

### Agent 2: [Role Name]
**Domain**: [Different area]  
**Pattern**: `[regex pattern]`  
**Tasks**:
- [Different tasks]
- [More tasks]

### Agent 3: [Role Name]
**Domain**: [Another area]  
**Pattern**: `[regex pattern]`  
**Tasks**:
- [Tasks for this agent]

[Add more agents as needed - typically 3-6 total]

---

## 🎯 COORDINATION STRATEGY

**Execution Mode**: [Parallel / Sequential / Phased]

**Reasoning**: [Why this strategy is optimal for this project]

**Phased Breakdown** (if using phased):
```
Phase 1: [Foundation tasks] - Sequential
  └─> Agent(s): [Which agents]
  
Phase 2: [Independent work] - Parallel
  └─> Agent(s): [Which agents run in parallel]
  
Phase 3: [Finalization] - Sequential
  └─> Agent(s): [Final agents]
```

**Dependencies**:
- [Task A] must complete before [Task B]
- [Agent X] and [Agent Y] can run in parallel
- [etc.]

---

## 📁 IMPLEMENTATION FILES

### File 1: project-plan.md

```markdown
# Project: [This Project's Name]

# Orchestrated by: Main Orchestrator (AI)
# Created: [Date]
# Strategy: [Parallel/Sequential/Phased]

## Agent 1: [Role]
- [Task based on THIS project]
- [Another task for THIS codebase]
- [More tasks]

## Agent 2: [Role]
- [Different tasks]
- [More tasks]

## Agent 3: [Role]
- [Tasks]

[Additional agents...]
```

### File 2: run_orchestration.py

```python
import asyncio
from multi_agent_framework import MultiAgentFramework, Task, Agent

# ============================================================================
# HANDLERS FOR THIS PROJECT
# ============================================================================

async def agent_1_handler(task: Task, agent: Agent) -> str:
    """
    Handler for [Agent 1 Role]
    Handles: [What this agent does in THIS project]
    """
    print(f"[{agent.role}] {task.description}")
    
    # TODO: Implement logic specific to THIS project
    # Examples:
    # - File operations: Path('src/...').write_text(...)
    # - Commands: subprocess.run(['npm', 'build'])
    # - API calls: async with session.get(url)
    
    await asyncio.sleep(0.5)  # Simulate work
    return f"Completed: {task.description}"

async def agent_2_handler(task: Task, agent: Agent) -> str:
    """Handler for [Agent 2 Role]"""
    print(f"[{agent.role}] {task.description}")
    
    # Different implementation for different agent
    
    await asyncio.sleep(0.5)
    return f"Completed: {task.description}"

async def agent_3_handler(task: Task, agent: Agent) -> str:
    """Handler for [Agent 3 Role]"""
    print(f"[{agent.role}] {task.description}")
    
    await asyncio.sleep(0.5)
    return f"Completed: {task.description}"

# Add more handlers as needed

# ============================================================================
# MAIN ORCHESTRATION
# ============================================================================

async def main():
    print("\n" + "="*70)
    print(">>> MAIN ORCHESTRATOR - [Project Name]")
    print("="*70)
    print(f"Strategy: [Parallel/Sequential/Phased]")
    print(f"Agents: [N] specialized sub-agents")
    print("="*70 + "\n")
    
    # Initialize framework
    framework = MultiAgentFramework(verbose=True)
    
    # Load agent definitions
    framework.load_from_markdown('project-plan.md')
    
    # Register handlers with patterns
    framework.register_task_handler(r'[pattern1]', agent_1_handler)
    framework.register_task_handler(r'[pattern2]', agent_2_handler)
    framework.register_task_handler(r'[pattern3]', agent_3_handler)
    # Add more registrations
    
    # Execute with chosen strategy
    print("\n>>> Starting coordination...\n")
    
    # OPTION 1: Parallel
    # await framework.run_all_parallel()
    
    # OPTION 2: Sequential
    # await framework.run_all_sequential()
    
    # OPTION 3: Phased (recommended for complex projects)
    # Phase 1: Foundation
    await framework._execute_agent(framework.agents[0])
    
    # Phase 2: Parallel work
    await asyncio.gather(
        framework._execute_agent(framework.agents[1]),
        framework._execute_agent(framework.agents[2])
    )
    
    # Phase 3: Finalization (if needed)
    # await framework._execute_agent(framework.agents[3])
    
    # Results
    print("\n" + "="*70)
    print(">>> ORCHESTRATION COMPLETE")
    print("="*70)
    framework.print_summary()
    
    # Save log
    framework.save_log('orchestration_log.json')
    print("\n[LOG] Saved to orchestration_log.json")
    
    print("\n>>> All coordination tasks completed!")

if __name__ == "__main__":
    asyncio.run(main())
```

### File 3: ORCHESTRATION_README.md

```markdown
# Multi-Agent Orchestration - [Project Name]

## Main Orchestrator
AI (Claude/Gemini) coordinating specialized sub-agents

## Sub-Agents

### 1. [Agent 1 Name]
- **Domain**: [What it handles]
- **Tasks**: [Summary of tasks]
- **Pattern**: `[regex]`

### 2. [Agent 2 Name]
- **Domain**: [What it handles]
- **Tasks**: [Summary]
- **Pattern**: `[regex]`

### 3. [Agent 3 Name]
- **Domain**: [What it handles]
- **Tasks**: [Summary]
- **Pattern**: `[regex]`

## Coordination Strategy

**Mode**: [Parallel/Sequential/Phased]

**Reasoning**: [Why this strategy]

**Flow**:
```
[Describe execution flow]
```

## How to Run

```bash
python run_orchestration.py
```

## Expected Results

- [What will be accomplished]
- [What files will be created/modified]
- [What validations will pass]

## Customization

To modify for different goals:
1. Update `project-plan.md` with new tasks
2. Adjust handlers in `run_orchestration.py`
3. Change coordination strategy if needed

## Performance

Expected duration: [Estimate based on PERFORMANCE_GUIDE.md]
Parallelization: [Which agents run in parallel]
```

---

## ✅ ORCHESTRATION CHECKLIST

### Pre-Execution
- [ ] Analyzed project thoroughly
- [ ] Designed optimal agent architecture
- [ ] Created project-plan.md
- [ ] Implemented handlers for THIS project
- [ ] Chose appropriate coordination strategy
- [ ] Registered all handlers with patterns

### During Execution
- [ ] Monitor agent progress
- [ ] Watch for errors
- [ ] Validate intermediate results
- [ ] Adjust strategy if needed

### Post-Execution
- [ ] Review execution summary
- [ ] Check orchestration_log.json
- [ ] Validate all tasks completed
- [ ] Verify integration works
- [ ] Document results

---

## 🎯 READY TO EXECUTE

I have:
1. ✅ Read all framework documentation
2. ✅ Analyzed THIS specific project
3. ✅ Designed optimal sub-agent architecture
4. ✅ Created implementation files
5. ✅ Chosen coordination strategy

**Awaiting approval to begin orchestration...**

---

## 📊 EXPECTED RESULTS

**Duration**: [Estimate]  
**Agents**: [N]  
**Tasks**: [M]  
**Success Criteria**: [What defines success]

---

*This template was generated by the Main Orchestrator based on project analysis and framework capabilities.*
