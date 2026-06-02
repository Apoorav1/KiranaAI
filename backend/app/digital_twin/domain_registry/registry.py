"""Domain Registry service — discovers and loads domain YAML configs."""

from __future__ import annotations

from pathlib import Path

import yaml

from app.digital_twin.models import DomainConfig

_DOMAINS_DIR = Path(__file__).parent / "domains"


class DomainRegistry:
    """Registry of available domains (grocery, pharmacy, etc.).

    Loads domain configurations from YAML files at startup.
    """

    def __init__(self) -> None:
        self._domains: dict[str, DomainConfig] = {}

    def load_all(self, domains_dir: Path | None = None) -> None:
        """Scan the domains directory and load all YAML configs."""
        search_dir = domains_dir or _DOMAINS_DIR
        if not search_dir.exists():
            return
        for path in search_dir.glob("*.yaml"):
            self._load_file(path)

    def _load_file(self, path: Path) -> None:
        with open(path, "r", encoding="utf-8") as fh:
            raw = yaml.safe_load(fh)
        if raw is None:
            return
        config = DomainConfig(**raw)
        self._domains[config.domain] = config

    def get_domain(self, name: str) -> DomainConfig | None:
        """Return a domain config by name, or None if not found."""
        return self._domains.get(name)

    def list_domains(self) -> list[DomainConfig]:
        """Return all registered domain configs."""
        return list(self._domains.values())

    def register(self, config: DomainConfig) -> None:
        """Programmatically register a domain config."""
        self._domains[config.domain] = config
