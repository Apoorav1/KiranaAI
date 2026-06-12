from __future__ import annotations

import asyncio

from app.digital_twin import DigitalTwinFactory
from app.digital_twin.domain_registry import DomainRegistry
from app.digital_twin.event_service import EventService
from app.digital_twin.ingestion import InMemoryIngestionSink, IngestionFramework
from app.digital_twin.models import DomainConfig
from app.digital_twin.ontology import OntologyBuilder
from app.digital_twin.state_engine import StateEngine


def test_domain_registry_loads_yaml_and_ignores_empty_files(tmp_path) -> None:
    domains_dir = tmp_path / "domains"
    domains_dir.mkdir()
    (domains_dir / "empty.yaml").write_text("", encoding="utf-8")
    (domains_dir / "grocery.yaml").write_text(
        "\n".join(
            [
                "schema_version: 1",
                "domain: grocery",
                "description: Grocery domain",
                "entities:",
                "  - Store",
                "events:",
                "  - sale.occurred",
            ]
        ),
        encoding="utf-8",
    )

    registry = DomainRegistry()
    registry.load_all(domains_dir)

    assert registry.get_domain("missing") is None
    assert registry.get_domain("grocery") is not None
    assert [domain.domain for domain in registry.list_domains()] == ["grocery"]


def test_domain_registry_registers_programmatic_domain() -> None:
    registry = DomainRegistry()
    config = DomainConfig(domain="grocery", entities=["Store"])

    registry.register(config)

    assert registry.get_domain("grocery") == config


def test_domain_registry_ignores_missing_directory(tmp_path) -> None:
    registry = DomainRegistry()

    registry.load_all(tmp_path / "missing")

    assert registry.list_domains() == []


def test_ontology_builder_creates_deterministic_ontology_from_config() -> None:
    config = DomainConfig(
        schema_version=3,
        domain="grocery",
        entities=["Store", "Product"],
        relationships=["stocks"],
        events=["sale.occurred"],
    )

    ontology = OntologyBuilder().build_from_domain_config(config)

    assert ontology.domain == "grocery"
    assert ontology.version == 3
    assert [entity.name for entity in ontology.entities] == ["Store", "Product"]
    assert [relationship.name for relationship in ontology.relationships] == ["stocks"]
    assert [event.name for event in ontology.events] == ["sale.occurred"]


def test_digital_twin_factory_bootstraps_registered_domain() -> None:
    registry = DomainRegistry()
    registry.register(
        DomainConfig(
            domain="grocery",
            entities=["Store"],
            events=["sale.occurred"],
        )
    )
    factory = DigitalTwinFactory(
        domain_registry=registry,
        ontology_builder=OntologyBuilder(),
        ingestion_framework=IngestionFramework(EventService(), InMemoryIngestionSink()),
        event_service=EventService(),
        state_engine=StateEngine(),
    )

    payload = asyncio.run(factory.bootstrap_domain("grocery"))

    assert payload == {
        "domain": "grocery",
        "status": "bootstrapped",
        "entities": ["Store"],
        "events": ["sale.occurred"],
    }
