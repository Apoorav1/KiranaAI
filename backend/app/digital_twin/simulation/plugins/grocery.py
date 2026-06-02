"""Grocery-specific simulation plugins for the Digital Twin Factory."""

from __future__ import annotations

from datetime import datetime, timezone
from uuid import uuid4

from app.digital_twin.models import SimulationConfig, SimulationResult
from app.digital_twin.simulation.factory import SimulationPlugin


class DemandSpikeSimulation(SimulationPlugin):
    """Simulates a sudden spike in demand for specific products."""

    simulation_type = "demand_spike"
    description = "Simulate sudden demand increase (festival, weather, trending)"

    async def run(self, config: SimulationConfig) -> SimulationResult:
        spike_factor = config.parameters.get("spike_factor", 2.0)
        products = config.parameters.get("products", [])
        # TODO: Integrate with entity state to compute real impact
        return SimulationResult(
            run_id=str(uuid4()),
            simulation_type=self.simulation_type,
            domain=config.domain,
            summary={
                "spike_factor": spike_factor,
                "affected_products": len(products),
                "status": "stub — implement with real entity state",
            },
        )


class VendorDelaySimulation(SimulationPlugin):
    """Simulates a vendor delivery delay."""

    simulation_type = "vendor_delay"
    description = "Simulate vendor/supplier delivery delay"

    async def run(self, config: SimulationConfig) -> SimulationResult:
        delay_days = config.parameters.get("delay_days", 3)
        vendor = config.parameters.get("vendor", "unknown")
        return SimulationResult(
            run_id=str(uuid4()),
            simulation_type=self.simulation_type,
            domain=config.domain,
            summary={
                "vendor": vendor,
                "delay_days": delay_days,
                "status": "stub — implement with real entity state",
            },
        )


class PromotionLiftSimulation(SimulationPlugin):
    """Simulates the sales lift from a promotional campaign."""

    simulation_type = "promotion_lift"
    description = "Simulate promotional campaign impact on sales"

    async def run(self, config: SimulationConfig) -> SimulationResult:
        lift_pct = config.parameters.get("lift_percentage", 15)
        return SimulationResult(
            run_id=str(uuid4()),
            simulation_type=self.simulation_type,
            domain=config.domain,
            summary={
                "lift_percentage": lift_pct,
                "status": "stub — implement with real entity state",
            },
        )


class StockoutRiskSimulation(SimulationPlugin):
    """Simulates stockout risk based on current inventory levels."""

    simulation_type = "stockout_risk"
    description = "Assess stockout risk based on inventory and demand trends"

    async def run(self, config: SimulationConfig) -> SimulationResult:
        return SimulationResult(
            run_id=str(uuid4()),
            simulation_type=self.simulation_type,
            domain=config.domain,
            summary={"status": "stub — implement with real entity state"},
        )


class PriceChangeSimulation(SimulationPlugin):
    """Simulates the impact of price changes on demand and margin."""

    simulation_type = "price_change"
    description = "Simulate price elasticity and margin impact"

    async def run(self, config: SimulationConfig) -> SimulationResult:
        return SimulationResult(
            run_id=str(uuid4()),
            simulation_type=self.simulation_type,
            domain=config.domain,
            summary={"status": "stub — implement with real entity state"},
        )


class WasteSpoilageSimulation(SimulationPlugin):
    """Simulates waste and spoilage for perishable products."""

    simulation_type = "waste_spoilage"
    description = "Simulate perishable product spoilage and waste"

    async def run(self, config: SimulationConfig) -> SimulationResult:
        return SimulationResult(
            run_id=str(uuid4()),
            simulation_type=self.simulation_type,
            domain=config.domain,
            summary={"status": "stub — implement with real entity state"},
        )


class CashFlowImpactSimulation(SimulationPlugin):
    """Simulates cash flow impact from operational changes."""

    simulation_type = "cash_flow_impact"
    description = "Simulate cash flow impact of inventory and sales changes"

    async def run(self, config: SimulationConfig) -> SimulationResult:
        return SimulationResult(
            run_id=str(uuid4()),
            simulation_type=self.simulation_type,
            domain=config.domain,
            summary={"status": "stub — implement with real entity state"},
        )


# All grocery simulation plugins
GROCERY_PLUGINS: list[SimulationPlugin] = [
    DemandSpikeSimulation(),
    VendorDelaySimulation(),
    PromotionLiftSimulation(),
    StockoutRiskSimulation(),
    PriceChangeSimulation(),
    WasteSpoilageSimulation(),
    CashFlowImpactSimulation(),
]
