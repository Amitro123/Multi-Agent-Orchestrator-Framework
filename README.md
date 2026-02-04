# Multi-Agent Orchestrator Framework

> **AI-Powered Project Coordination System**  
> Where the AI acts as the Main Orchestrator, coordinating specialized sub-agents to accomplish complex development tasks efficiently.

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Async](https://img.shields.io/badge/async-asyncio-green.svg)](https://docs.python.org/3/library/asyncio.html)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

---

## 🎯 What Is This?

A **meta-orchestration system** where:
- **You (the AI)** = Main Orchestrator
- **Sub-agents** = Specialized workers you coordinate
- **Framework** = Coordination engine with parallel execution, caching, and logging

**The Vision**: The AI doesn't just execute tasks—it analyzes projects, designs optimal team structures, makes strategic decisions, and coordinates execution.

---

## ⚡ Quick Start (5 Minutes)

### 1. Copy the Framework

```bash
# Copy the core framework file
cp multi_agent_framework.py /your/project/

# Or install as a module
pip install -e .
```

### 2. Create Your Project Plan

```markdown
# project-plan.md

## Agent 1: Backend Developer
- Create API endpoints
- Implement business logic
- Add database operations

## Agent 2: Frontend Developer
- Build UI components
- Connect to API
- Add responsive design

## Agent 3: Testing Engineer
- Write unit tests
- Create integration tests
- Run test suite
```

### 3. Create Execution Script

```python
# run_orchestration.py
import asyncio
from multi_agent_framework import MultiAgentFramework

async def backend_handler(task, agent):
    print(f"[BACKEND] {task.description}")
    # Your implementation
    return "Completed"

async def frontend_handler(task, agent):
    print(f"[FRONTEND] {task.description}")
    # Your implementation
    return "Completed"

async def testing_handler(task, agent):
    print(f"[TESTING] {task.description}")
    # Your implementation
    return "Completed"

async def main():
    framework = MultiAgentFramework(verbose=True)
    framework.load_from_markdown('project-plan.md')
    
    framework.register_task_handler(r'api|endpoint|backend|database', backend_handler)
    framework.register_task_handler(r'ui|component|frontend|design', frontend_handler)
    framework.register_task_handler(r'test|verify|validate', testing_handler)
    
    await framework.run_all_parallel()
    framework.print_summary()

asyncio.run(main())
```

### 4. Run

```bash
python run_orchestration.py
```

**That's it!** You now have a multi-agent system coordinating your project.

---

## 📚 Complete Documentation

### Core Files

| File | Purpose | Read Time |
|------|---------|-----------|
| **[QUICK_REFERENCE.md](QUICK_REFERENCE.md)** | 80% of use cases | 5 min ⭐ |
| **[PERFORMANCE_GUIDE.md](PERFORMANCE_GUIDE.md)** | Optimization strategies | 10 min |
| **[AI_ORCHESTRATOR_TEMPLATE.md](AI_ORCHESTRATOR_TEMPLATE.md)** | Structured workflow | 5 min |
| **[SKILLS_INDEX.md](SKILLS_INDEX.md)** | Navigation guide | 3 min |
| **[USE_CASES.md](USE_CASES.md)** | Real-world examples | 15 min |
| **[ORCHESTRATOR_GUIDE.md](ORCHESTRATOR_GUIDE.md)** | Advanced patterns | 15 min |

**Start here**: Read `QUICK_REFERENCE.md` for everything you need to get started.

---

## 🎓 How to Use on Your Project

### Step 1: Analyze Your Project

Use the AI Orchestrator Template structure:

```
Project Type: [web app / CLI / API / data pipeline / etc.]
Tech Stack: [languages, frameworks, tools]
Current State: [what exists, what's working, what's missing]
Goals: [what needs to be built/fixed/improved]
```

**Example**:
```
Project Type: E-commerce web application
Tech Stack: Next.js, PostgreSQL, Stripe
Current State: 70% complete, needs payment & admin dashboard
Goals: Payment integration, admin panel, testing, documentation
```

### Step 2: Design Sub-Agents

Based on your project, create 3-6 specialized agents:

**Guidelines**:
- Each agent has a clear, specific domain
- Agents can work independently where possible
- Use action verbs in task descriptions
- Match patterns to your project's needs

**Example**:
```markdown
## Agent 1: Payment Integration Specialist
- Integrate Stripe API
- Create payment flows
- Add webhook handlers

## Agent 2: Admin Dashboard Builder
- Build admin components
- Create data tables
- Add analytics views

## Agent 3: Testing Engineer
- Write payment tests
- Create admin UI tests
- Integration testing

## Agent 4: Documentation Specialist
- API documentation
- User guides
- Setup instructions
```

### Step 3: Choose Execution Strategy

From `PERFORMANCE_GUIDE.md`:

| Strategy | When to Use | Speed | Safety |
|----------|-------------|-------|--------|
| **Parallel** | I/O-bound tasks (API, files, DB) | ⚡⚡⚡ Fastest | ⚠️ Low |
| **Sequential** | Dependencies, CPU-bound | 🐌 Slowest | ✅ High |
| **Phased** | Complex workflows | ⚡⚡ Fast | ✅ High |

**Example (Phased)**:
```python
# Phase 1: Foundation
await framework._execute_agent(payment_agent)

# Phase 2: Parallel work
await asyncio.gather(
    framework._execute_agent(admin_agent),
    framework._execute_agent(testing_agent)
)

# Phase 3: Finalization
await framework._execute_agent(docs_agent)
```

### Step 4: Implement Handlers

Create handlers specific to YOUR project:

```python
async def payment_handler(task, agent):
    """Handler for payment-related tasks"""
    if "stripe" in task.description.lower():
        # Stripe integration logic
        result = subprocess.run(["npm", "install", "stripe"])
        return f"Stripe configured: {result.returncode == 0}"
    
    elif "webhook" in task.description.lower():
        # Create webhook endpoint
        Path("api/webhooks/stripe.ts").write_text(webhook_code)
        return "Webhook endpoint created"
    
    # ... more payment logic
    return f"Completed: {task.description}"
```

### Step 5: Execute and Monitor

```python
async def main():
    framework = MultiAgentFramework(verbose=True)
    framework.load_from_markdown('project-plan.md')
    
    # Register your handlers
    framework.register_task_handler(r'payment|stripe|checkout', payment_handler)
    framework.register_task_handler(r'admin|dashboard|panel', admin_handler)
    framework.register_task_handler(r'test|verify', testing_handler)
    
    # Execute with your chosen strategy
    await framework.run_all_parallel()  # or phased, or sequential
    
    # Review results
    framework.print_summary()
    framework.save_log('orchestration_log.json')
```

---

## 🎨 Project Templates

### Web Application

```markdown
## Agent 1: Frontend Developer
- Build React/Vue components
- Implement responsive design
- Connect to API endpoints

## Agent 2: Backend Developer
- Create REST/GraphQL API
- Implement business logic
- Database operations

## Agent 3: Database Manager
- Design schema
- Create migrations
- Optimize queries

## Agent 4: Testing Engineer
- Unit tests
- Integration tests
- E2E tests
```

### Data Pipeline

```markdown
## Agent 1: Data Collector
- Fetch from API sources
- Read CSV/JSON files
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
- Output formatting

## Agent 3: Testing & Validation
- Write tests
- Validate edge cases
- Performance testing
```

### Python Package

```markdown
## Agent 1: Core Implementation
- Implement main features
- Create public API
- Handle edge cases

## Agent 2: Testing Engineer
- Write unit tests
- Integration tests
- Coverage analysis

## Agent 3: Documentation Specialist
- API documentation
- Usage examples
- Contribution guide

## Agent 4: CI/CD Engineer
- GitHub Actions
- PyPI publishing
- Version management
```

---

## 📊 Real-World Example

See `SIMULATION_MCP_AUDITOR.md` for a complete, real-world example of orchestrating the `mcp-python-auditor` project:

- ✅ Complete project analysis
- ✅ 5 specialized agents designed
- ✅ Phased execution strategy (1.8x faster)
- ✅ Full implementation with real handlers
- ✅ Expected output and metrics

---

## ⚡ Performance Optimization

### Quick Wins (from PERFORMANCE_GUIDE.md)

1. **Use parallel for I/O** → 3-10x speedup
2. **Batch database ops** → 10-20x speedup
3. **Connection pooling** → 2-3x speedup
4. **Cache static data** → 5-10x speedup
5. **Concurrent API calls** → 5-10x speedup

### Example: API Calls

**Slow (Sequential)**:
```python
results = []
for url in urls:
    data = await fetch(url)  # 100 URLs × 2s = 200s
    results.append(data)
```

**Fast (Parallel)**:
```python
results = await asyncio.gather(*[fetch(url) for url in urls])
# 100 URLs in parallel = ~10s (20x faster!)
```

---

## 🎯 Common Patterns

### Pattern 1: File Operations

```python
async def file_handler(task, agent):
    from pathlib import Path
    
    if "create" in task.description.lower():
        filename = extract_filename(task.description)
        Path(filename).write_text(content)
        return f"Created {filename}"
    
    elif "read" in task.description.lower():
        filename = extract_filename(task.description)
        content = Path(filename).read_text()
        return f"Read {len(content)} bytes"
```

### Pattern 2: Command Execution

```python
async def command_handler(task, agent):
    import subprocess
    
    if "install" in task.description.lower():
        result = subprocess.run(["npm", "install"], capture_output=True)
        return f"Installed: {result.returncode == 0}"
    
    elif "build" in task.description.lower():
        result = subprocess.run(["npm", "run", "build"], capture_output=True)
        return f"Build: {result.returncode == 0}"
```

### Pattern 3: API Integration

```python
async def api_handler(task, agent):
    import aiohttp
    
    async with aiohttp.ClientSession() as session:
        if "fetch" in task.description.lower():
            async with session.get(url) as response:
                data = await response.json()
                return f"Fetched {len(data)} items"
```

---

## 🔧 Customization

### Custom Agent Designs

Override agent design in `orchestrator.py`:

```python
def design_agent_architecture(self, analysis):
    return [
        {
            'id': 'custom_agent',
            'role': 'Custom Specialist',
            'domain': 'custom_domain',
            'tasks': ['Task 1', 'Task 2']
        }
    ]
```

### Custom Coordination Strategies

Create your own execution flow:

```python
async def custom_coordination(self):
    # Your custom logic
    critical_agents = [a for a in self.framework.agents if a.metadata.get('critical')]
    
    # Run critical agents first
    for agent in critical_agents:
        await self.framework._execute_agent(agent)
    
    # Then run others in parallel
    other_agents = [a for a in self.framework.agents if not a.metadata.get('critical')]
    await asyncio.gather(*[self.framework._execute_agent(a) for a in other_agents])
```

---

## 📈 Success Metrics

After orchestration, you'll get:

```
============================================================
EXECUTION SUMMARY
============================================================
Total Agents: 4
Total Tasks: 16
[OK] Completed: 15
[FAIL] Failed: 1
[PENDING] Pending: 0
Success Rate: 93.8%
============================================================
```

Plus detailed JSON log:
```json
{
  "agents": [...],
  "tasks": [...],
  "execution_timeline": [...],
  "performance_metrics": {
    "total_duration": 23.5,
    "tasks_per_second": 0.68
  }
}
```

---

## 🎓 Learning Path

### Beginner (30 min)
1. Read `QUICK_REFERENCE.md` (10 min)
2. Copy the quick start example (5 min)
3. Customize for your project (10 min)
4. Run and review results (5 min)

### Intermediate (1 hour)
1. Read `QUICK_REFERENCE.md` (15 min)
2. Read `PERFORMANCE_GUIDE.md` (15 min)
3. Browse `USE_CASES.md` (15 min)
4. Implement custom project (15 min)

### Advanced (2 hours)
1. Read all documentation (1 hour)
2. Study `orchestrator.py` (30 min)
3. Create meta-orchestrator (30 min)

---

## 🚀 Next Steps

1. **Read QUICK_REFERENCE.md** - Get the basics (5 min)
2. **Analyze your project** - Use AI_ORCHESTRATOR_TEMPLATE.md
3. **Design your agents** - 3-6 specialized agents
4. **Implement handlers** - Specific to your project
5. **Execute** - Run and monitor results

---

## 📁 Project Structure

```
multi-agent-system/
├── Core Framework
│   ├── multi_agent_framework.py    # Main engine
│   ├── orchestrator.py             # Meta-orchestrator
│   ├── run_agents.py               # Example execution
│   └── quick_start.py              # Rapid prototyping
│
├── Documentation (Skills)
│   ├── QUICK_REFERENCE.md          # ⭐ Start here
│   ├── PERFORMANCE_GUIDE.md        # Optimization
│   ├── AI_ORCHESTRATOR_TEMPLATE.md # Structure
│   ├── SKILLS_INDEX.md             # Navigation
│   ├── USE_CASES.md                # Examples
│   └── ORCHESTRATOR_GUIDE.md       # Advanced
│
├── Examples
│   ├── project-plan.md             # Example plan
│   ├── orchestration-plan.md       # AI-generated
│   └── SIMULATION_MCP_AUDITOR.md   # Real-world case
│
└── This README                     # You are here
```

---

## 💡 Tips & Best Practices

### 1. Start Simple
- Begin with 3 agents
- Use parallel execution
- Add complexity gradually

### 2. Use Clear Task Descriptions
- ✅ "Create user authentication API endpoint"
- ❌ "Do backend stuff"

### 3. Match Patterns Carefully
- Use `|` for alternatives: `build|create|implement`
- Test patterns with sample tasks
- First matching pattern wins

### 4. Optimize Execution Mode
- **I/O-bound** (API, files, DB) → Parallel
- **CPU-bound** → Sequential
- **Mixed** → Phased

### 5. Monitor and Iterate
- Review execution logs
- Check success rates
- Adjust based on results

---

## 🤝 Contributing

Contributions welcome! Areas for improvement:
- Additional use case examples
- Performance optimizations
- New execution strategies
- Better error handling
- More documentation

---

## 📄 License

MIT License - See LICENSE file for details

---

## 🎉 Summary

**What You Get**:
- ✅ Multi-agent coordination framework
- ✅ Parallel/sequential/phased execution
- ✅ Comprehensive documentation (80KB)
- ✅ Real-world examples
- ✅ Performance optimization guides
- ✅ AI orchestrator templates

**What You Can Build**:
- Web applications
- Data pipelines
- CLI tools
- Python packages
- Testing automation
- Documentation systems
- CI/CD workflows
- ...and more!

**The Vision**:
The AI acts as the Main Orchestrator, analyzing projects, designing optimal team structures, making strategic decisions, and coordinating execution—all autonomously.

---

**Ready to orchestrate?**

```bash
# Start with the quick reference
cat QUICK_REFERENCE.md

# Then analyze your project and begin!
python run_orchestration.py
```

**Let the AI coordinate your work!** 🧠🚀
