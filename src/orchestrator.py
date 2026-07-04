#!/usr/bin/env python3
"""
Dynamic Agent Swarm Orchestrator
Main orchestration logic for managing large-scale agent coordination
"""

import json
import time
from dataclasses import dataclass
from typing import Dict, List, Optional, Union
from enum import Enum

class ComplexityLevel(Enum):
    SIMPLE = "simple"
    MODERATE = "moderate" 
    COMPLEX = "complex"
    ENTERPRISE = "enterprise"

class CoordinationPattern(Enum):
    FLAT = "flat"
    HIERARCHICAL = "hierarchical"
    MATRIX = "matrix"

@dataclass
class TaskAnalysis:
    complexity: ComplexityLevel
    domains: List[str]
    estimated_hours: int
    parallel_opportunities: int
    quality_requirements: str
    budget_constraints: Optional[float] = None

@dataclass
class AgentSpec:
    role: str
    model: str
    skills: List[str]
    focus_area: str
    reporting_to: Optional[str] = None
    coordination_level: int = 0  # 0=specialist, 1=squad, 2=division, 3=master

class MasterOrchestrator:
    """
    Master Orchestrator: Analyzes tasks and designs optimal agent swarms
    
    Responsibilities:
    - Task complexity analysis
    - Swarm architecture design  
    - Coordination pattern selection
    - Resource optimization
    """
    
    def __init__(self,
                 sessions_spawn_tool,
                 available_skills: List[str],
                 model_config: Dict[str, str],
                 cost_config: Optional[Dict[str, float]] = None):
        """
        Initialize orchestrator with available resources

        Args:
            sessions_spawn_tool: Function to spawn new agent sessions
            available_skills: List of available skill names
            model_config: Model routing configuration
            cost_config: Cost per model for budget optimization
                (optional; unknown models default to $5/day)
        """
        self.sessions_spawn = sessions_spawn_tool
        self.available_skills = available_skills
        self.model_config = model_config
        self.cost_config = cost_config or {}
        self.active_swarms = {}
        self.coordination_history = []
    
    def analyze_task(self, task: str) -> TaskAnalysis:
        """
        Analyze task complexity and requirements
        
        Returns detailed analysis including:
        - Complexity level (simple → enterprise)
        - Domain areas needed
        - Resource requirements
        - Coordination patterns needed
        """
        
        # Domain detection keywords
        domains = []
        domain_keywords = {
            'research': ['research', 'analyze', 'data', 'study', 'investigate', 'market'],
            'development': ['build', 'create', 'develop', 'code', 'app', 'website', 'system'],
            'frontend': ['ui', 'ux', 'interface', 'design', 'user', 'frontend'],
            'backend': ['api', 'database', 'server', 'backend', 'infrastructure'],
            'content': ['write', 'content', 'copy', 'documentation', 'blog', 'social'],
            'data': ['analytics', 'metrics', 'dashboard', 'reporting', 'visualization'],
            'qa': ['test', 'quality', 'review', 'validate', 'check'],
            'business': ['strategy', 'business', 'process', 'optimization', 'workflow']
        }
        
        task_lower = task.lower()
        for domain, keywords in domain_keywords.items():
            if any(keyword in task_lower for keyword in keywords):
                domains.append(domain)
        
        # Complexity assessment
        complexity_indicators = {
            'simple': len(domains) <= 1 and len(task.split()) < 20,
            'moderate': 1 < len(domains) <= 3 and len(task.split()) < 50,
            'complex': 3 < len(domains) <= 5 or 'platform' in task_lower or 'system' in task_lower,
            'enterprise': len(domains) > 5 or any(word in task_lower for word in ['comprehensive', 'complete', 'full', 'enterprise'])
        }
        
        if complexity_indicators['simple']:
            complexity = ComplexityLevel.SIMPLE
        elif complexity_indicators['moderate']:
            complexity = ComplexityLevel.MODERATE
        elif complexity_indicators['complex']:
            complexity = ComplexityLevel.COMPLEX
        else:
            complexity = ComplexityLevel.ENTERPRISE
        
        # Estimate hours and parallel opportunities
        base_hours = {
            ComplexityLevel.SIMPLE: 4,
            ComplexityLevel.MODERATE: 16,
            ComplexityLevel.COMPLEX: 80,
            ComplexityLevel.ENTERPRISE: 400
        }
        
        estimated_hours = base_hours[complexity] * len(domains)
        parallel_opportunities = min(len(domains) * 2, 10)
        
        return TaskAnalysis(
            complexity=complexity,
            domains=domains,
            estimated_hours=estimated_hours,
            parallel_opportunities=parallel_opportunities,
            quality_requirements="high" if complexity in [ComplexityLevel.COMPLEX, ComplexityLevel.ENTERPRISE] else "standard"
        )
    
    def design_swarm_architecture(self, analysis: TaskAnalysis) -> Dict:
        """
        Design optimal swarm architecture based on task analysis
        
        Returns:
            - Coordination pattern
            - Agent specifications
            - Reporting hierarchy
            - Communication protocols
        """
        
        if analysis.complexity == ComplexityLevel.SIMPLE:
            return self._design_flat_swarm(analysis, max_agents=3)
        elif analysis.complexity == ComplexityLevel.MODERATE:
            return self._design_flat_swarm(analysis, max_agents=8)
        elif analysis.complexity == ComplexityLevel.COMPLEX:
            return self._design_hierarchical_swarm(analysis, max_divisions=3)
        else:  # ENTERPRISE
            return self._design_matrix_swarm(analysis)
    
    def _design_flat_swarm(self, analysis: TaskAnalysis, max_agents: int) -> Dict:
        """Design simple flat coordination structure"""
        
        agents = []
        
        # Create specialist agents based on domains
        for domain in analysis.domains[:max_agents-1]:  # Reserve one for QA if needed
            agent_spec = self._create_domain_agent(domain)
            agents.append(agent_spec)
        
        # Add QA agent for moderate+ complexity
        if analysis.complexity != ComplexityLevel.SIMPLE:
            qa_agent = AgentSpec(
                role="QA Specialist",
                model=self.model_config.get("qa", "kimi"),
                skills=["humanizer", "self-improvement"],
                focus_area="Quality assurance and review",
                coordination_level=0
            )
            agents.append(qa_agent)
        
        return {
            "pattern": CoordinationPattern.FLAT,
            "agents": agents,
            "coordination": "direct_orchestrator",
            "estimated_cost": self._calculate_cost(agents),
            "estimated_time": analysis.estimated_hours / max(len(agents), 1)
        }
    
    def _design_hierarchical_swarm(self, analysis: TaskAnalysis, max_divisions: int) -> Dict:
        """Design hierarchical coordination with division coordinators"""
        
        divisions = {}
        all_agents = []
        
        # Group domains into logical divisions
        division_mapping = {
            'research': ['research', 'data'],
            'development': ['development', 'frontend', 'backend'],
            'content': ['content'],
            'quality': ['qa']
        }
        
        for division_name, division_domains in division_mapping.items():
            relevant_domains = [d for d in analysis.domains if d in division_domains]
            if relevant_domains:
                division_agents = self._create_division_agents(division_name, relevant_domains)
                divisions[division_name] = division_agents
                all_agents.extend(division_agents)
        
        return {
            "pattern": CoordinationPattern.HIERARCHICAL,
            "divisions": divisions,
            "agents": all_agents,
            "coordination": "hierarchical_with_coordinators",
            "estimated_cost": self._calculate_cost(all_agents),
            "estimated_time": analysis.estimated_hours / max(len(all_agents) * 0.7, 1)  # 30% coordination overhead
        }
    
    def _design_matrix_swarm(self, analysis: TaskAnalysis) -> Dict:
        """Design matrix organization for enterprise complexity"""
        
        # For enterprise tasks, create full matrix structure
        functional_divisions = ['research', 'development', 'content', 'quality']
        project_coordinators = ['phase1', 'phase2', 'phase3']  # Based on project phases
        
        matrix_agents = []
        
        # Create functional specialists
        for division in functional_divisions:
            for project in project_coordinators:
                agent = self._create_matrix_agent(division, project)
                matrix_agents.append(agent)
        
        return {
            "pattern": CoordinationPattern.MATRIX,
            "functional_divisions": functional_divisions,
            "project_coordinators": project_coordinators,
            "agents": matrix_agents,
            "coordination": "matrix_dual_reporting",
            "estimated_cost": self._calculate_cost(matrix_agents),
            "estimated_time": analysis.estimated_hours / max(len(matrix_agents) * 0.5, 1)  # 50% coordination overhead
        }
    
    def _create_domain_agent(self, domain: str) -> AgentSpec:
        """Create agent spec for specific domain"""
        
        domain_configs = {
            'research': {
                'role': 'Research Specialist',
                'model': 'deepseek',
                'skills': ['research', 'web_search', 'excel'],
                'focus': 'Data gathering and analysis'
            },
            'development': {
                'role': 'Development Specialist',
                'model': 'claude-sonnet-5',
                'skills': ['coding-agent', 'research'],
                'focus': 'Software development and architecture'
            },
            'frontend': {
                'role': 'Frontend Specialist',
                'model': 'claude-sonnet-5',
                'skills': ['remotion', 'frontend-design'],
                'focus': 'User interface and experience'
            },
            'backend': {
                'role': 'Backend Specialist',
                'model': 'claude-sonnet-5',
                'skills': ['research', 'excel'],
                'focus': 'Server logic and data management'
            },
            'content': {
                'role': 'Content Specialist',
                'model': 'gemini',
                'skills': ['tweet-writer', 'humanizer'],
                'focus': 'Content creation and editing'
            },
            'data': {
                'role': 'Data Analyst',
                'model': 'deepseek',
                'skills': ['excel', 'research'],
                'focus': 'Data analysis and visualization'
            },
            'business': {
                'role': 'Business Analyst',
                'model': 'claude-opus-4-8',
                'skills': ['research', 'excel', 'second-brain'],
                'focus': 'Strategy and process optimization'
            }
        }
        
        config = domain_configs.get(domain, domain_configs['research'])
        
        return AgentSpec(
            role=config['role'],
            model=self.model_config.get(config['model'], config['model']),
            skills=config['skills'],
            focus_area=config['focus'],
            coordination_level=0
        )
    
    def _create_division_agents(self, division: str, domains: List[str]) -> List[AgentSpec]:
        """Create agents for a division including coordinator"""
        
        agents = []
        
        # Division coordinator
        coordinator = AgentSpec(
            role=f"{division.title()} Division Coordinator",
            model=self.model_config.get("coordinators", "claude-sonnet-5"),
            skills=['research', 'excel'],  # Coordination skills
            focus_area=f"Coordinate {division} division activities",
            coordination_level=2
        )
        agents.append(coordinator)
        
        # Specialist agents for each domain
        for domain in domains:
            specialist = self._create_domain_agent(domain)
            specialist.reporting_to = coordinator.role
            specialist.coordination_level = 0
            agents.append(specialist)
        
        return agents
    
    def _create_matrix_agent(self, functional_area: str, project_phase: str) -> AgentSpec:
        """Create agent with dual reporting in matrix structure"""
        
        agent = self._create_domain_agent(functional_area)
        agent.role = f"{agent.role} ({project_phase.title()})"
        agent.reporting_to = f"Both {functional_area.title()} Division and {project_phase.title()} Project"
        agent.coordination_level = 0
        
        return agent
    
    def _calculate_cost(self, agents: List[AgentSpec]) -> float:
        """Calculate estimated daily cost for agent swarm"""
        
        total_cost = 0
        for agent in agents:
            model_cost = self.cost_config.get(agent.model, 5.0)  # Default $5/day
            total_cost += model_cost
        
        return total_cost
    
    def spawn_swarm(self, task: str) -> Dict:
        """
        Main entry point: Analyze task and spawn optimized agent swarm
        
        Returns:
            - Swarm ID
            - Architecture summary
            - Cost estimates
            - Timeline projections
        """
        
        # Analyze task
        analysis = self.analyze_task(task)
        
        # Design swarm architecture
        architecture = self.design_swarm_architecture(analysis)
        
        # Create swarm ID
        swarm_id = f"swarm_{int(time.time())}"
        
        # Spawn agents using sessions_spawn tool
        spawned_agents = []
        for agent in architecture["agents"]:
            agent_session = self.sessions_spawn(
                task=self._create_agent_prompt(agent, task),
                model=agent.model,
                label=f"{swarm_id}_{agent.role.replace(' ', '_').lower()}"
            )
            spawned_agents.append({
                "session_id": agent_session,
                "agent_spec": agent
            })
        
        # Store active swarm
        self.active_swarms[swarm_id] = {
            "task": task,
            "analysis": analysis,
            "architecture": architecture,
            "agents": spawned_agents,
            "created": time.time(),
            "status": "active"
        }
        
        return {
            "swarm_id": swarm_id,
            "analysis": analysis,
            "architecture": architecture,
            "agents_spawned": len(spawned_agents),
            "estimated_cost_daily": architecture["estimated_cost"],
            "estimated_completion_hours": architecture["estimated_time"]
        }
    
    def _create_agent_prompt(self, agent: AgentSpec, original_task: str) -> str:
        """Create specialized prompt for individual agent"""
        
        return f"""You are a {agent.role} in a coordinated agent swarm.

Your specialization: {agent.focus_area}
Your skills: {', '.join(agent.skills)}
Your model: {agent.model}
Coordination level: {agent.coordination_level}

Original task: {original_task}

Your specific responsibilities:
- Focus on {agent.focus_area.lower()}
- Use your assigned skills: {', '.join(agent.skills)}
- Coordinate with other agents through structured updates
- Deliver high-quality results in your domain

Reporting structure: {agent.reporting_to or "Direct to Master Orchestrator"}

Communication protocol:
- Provide status updates every 30 minutes
- Escalate blockers immediately
- Share outputs in structured format
- Collaborate across domain boundaries

Begin your specialized work now."""

    def get_swarm_status(self, swarm_id: str) -> Dict:
        """Get current status of active swarm"""
        
        if swarm_id not in self.active_swarms:
            return {"error": "Swarm not found"}
        
        swarm = self.active_swarms[swarm_id]
        
        # Check agent statuses (would integrate with sessions_list tool)
        agent_statuses = []
        for agent_session in swarm["agents"]:
            # This would use sessions_list to get actual status
            agent_statuses.append({
                "session_id": agent_session["session_id"],
                "role": agent_session["agent_spec"].role,
                "status": "active",  # Would be real status
                "last_update": "2 minutes ago"  # Would be real timestamp
            })
        
        return {
            "swarm_id": swarm_id,
            "status": swarm["status"],
            "task": swarm["task"],
            "agents": agent_statuses,
            "runtime": time.time() - swarm["created"],
            "estimated_cost_so_far": (time.time() - swarm["created"]) / 86400 * swarm["architecture"]["estimated_cost"]
        }

def main():
    """CLI entry point: run a demonstration swarm with a mock spawner."""

    # Mock configuration for demonstration
    def mock_sessions_spawn(task, model, label):
        return f"session_{label}_{int(time.time())}"

    orchestrator = MasterOrchestrator(
        sessions_spawn_tool=mock_sessions_spawn,
        available_skills=["research", "excel", "remotion", "humanizer", "tweet-writer", "frontend-design"],
        model_config={
            "orchestrator": "claude-opus-4-8",
            "coordinators": "claude-sonnet-5",
            "specialists": "deepseek",
            "qa": "kimi"
        },
        cost_config={
            "claude-opus-4-8": 20.0,
            "claude-sonnet-5": 10.0,
            "deepseek": 3.0,
            "kimi": 2.0,
            "gemini": 4.0
        }
    )

    # Test with complex task
    result = orchestrator.spawn_swarm("Build a comprehensive real estate analytics platform with market data, property valuations, and investor dashboards")

    print("Swarm spawned:", json.dumps(result, indent=2, default=str))


# Example usage
if __name__ == "__main__":
    main()