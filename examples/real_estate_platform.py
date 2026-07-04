#!/usr/bin/env python3
"""
Real Estate Analytics Platform - Complex Swarm Example
Demonstrates hierarchical coordination for enterprise-level project
"""

import json
import os
import sys

try:
    from swarm_orchestrator import MasterOrchestrator
except ImportError:
    # Allow running directly from a repo checkout without installation
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from src.orchestrator import MasterOrchestrator

def real_estate_platform_example():
    """
    Example: Build comprehensive real estate analytics platform

    Expected outcome:
    - ~9 agents across research, development, and quality divisions
    - Hierarchical coordination
    - ~$55/day operational cost
    - 6-8 week development timeline
    """
    
    # Mock sessions_spawn for demonstration
    def mock_sessions_spawn(task, model, label):
        print(f"🤖 Spawning agent: {label} ({model})")
        print(f"   Task: {task[:100]}...")
        return f"session_{label}_{hash(label) % 10000}"
    
    # Initialize orchestrator
    orchestrator = MasterOrchestrator(
        sessions_spawn_tool=mock_sessions_spawn,
        available_skills=[
            "research", "excel", "remotion", "frontend-design", 
            "humanizer", "tweet-writer", "second-brain", "youtube-watcher"
        ],
        model_config={
            "orchestrator": "claude-opus-4-8",
            "coordinators": "claude-sonnet-5",
            "specialists": "deepseek",
            "qa": "kimi",
            "gemini": "gemini-2.0"
        },
        cost_config={
            "claude-opus-4-8": 20.0,  # Premium for strategic decisions
            "claude-sonnet-5": 8.0,   # Mid-tier for complex work
            "deepseek": 2.5,          # Cost-effective for specialists
            "kimi": 2.0,              # Budget-friendly for QA
            "gemini-2.0": 3.0         # Competitive for content
        }
    )
    
    # Define comprehensive real estate platform task
    task = """
    Build a comprehensive real estate analytics platform that includes:
    
    1. Market Analysis Dashboard
       - Regional market trends and forecasts
       - Property value predictions using ML models
       - Comparative market analysis tools
       - Investment opportunity scoring
    
    2. Property Management System
       - Property portfolio tracking
       - Rental income optimization
       - Maintenance scheduling and tracking
       - Tenant management workflows
    
    3. Investment Tools
       - ROI calculators and projections
       - Market timing recommendations
       - Risk assessment frameworks
       - Portfolio diversification analysis
    
    4. User Experience
       - Responsive web application
       - Mobile-optimized interface
       - Real-time data visualization
       - Customizable reporting dashboards
    
    5. Data Integration
       - MLS data feeds integration
       - Public records data processing
       - Market trend APIs connection
       - Automated data quality validation
    
    Target users: Real estate investors, property managers, real estate agents
    Timeline: 6-8 weeks for MVP
    Quality requirements: Enterprise-level reliability and security
    """
    
    print("🏗️  REAL ESTATE PLATFORM - AGENT SWARM ORCHESTRATION")
    print("=" * 60)
    print(f"Task: {task[:200]}...")
    print("\n🔍 ANALYZING TASK COMPLEXITY...")
    
    # Spawn the swarm
    result = orchestrator.spawn_swarm(task)
    
    print(f"\n✅ SWARM ANALYSIS COMPLETE")
    print(f"   Complexity Level: {result['analysis'].complexity.value}")
    print(f"   Domains Identified: {', '.join(result['analysis'].domains)}")
    print(f"   Estimated Hours: {result['analysis'].estimated_hours}")
    
    print(f"\n🎯 SWARM ARCHITECTURE")
    print(f"   Pattern: {result['architecture']['pattern'].value}")
    print(f"   Agents Spawned: {result['agents_spawned']}")
    print(f"   Daily Cost: ${result['estimated_cost_daily']:.2f}")
    print(f"   Est. Completion: {result['estimated_completion_hours']:.1f} hours")
    
    # Show detailed agent breakdown
    swarm_id = result['swarm_id']
    swarm_details = orchestrator.active_swarms[swarm_id]
    
    print(f"\n👥 AGENT TEAM COMPOSITION")
    print("-" * 40)
    
    # Group by division for hierarchical display
    divisions = {}
    for agent_session in swarm_details["agents"]:
        agent = agent_session["agent_spec"]
        
        # Determine division from role
        if "Research" in agent.role:
            division = "Research Division"
        elif any(word in agent.role for word in ["Development", "Frontend", "Backend"]):
            division = "Development Division"
        elif "Content" in agent.role:
            division = "Content Division"
        elif "QA" in agent.role or "Quality" in agent.role:
            division = "Quality Division"
        else:
            division = "Specialist Agents"
        
        if division not in divisions:
            divisions[division] = []
        divisions[division].append(agent)
    
    for division, agents in divisions.items():
        print(f"\n📋 {division}")
        for agent in agents:
            coord_level = "📊 Coordinator" if agent.coordination_level > 0 else "🔧 Specialist"
            print(f"   {coord_level} {agent.role}")
            print(f"      Model: {agent.model} | Skills: {', '.join(agent.skills[:3])}{'...' if len(agent.skills) > 3 else ''}")
            print(f"      Focus: {agent.focus_area}")
    
    # Simulate coordination workflow
    print(f"\n🔄 COORDINATION WORKFLOW")
    print("-" * 40)
    print("1. Master Orchestrator analyzes requirements")
    print("2. Division Coordinators receive domain assignments")
    print("3. Squad Leaders create detailed work plans")
    print("4. Specialist Agents begin parallel execution")
    print("5. Regular status sync across all levels")
    print("6. Cross-division collaboration via coordinators")
    print("7. Quality Division reviews and validates outputs")
    print("8. Integration phase combines all components")
    
    # Cost breakdown
    print(f"\n💰 COST BREAKDOWN")
    print("-" * 40)
    model_costs = {}
    for agent_session in swarm_details["agents"]:
        model = agent_session["agent_spec"].model
        model_costs[model] = model_costs.get(model, 0) + 1
    
    total_daily = 0
    for model, count in model_costs.items():
        model_daily_rate = orchestrator.cost_config.get(model, 5.0)
        daily_cost = model_daily_rate * count
        total_daily += daily_cost
        print(f"   {model}: {count} agents × ${model_daily_rate}/day = ${daily_cost:.2f}/day")
    
    print(f"   Total Daily: ${total_daily:.2f}")
    print(f"   Weekly: ${total_daily * 7:.2f}")
    print(f"   8-week project: ${total_daily * 56:.2f}")
    
    # ROI Analysis
    traditional_cost = 150000  # 3 senior developers @ $50k for 1 year
    ai_swarm_cost = total_daily * 56  # 8 weeks
    savings = traditional_cost - ai_swarm_cost
    
    print(f"\n📈 ROI ANALYSIS")
    print("-" * 40)
    print(f"   Traditional Team (3 devs × 12 months): ${traditional_cost:,}")
    print(f"   AI Swarm ({result['agents_spawned']} agents × 8 weeks): ${ai_swarm_cost:,.2f}")
    print(f"   Savings: ${savings:,.2f} ({savings/traditional_cost*100:.1f}%)")
    print(f"   Time to Market: 8 weeks vs 12+ months")
    
    print(f"\n🎉 SWARM DEPLOYMENT COMPLETE")
    print(f"   Swarm ID: {swarm_id}")
    print(f"   Monitor progress: orchestrator.get_swarm_status('{swarm_id}')")
    
    return result

if __name__ == "__main__":
    real_estate_platform_example()