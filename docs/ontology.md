# Grocery Ontology (Sprint 0)

Sprint 0 implements the foundation ontology contracts for the grocery digital twin.

## Entity Types

- Store
- Product
- InventoryItem
- Vendor
- Customer
- Basket
- Sale
- Promotion
- Event

## Ontology Source of Truth

Domain metadata is loaded from:
- [backend/app/digital_twin/domain_registry/domains/grocery.yaml](../backend/app/digital_twin/domain_registry/domains/grocery.yaml)

Ontology objects are built deterministically by:
- [backend/app/digital_twin/ontology/builder.py](../backend/app/digital_twin/ontology/builder.py)

Sprint 0 explicitly avoids model-generated ontology discovery and keeps ontology creation configuration-driven.
