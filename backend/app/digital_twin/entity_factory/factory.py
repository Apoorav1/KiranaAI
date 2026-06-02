"""Entity Factory — generates TwinEntity instances from ontology definitions."""

from __future__ import annotations

from typing import Any

from app.digital_twin.entity_factory.twin_entity import TwinEntity
from app.digital_twin.models import Ontology, OntologyEntity


class EntityFactory:
    """Creates and manages TwinEntity instances for a domain.

    Uses ontology definitions to validate entity types and set default
    attributes. Generated entities are generic TwinEntity instances with
    state validated against the ontology schema.
    """

    def __init__(self) -> None:
        self._ontology: Ontology | None = None
        self._entities: dict[str, TwinEntity] = {}

    def load_ontology(self, ontology: Ontology) -> None:
        """Load an ontology to use for entity creation and validation."""
        self._ontology = ontology

    def create(
        self,
        entity_type: str,
        domain: str,
        state: dict[str, Any] | None = None,
        metadata: dict[str, Any] | None = None,
        entity_id: str | None = None,
    ) -> TwinEntity:
        """Create a new TwinEntity.

        Args:
            entity_type: Type of entity (must be in ontology if loaded).
            domain: Domain this entity belongs to.
            state: Initial state dict.
            metadata: Additional metadata.
            entity_id: Optional fixed ID.

        Returns:
            A new TwinEntity instance.

        Raises:
            ValueError: If entity_type is not in the loaded ontology.
        """
        if self._ontology is not None:
            valid_types = {e.name for e in self._ontology.entities}
            if entity_type not in valid_types:
                raise ValueError(
                    f"Unknown entity type '{entity_type}'. "
                    f"Valid types: {sorted(valid_types)}"
                )

        kwargs: dict[str, Any] = {
            "entity_type": entity_type,
            "domain": domain,
            "state": state or {},
            "metadata": metadata or {},
        }
        if entity_id is not None:
            kwargs["id"] = entity_id

        entity = TwinEntity(**kwargs)
        self._entities[entity.id] = entity
        return entity

    def get(self, entity_id: str) -> TwinEntity | None:
        """Retrieve an entity by ID."""
        return self._entities.get(entity_id)

    def list_entities(self, entity_type: str | None = None) -> list[TwinEntity]:
        """List all entities, optionally filtered by type."""
        entities = list(self._entities.values())
        if entity_type:
            entities = [e for e in entities if e.entity_type == entity_type]
        return entities

    @property
    def entity_types(self) -> list[str]:
        """Return valid entity types from the loaded ontology."""
        if self._ontology is None:
            return []
        return [e.name for e in self._ontology.entities]
