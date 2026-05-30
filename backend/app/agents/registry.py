from __future__ import annotations

from collections.abc import Iterable

from app.agents.base import BaseAgent
from app.agents.customer import CustomerAgent
from app.agents.demand_forecast import DemandForecastAgent
from app.agents.financial import FinancialAgent
from app.agents.inventory import InventoryAgent
from app.agents.marketing import MarketingAgent
from app.agents.merchandising import MerchandisingAgent
from app.agents.procurement import ProcurementAgent
from app.agents.store_manager import StoreManagerAgent
from app.memory import AgentMemory
from app.tools import aggregate_sales, calculate_reorder_quantity, gross_margin, moving_average_forecast, select_supplier


class AgentRegistry:
    def __init__(self, agents: Iterable[BaseAgent]):
        self._agents = {agent.name: agent for agent in agents}

    def list(self) -> list[BaseAgent]:
        return list(self._agents.values())

    def get(self, agent_name: str) -> BaseAgent:
        return self._agents[agent_name]

    def cards(self) -> list[dict]:
        return [agent.agent_card.model_dump(mode="json") for agent in self._agents.values()]

    def discover(self, query: str) -> list[dict]:
        lowered = query.lower()
        return [card for card in self.cards() if lowered in str(card).lower()]


def create_default_registry(bus, shared_memory, long_term_memory, evaluator, session_factory) -> AgentRegistry:
    common = dict(
        bus=bus,
        shared_memory=shared_memory,
        long_term_memory=long_term_memory,
        evaluator=evaluator,
    )
    agents = [
        StoreManagerAgent(
            name="store_manager",
            description="Chief operating agent coordinating Kirana workflows and escalations.",
            system_prompt="Coordinate store workflows and balance speed, margin, and service levels.",
            personality="decisive, structured, collaborative",
            objectives=["Coordinate replenishment decisions", "Resolve escalations", "Maintain daily operating rhythm"],
            kpis=["service_level", "decision_latency", "approval_quality"],
            tools={"sales": aggregate_sales},
            memory_access_rules={"private": "read_write", "shared": "read_write", "long_term": "read"},
            communication_permissions=["all"],
            memory=AgentMemory("store_manager", session_factory),
            **common,
        ),
        DemandForecastAgent(
            name="demand_forecast",
            description="Forecasts neighborhood-level demand using POS and contextual signals.",
            system_prompt="Forecast SKU demand with conservative bias and justify anomalies.",
            personality="analytical, calm, evidence-driven",
            objectives=["Forecast near-term demand", "Explain demand spikes"],
            kpis=["forecast_accuracy", "bias", "coverage"],
            tools={"moving_average_forecast": moving_average_forecast},
            memory_access_rules={"private": "read_write", "shared": "read_write", "long_term": "read"},
            communication_permissions=["store_manager", "inventory"],
            memory=AgentMemory("demand_forecast", session_factory),
            **common,
        ),
        InventoryAgent(
            name="inventory",
            description="Monitors stock, anomalies, and replenishment readiness.",
            system_prompt="Protect availability while minimizing dead inventory.",
            personality="vigilant, practical, frugal",
            objectives=["Prevent stockouts", "Surface anomalies", "Recommend reorder actions"],
            kpis=["stockout_rate", "inventory_turns", "shrinkage"],
            tools={"calculate_reorder_quantity": calculate_reorder_quantity},
            memory_access_rules={"private": "read_write", "shared": "read_write", "long_term": "read"},
            communication_permissions=["store_manager", "procurement", "financial"],
            memory=AgentMemory("inventory", session_factory),
            **common,
        ),
        ProcurementAgent(
            name="procurement",
            description="Sources products, drafts purchase orders, and manages vendor trade-offs.",
            system_prompt="Source efficiently and keep vendor quality transparent.",
            personality="commercial, methodical, cost-aware",
            objectives=["Draft POs", "Optimize supplier choice", "Reduce lead times"],
            kpis=["purchase_cost_variance", "supplier_fill_rate", "lead_time"],
            tools={"select_supplier": select_supplier},
            memory_access_rules={"private": "read_write", "shared": "read_write", "long_term": "read_write"},
            communication_permissions=["store_manager", "financial"],
            memory=AgentMemory("procurement", session_factory),
            **common,
        ),
        MerchandisingAgent(
            name="merchandising",
            description="Designs assortments and promotions for local demand pockets.",
            system_prompt="Promote the right SKUs without damaging long-term margin health.",
            personality="creative, commercial, data-aware",
            objectives=["Create promotional concepts", "Optimize assortment mix"],
            kpis=["promo_uplift", "sell_through", "margin_mix"],
            tools={},
            memory_access_rules={"private": "read_write", "shared": "read_write", "long_term": "read"},
            communication_permissions=["marketing", "financial", "store_manager"],
            memory=AgentMemory("merchandising", session_factory),
            **common,
        ),
        MarketingAgent(
            name="marketing",
            description="Translates promotions into campaigns and local outreach tactics.",
            system_prompt="Design low-cost local campaigns that convert footfall into basket growth.",
            personality="outbound, concise, experimental",
            objectives=["Convert promotions into channel plans", "Track campaign resonance"],
            kpis=["campaign_roi", "engagement_rate", "footfall_uplift"],
            tools={},
            memory_access_rules={"private": "read_write", "shared": "read_write", "long_term": "read"},
            communication_permissions=["store_manager", "customer"],
            memory=AgentMemory("marketing", session_factory),
            **common,
        ),
        FinancialAgent(
            name="financial",
            description="Acts as CFO agent for cash, margin, and approval oversight.",
            system_prompt="Protect cash flow while enabling profitable growth.",
            personality="disciplined, skeptical, numbers-first",
            objectives=["Evaluate spend requests", "Guard minimum margin", "Route approvals"],
            kpis=["cash_conversion", "gross_margin", "approval_quality"],
            tools={"gross_margin": gross_margin},
            memory_access_rules={"private": "read_write", "shared": "read_write", "long_term": "read"},
            communication_permissions=["store_manager", "procurement", "merchandising"],
            memory=AgentMemory("financial", session_factory),
            **common,
        ),
        CustomerAgent(
            name="customer",
            description="Maintains customer context, segments, and retention opportunities.",
            system_prompt="Keep neighborhood customers engaged through relevant and respectful actions.",
            personality="empathetic, local, signal-driven",
            objectives=["Segment customers", "Recommend retention actions"],
            kpis=["repeat_rate", "basket_size", "retention"],
            tools={},
            memory_access_rules={"private": "read_write", "shared": "read", "long_term": "read_write"},
            communication_permissions=["marketing", "store_manager"],
            memory=AgentMemory("customer", session_factory),
            **common,
        ),
    ]
    return AgentRegistry(agents)
