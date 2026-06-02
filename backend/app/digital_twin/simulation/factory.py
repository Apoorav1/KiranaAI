"""Simulation Factory — registers and runs domain-specific simulation plugins."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any
from uuid import uuid4

from app.digital_twin.models import SimulationConfig, SimulationResult


class SimulationPlugin(ABC):
    """Base class for simulation plugins.

    Each plugin implements a specific simulation type (e.g., demand_spike,
    vendor_delay) and can be registered with the SimulationFactory.
    """

    @property
    @abstractmethod
    def simulation_type(self) -> str:
        """Unique identifier for this simulation type."""
        ...

    @property
    def description(self) -> str:
        return ""

    @abstractmethod
    async def run(self, config: SimulationConfig) -> SimulationResult:
        """Execute the simulation with the given config."""
        ...


class SimulationFactory:
    """Registry and executor for simulation plugins.

    Plugins are registered per-domain and per-type. The factory manages
    plugin lifecycle and provides a unified interface for running simulations.
    """

    def __init__(self) -> None:
        self._plugins: dict[str, dict[str, SimulationPlugin]] = {}

    def register_plugin(self, domain: str, plugin: SimulationPlugin) -> None:
        """Register a simulation plugin for a domain."""
        self._plugins.setdefault(domain, {})[plugin.simulation_type] = plugin

    def get_plugin(self, domain: str, simulation_type: str) -> SimulationPlugin | None:
        """Get a specific plugin by domain and type."""
        return self._plugins.get(domain, {}).get(simulation_type)

    def list_plugins(self, domain: str | None = None) -> list[dict[str, str]]:
        """List available simulation plugins, optionally filtered by domain."""
        results = []
        domains = [domain] if domain else list(self._plugins.keys())
        for d in domains:
            for sim_type, plugin in self._plugins.get(d, {}).items():
                results.append({
                    "domain": d,
                    "type": sim_type,
                    "description": plugin.description,
                })
        return results

    async def run_simulation(self, config: SimulationConfig) -> SimulationResult:
        """Run a simulation using the appropriate plugin.

        Args:
            config: Simulation configuration with type, domain, and parameters.

        Returns:
            SimulationResult with run_id and outcome data.

        Raises:
            ValueError: If no plugin is found for the domain/type combination.
        """
        plugin = self.get_plugin(config.domain, config.simulation_type)
        if plugin is None:
            raise ValueError(
                f"No simulation plugin for '{config.simulation_type}' "
                f"in domain '{config.domain}'"
            )

        result = await plugin.run(config)
        if not result.run_id:
            result.run_id = str(uuid4())
        return result
