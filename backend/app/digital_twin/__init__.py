"""
KiranaAI Digital Twin Factory — AI-native commerce digital twin framework.

Provides reusable modules for generating domain-specific digital twins
(grocery first) with event-driven state management and ingestion interfaces.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.digital_twin.domain_registry.registry import DomainRegistry
    from app.digital_twin.event_service.service import EventService
    from app.digital_twin.ingestion.framework import IngestionFramework
    from app.digital_twin.ontology.builder import OntologyBuilder
    from app.digital_twin.state_engine.engine import StateEngine


@dataclass
class DigitalTwinFactory:
    """Top-level Sprint 0 orchestrator for the grocery digital twin foundation."""

    domain_registry: DomainRegistry
    ontology_builder: OntologyBuilder
    ingestion_framework: IngestionFramework
    event_service: EventService
    state_engine: StateEngine

    async def bootstrap_domain(self, domain_name: str) -> dict:
        """Bootstrap foundation services for a configured domain."""
        domain = self.domain_registry.get_domain(domain_name)
        if domain is None:
            raise ValueError(f"Domain '{domain_name}' not found in registry")
        ontology = self.ontology_builder.build_from_domain_config(domain)

        return {
            "domain": domain_name,
            "status": "bootstrapped",
            "entities": [entity.name for entity in ontology.entities],
            "events": [event.name for event in ontology.events],
        }
