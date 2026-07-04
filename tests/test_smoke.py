"""
Smoke tests for the Dynamic Agent Swarm Orchestrator.

These tests exercise the core orchestration logic with a mocked
session-spawn tool. No network access or API keys are required.

Run with: python -m pytest tests/
"""

import os
import sys

try:
    from swarm_orchestrator import (
        AgentSpec,
        ComplexityLevel,
        CoordinationPattern,
        MasterOrchestrator,
        TaskAnalysis,
    )
except ImportError:
    # Allow running from a repo checkout without installation
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from src.orchestrator import (
        AgentSpec,
        ComplexityLevel,
        CoordinationPattern,
        MasterOrchestrator,
        TaskAnalysis,
    )


def make_orchestrator(spawned=None):
    """Build an orchestrator with a mock spawn tool (no network)."""

    def mock_sessions_spawn(task, model, label):
        if spawned is not None:
            spawned.append({"task": task, "model": model, "label": label})
        return f"session_{label}"

    return MasterOrchestrator(
        sessions_spawn_tool=mock_sessions_spawn,
        available_skills=["research", "excel", "frontend-design", "humanizer"],
        model_config={
            "orchestrator": "claude-opus-4-8",
            "coordinators": "claude-sonnet-5",
            "specialists": "deepseek",
            "qa": "kimi",
        },
        cost_config={
            "claude-opus-4-8": 20.0,
            "claude-sonnet-5": 10.0,
            "deepseek": 3.0,
            "kimi": 2.0,
            "gemini": 4.0,
        },
    )


def test_package_imports():
    assert MasterOrchestrator is not None
    assert AgentSpec is not None
    assert TaskAnalysis is not None


def test_analyze_simple_task():
    orchestrator = make_orchestrator()
    analysis = orchestrator.analyze_task("Write a short tweet")
    assert analysis.complexity == ComplexityLevel.SIMPLE
    assert isinstance(analysis.domains, list)


def test_analyze_complex_task():
    orchestrator = make_orchestrator()
    analysis = orchestrator.analyze_task(
        "Build a real estate analytics platform with market research, "
        "api backend, ui frontend, and reporting dashboards"
    )
    assert analysis.complexity in (ComplexityLevel.COMPLEX, ComplexityLevel.ENTERPRISE)
    assert len(analysis.domains) >= 3
    assert analysis.estimated_hours > 0


def test_design_flat_swarm_for_simple_task():
    orchestrator = make_orchestrator()
    analysis = orchestrator.analyze_task("Write a short tweet")
    architecture = orchestrator.design_swarm_architecture(analysis)
    assert architecture["pattern"] == CoordinationPattern.FLAT
    assert architecture["estimated_cost"] >= 0


def test_design_hierarchical_swarm_for_complex_task():
    orchestrator = make_orchestrator()
    analysis = orchestrator.analyze_task(
        "Build a comprehensive analytics platform with market research, "
        "api backend, ui frontend, testing, and reporting dashboards"
    )
    architecture = orchestrator.design_swarm_architecture(analysis)
    assert architecture["pattern"] in (
        CoordinationPattern.HIERARCHICAL,
        CoordinationPattern.MATRIX,
    )
    assert len(architecture["agents"]) > 1
    # Hierarchical swarms include at least one coordinator
    if architecture["pattern"] == CoordinationPattern.HIERARCHICAL:
        assert any(a.coordination_level > 0 for a in architecture["agents"])


def test_spawn_swarm_uses_spawn_tool_and_tracks_state():
    spawned = []
    orchestrator = make_orchestrator(spawned)
    result = orchestrator.spawn_swarm(
        "Build a comprehensive real estate analytics platform with market "
        "data, property valuations, and investor dashboards"
    )

    assert result["agents_spawned"] == len(spawned) > 0
    assert result["estimated_cost_daily"] > 0
    assert result["swarm_id"] in orchestrator.active_swarms

    # Every spawned agent got a role-specific prompt with the original task
    for call in spawned:
        assert "coordinated agent swarm" in call["task"]
        assert call["model"]
        assert call["label"].startswith(result["swarm_id"])


def test_swarm_status_roundtrip():
    orchestrator = make_orchestrator()
    result = orchestrator.spawn_swarm("Build an api backend system with tests")
    status = orchestrator.get_swarm_status(result["swarm_id"])
    assert status["status"] == "active"
    assert len(status["agents"]) == result["agents_spawned"]

    missing = orchestrator.get_swarm_status("swarm_does_not_exist")
    assert "error" in missing


def test_cost_calculation_defaults_for_unknown_models():
    orchestrator = make_orchestrator()
    agents = [
        AgentSpec(role="A", model="claude-sonnet-5", skills=[], focus_area="x"),
        AgentSpec(role="B", model="totally-unknown-model", skills=[], focus_area="y"),
    ]
    # 10.0 (known) + 5.0 (default for unknown)
    assert orchestrator._calculate_cost(agents) == 15.0


def test_cost_config_is_optional():
    orchestrator = MasterOrchestrator(
        sessions_spawn_tool=lambda task, model, label: "session_x",
        available_skills=["research"],
        model_config={"coordinators": "claude-sonnet-5"},
    )
    result = orchestrator.spawn_swarm("Research the housing market and analyze data")
    assert result["estimated_cost_daily"] > 0
