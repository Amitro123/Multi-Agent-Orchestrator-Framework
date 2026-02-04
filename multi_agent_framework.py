"""
Multi-Agent Framework
A flexible framework for orchestrating multiple AI agents with custom task handlers.
"""

import asyncio
import json
import re
from dataclasses import dataclass, field, asdict
from datetime import datetime
from enum import Enum
from pathlib import Path
from typing import Callable, Dict, List, Optional, Any, Coroutine
import logging


class TaskStatus(Enum):
    """Task execution status"""
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    FAILED = "failed"
    SKIPPED = "skipped"


@dataclass
class Task:
    """Represents a single task for an agent"""
    description: str
    status: TaskStatus = TaskStatus.PENDING
    result: Optional[Any] = None
    error: Optional[str] = None
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    
    def to_dict(self) -> Dict:
        """Convert task to dictionary for serialization"""
        return {
            'description': self.description,
            'status': self.status.value,
            'result': str(self.result) if self.result else None,
            'error': self.error,
            'started_at': self.started_at.isoformat() if self.started_at else None,
            'completed_at': self.completed_at.isoformat() if self.completed_at else None,
        }


@dataclass
class Agent:
    """Represents an agent with a role and tasks"""
    role: str
    tasks: List[Task] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)
    
    def add_task(self, description: str) -> Task:
        """Add a new task to this agent"""
        task = Task(description=description)
        self.tasks.append(task)
        return task
    
    def to_dict(self) -> Dict:
        """Convert agent to dictionary for serialization"""
        return {
            'role': self.role,
            'tasks': [task.to_dict() for task in self.tasks],
            'metadata': self.metadata,
        }


class MultiAgentFramework:
    """
    Main framework class for managing multiple agents and their tasks.
    
    Features:
    - Load agents and tasks from markdown files
    - Register custom task handlers using regex patterns
    - Execute agents in parallel or sequential mode
    - Comprehensive logging and error handling
    - Save execution logs to JSON
    """
    
    def __init__(self, verbose: bool = False):
        """
        Initialize the framework.
        
        Args:
            verbose: Enable detailed logging
        """
        self.agents: List[Agent] = []
        self.task_handlers: List[tuple[re.Pattern, Callable]] = []
        self.default_handler: Optional[Callable] = None
        self.verbose = verbose
        self.execution_log: List[Dict] = []
        
        # Setup logging
        log_level = logging.DEBUG if verbose else logging.INFO
        logging.basicConfig(
            level=log_level,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        self.logger = logging.getLogger(__name__)
    
    def load_from_markdown(self, filepath: str) -> None:
        """
        Load agents and tasks from a markdown file.
        
        Expected format:
        # Project: Project Name
        
        ## Agent 1: Role Name
        - Task 1 description
        - Task 2 description
        
        ## Agent 2: Another Role
        - Task description
        
        Args:
            filepath: Path to markdown file
        """
        self.logger.info(f"Loading project plan from {filepath}")
        
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Parse agents and tasks
        agent_pattern = r'##\s+Agent\s+\d+:\s+(.+?)(?=##\s+Agent|\Z)'
        task_pattern = r'^-\s+(.+)$'
        
        for agent_match in re.finditer(agent_pattern, content, re.MULTILINE | re.DOTALL):
            role = agent_match.group(1).strip()
            agent = Agent(role=role)
            
            # Extract tasks for this agent
            agent_content = agent_match.group(0)
            for task_match in re.finditer(task_pattern, agent_content, re.MULTILINE):
                task_desc = task_match.group(1).strip()
                agent.add_task(task_desc)
            
            if agent.tasks:  # Only add agents with tasks
                self.agents.append(agent)
                self.logger.info(f"Loaded agent '{role}' with {len(agent.tasks)} tasks")
        
        self.logger.info(f"Loaded {len(self.agents)} agents from {filepath}")
    
    def register_task_handler(
        self, 
        pattern: str, 
        handler: Callable[[Task, Agent], Coroutine[Any, Any, Any]]
    ) -> None:
        """
        Register a custom handler for tasks matching a regex pattern.
        
        Args:
            pattern: Regex pattern to match task descriptions
            handler: Async function that takes (task, agent) and returns result
        """
        compiled_pattern = re.compile(pattern, re.IGNORECASE)
        self.task_handlers.append((compiled_pattern, handler))
        self.logger.info(f"Registered handler for pattern: {pattern}")
    
    def set_default_handler(
        self, 
        handler: Callable[[Task, Agent], Coroutine[Any, Any, Any]]
    ) -> None:
        """
        Set a default handler for tasks that don't match any pattern.
        
        Args:
            handler: Async function that takes (task, agent) and returns result
        """
        self.default_handler = handler
        self.logger.info("Set default task handler")
    
    async def _execute_task(self, task: Task, agent: Agent) -> None:
        """
        Execute a single task using the appropriate handler.
        
        Args:
            task: Task to execute
            agent: Agent owning the task
        """
        task.status = TaskStatus.IN_PROGRESS
        task.started_at = datetime.now()
        
        self.logger.info(f"[{agent.role}] Starting: {task.description}")
        
        try:
            # Find matching handler
            handler = None
            for pattern, h in self.task_handlers:
                if pattern.search(task.description):
                    handler = h
                    break
            
            # Use default handler if no match
            if handler is None:
                handler = self.default_handler
            
            if handler is None:
                raise ValueError(f"No handler found for task: {task.description}")
            
            # Execute handler
            result = await handler(task, agent)
            
            task.result = result
            task.status = TaskStatus.COMPLETED
            self.logger.info(f"[{agent.role}] ✓ Completed: {task.description}")
            
        except Exception as e:
            task.status = TaskStatus.FAILED
            task.error = str(e)
            self.logger.error(f"[{agent.role}] ✗ Failed: {task.description} - {e}")
        
        finally:
            task.completed_at = datetime.now()
            
            # Log execution
            self.execution_log.append({
                'agent': agent.role,
                'task': task.description,
                'status': task.status.value,
                'result': str(task.result) if task.result else None,
                'error': task.error,
                'duration': (task.completed_at - task.started_at).total_seconds() if task.started_at and task.completed_at else None,
            })
    
    async def _execute_agent(self, agent: Agent) -> None:
        """
        Execute all tasks for a single agent sequentially.
        
        Args:
            agent: Agent to execute
        """
        self.logger.info(f"Starting agent: {agent.role}")
        
        for task in agent.tasks:
            await self._execute_task(task, agent)
        
        self.logger.info(f"Completed agent: {agent.role}")
    
    async def run_all_parallel(self) -> None:
        """
        Execute all agents in parallel.
        Each agent's tasks run sequentially, but agents run concurrently.
        """
        self.logger.info(f"Starting parallel execution of {len(self.agents)} agents")
        start_time = datetime.now()
        
        await asyncio.gather(*[self._execute_agent(agent) for agent in self.agents])
        
        duration = (datetime.now() - start_time).total_seconds()
        self.logger.info(f"Parallel execution completed in {duration:.2f}s")
    
    async def run_all_sequential(self) -> None:
        """
        Execute all agents sequentially.
        """
        self.logger.info(f"Starting sequential execution of {len(self.agents)} agents")
        start_time = datetime.now()
        
        for agent in self.agents:
            await self._execute_agent(agent)
        
        duration = (datetime.now() - start_time).total_seconds()
        self.logger.info(f"Sequential execution completed in {duration:.2f}s")
    
    def save_log(self, filepath: str) -> None:
        """
        Save execution log to JSON file.
        
        Args:
            filepath: Path to save log file
        """
        log_data = {
            'timestamp': datetime.now().isoformat(),
            'agents': [agent.to_dict() for agent in self.agents],
            'execution_log': self.execution_log,
        }
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(log_data, f, indent=2)
        
        self.logger.info(f"Saved execution log to {filepath}")
    
    def get_summary(self) -> Dict[str, Any]:
        """
        Get a summary of execution results.
        
        Returns:
            Dictionary with execution statistics
        """
        total_tasks = sum(len(agent.tasks) for agent in self.agents)
        completed = sum(1 for agent in self.agents for task in agent.tasks if task.status == TaskStatus.COMPLETED)
        failed = sum(1 for agent in self.agents for task in agent.tasks if task.status == TaskStatus.FAILED)
        pending = sum(1 for agent in self.agents for task in agent.tasks if task.status == TaskStatus.PENDING)
        
        return {
            'total_agents': len(self.agents),
            'total_tasks': total_tasks,
            'completed': completed,
            'failed': failed,
            'pending': pending,
            'success_rate': f"{(completed/total_tasks*100):.1f}%" if total_tasks > 0 else "0%",
        }
    
    def print_summary(self) -> None:
        """Print a formatted summary of execution results"""
        summary = self.get_summary()
        
        print("\n" + "="*60)
        print("EXECUTION SUMMARY")
        print("="*60)
        print(f"Total Agents: {summary['total_agents']}")
        print(f"Total Tasks: {summary['total_tasks']}")
        print(f"[OK] Completed: {summary['completed']}")
        print(f"[FAIL] Failed: {summary['failed']}")
        print(f"[PENDING] Pending: {summary['pending']}")
        print(f"Success Rate: {summary['success_rate']}")
        print("="*60 + "\n")
