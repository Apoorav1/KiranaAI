"""Agent Factory — generates agents from domain config for the digital twin."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class AgentSpec:
    """Specification for a digital twin agent, generated from domain config.

    Each agent has a name, role, personality, goals, KPIs, tools,
    memory access rules, communication rules, evaluation rules,
    and escalation rules — as defined in the architecture spec.
    """

    name: str
    role: str = ""
    personality: str = ""
    goals: list[str] = field(default_factory=list)
    kpis: list[str] = field(default_factory=list)
    tools: list[str] = field(default_factory=list)
    memory_access: dict[str, str] = field(default_factory=dict)
    communication_rules: list[str] = field(default_factory=list)
    evaluation_rules: list[str] = field(default_factory=list)
    escalation_rules: list[str] = field(default_factory=list)


# Default agent templates for the grocery domain
GROCERY_AGENT_TEMPLATES: dict[str, AgentSpec] = {
    "store_manager": AgentSpec(
        name="store_manager",
        role="COO / Coordinator",
        personality="Practical, strategic, operations-focused",
        goals=["Maximize profitability", "Coordinate agent society"],
        kpis=["profitability", "decision_quality"],
    ),
    "forecast": AgentSpec(
        name="forecast",
        role="Chief Planning Officer",
        personality="Analytical, data-driven",
        goals=["Accurate demand forecasting"],
        kpis=["forecast_mape", "accuracy"],
    ),
    "inventory": AgentSpec(
        name="inventory",
        role="Inventory Planner",
        personality="Conservative, risk-aware",
        goals=["Minimize stockouts", "Optimize inventory turns"],
        kpis=["stockout_rate", "inventory_turns"],
    ),
    "procurement": AgentSpec(
        name="procurement",
        role="Category Buyer",
        personality="Negotiator, cost optimizer",
        goals=["Reduce purchase costs", "Maintain supplier reliability"],
        kpis=["purchase_savings", "supplier_performance"],
    ),
    "financial": AgentSpec(
        name="financial",
        role="CFO",
        personality="Conservative, ROI-focused",
        goals=["Maintain healthy margins", "Optimize cash flow"],
        kpis=["gross_margin", "cash_position"],
    ),
    "marketing": AgentSpec(
        name="marketing",
        role="Growth Leader",
        personality="Community builder, creative",
        goals=["Improve customer retention", "Grow basket size"],
        kpis=["retention_rate", "campaign_roi"],
    ),
    "customer": AgentSpec(
        name="customer",
        role="Voice of Customer",
        personality="Empathetic, consumer advocate",
        goals=["Maximize customer satisfaction"],
        kpis=["nps", "satisfaction", "loyalty"],
    ),
    "ceo": AgentSpec(
        name="ceo",
        role="Strategic Overseer",
        personality="Visionary, long-term thinker",
        goals=["Business growth", "Market positioning"],
        kpis=["revenue_growth", "market_share"],
    ),
}


class AgentFactory:
    """Generates agent specifications from domain configuration.

    Works with the existing AgentRegistry to create BaseAgent instances
    that are compatible with the communication bus, memory, and evaluation
    systems.
    """

    def __init__(self) -> None:
        self._templates: dict[str, dict[str, AgentSpec]] = {
            "grocery": GROCERY_AGENT_TEMPLATES,
        }

    def get_specs(self, domain: str) -> list[AgentSpec]:
        """Get all agent specs for a domain."""
        return list(self._templates.get(domain, {}).values())

    def get_spec(self, domain: str, agent_name: str) -> AgentSpec | None:
        """Get a specific agent spec by domain and name."""
        return self._templates.get(domain, {}).get(agent_name)

    def register_template(self, domain: str, spec: AgentSpec) -> None:
        """Register a custom agent template for a domain."""
        self._templates.setdefault(domain, {})[spec.name] = spec

    def list_domains(self) -> list[str]:
        """List domains with registered agent templates."""
        return list(self._templates.keys())
