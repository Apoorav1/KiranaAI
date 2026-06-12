"""Ingestion framework contracts for digital twin foundation."""

from .base import IngestionSink, IngestionSource, RecordParser
from .framework import InMemoryIngestionSink, InMemoryIngestionSource, IngestionFramework

__all__ = [
    "IngestionSource",
    "RecordParser",
    "IngestionSink",
    "InMemoryIngestionSource",
    "InMemoryIngestionSink",
    "IngestionFramework",
]
