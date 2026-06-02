import { create } from "zustand";

import type {
  DomainConfig,
  RoutingDecision,
  SimulationPlugin,
  TwinEntity,
  TwinEvent,
} from "@/types/digital-twin";

// ── Mock Data ────────────────────────────────────────────────────────────

const mockDomains: DomainConfig[] = [
  {
    domain: "grocery",
    description: "Neighborhood grocery / kirana store digital twin",
    entities: ["store", "product", "customer", "inventory", "vendor", "order", "promotion", "forecast", "agent", "decision"],
    relationships: ["customer_purchased_product", "vendor_supplies_product", "product_located_in_shelf", "product_substitutes_product", "promotion_influences_product", "agent_recommended_decision"],
    events: ["sale_occurred", "inventory_adjusted", "stockout_detected", "forecast_updated", "promotion_started", "purchase_order_created", "shipment_received", "agent_decision_made", "human_approval_received"],
    agents: ["store_manager", "forecast", "inventory", "procurement", "financial", "marketing", "customer", "ceo"],
    simulations: ["demand_spike", "vendor_delay", "promotion_lift", "stockout_risk", "price_change", "waste_spoilage", "cash_flow_impact"],
    metrics: ["revenue", "gross_margin", "inventory_turns", "stockout_rate", "forecast_mape", "basket_size", "customer_retention", "nps"],
  },
];

const mockEntities: TwinEntity[] = [
  { id: "store-001", entityType: "store", domain: "grocery", state: { name: "Sharma General Store", location: "Sector 15, Noida" }, metadata: { tier: "gold" }, historyCount: 12, relationshipCount: 45, eventCount: 234, createdAt: "2024-01-15T08:00:00Z", updatedAt: "2024-06-01T14:30:00Z" },
  { id: "prod-001", entityType: "product", domain: "grocery", state: { name: "Tata Salt 1kg", sku: "SALT-001", price: 28 }, metadata: { category: "staples" }, historyCount: 8, relationshipCount: 12, eventCount: 89, createdAt: "2024-01-15T08:00:00Z", updatedAt: "2024-06-01T10:00:00Z" },
  { id: "prod-002", entityType: "product", domain: "grocery", state: { name: "Amul Butter 500g", sku: "BUTR-001", price: 280 }, metadata: { category: "dairy" }, historyCount: 15, relationshipCount: 8, eventCount: 156, createdAt: "2024-01-15T08:00:00Z", updatedAt: "2024-06-01T12:15:00Z" },
  { id: "cust-001", entityType: "customer", domain: "grocery", state: { name: "Priya Sharma", segment: "loyal" }, metadata: { lifetime_value: 45000 }, historyCount: 3, relationshipCount: 22, eventCount: 67, createdAt: "2024-02-01T09:00:00Z", updatedAt: "2024-05-30T16:00:00Z" },
  { id: "inv-001", entityType: "inventory", domain: "grocery", state: { product_id: "prod-001", on_hand: 42, reorder_point: 20 }, metadata: {}, historyCount: 30, relationshipCount: 2, eventCount: 312, createdAt: "2024-01-15T08:00:00Z", updatedAt: "2024-06-01T14:00:00Z" },
];

const mockRoutingDecisions: RoutingDecision[] = [
  { taskType: "entity_extraction", selectedProvider: "ollama", reason: "Local reasoning for private data", riskLevel: "low", fallbackProviders: ["codex"], estimatedCost: 0.0, estimatedLatencyMs: 800, decidedAt: "2024-06-01T14:30:00Z" },
  { taskType: "mvp_scaffolding", selectedProvider: "codex", reason: "Fast MVP implementation", riskLevel: "low", fallbackProviders: ["opus"], estimatedCost: 0.02, estimatedLatencyMs: 2000, decidedAt: "2024-06-01T14:31:00Z" },
  { taskType: "security_review", selectedProvider: "opus", reason: "Production-grade security review", riskLevel: "high", fallbackProviders: ["codex"], estimatedCost: 0.15, estimatedLatencyMs: 5000, decidedAt: "2024-06-01T14:32:00Z" },
  { taskType: "semantic_tagging", selectedProvider: "ollama", reason: "Context-heavy local task", riskLevel: "low", fallbackProviders: ["codex"], estimatedCost: 0.0, estimatedLatencyMs: 600, decidedAt: "2024-06-01T14:33:00Z" },
  { taskType: "architecture_review", selectedProvider: "opus", reason: "Complex architecture reasoning", riskLevel: "critical", fallbackProviders: ["codex"], estimatedCost: 0.12, estimatedLatencyMs: 4500, decidedAt: "2024-06-01T14:34:00Z" },
];

const mockSimulations: SimulationPlugin[] = [
  { domain: "grocery", type: "demand_spike", description: "Simulate sudden demand increase" },
  { domain: "grocery", type: "vendor_delay", description: "Simulate vendor delivery delay" },
  { domain: "grocery", type: "promotion_lift", description: "Simulate promotional campaign impact" },
  { domain: "grocery", type: "stockout_risk", description: "Assess stockout risk" },
  { domain: "grocery", type: "price_change", description: "Simulate price elasticity" },
  { domain: "grocery", type: "waste_spoilage", description: "Simulate perishable spoilage" },
  { domain: "grocery", type: "cash_flow_impact", description: "Simulate cash flow impact" },
];

// ── Store ────────────────────────────────────────────────────────────────

interface DigitalTwinState {
  domains: DomainConfig[];
  entities: TwinEntity[];
  routingDecisions: RoutingDecision[];
  simulations: SimulationPlugin[];
  selectedDomain: string;
  setSelectedDomain: (domain: string) => void;
}

export const useDigitalTwinStore = create<DigitalTwinState>((set) => ({
  domains: mockDomains,
  entities: mockEntities,
  routingDecisions: mockRoutingDecisions,
  simulations: mockSimulations,
  selectedDomain: "grocery",
  setSelectedDomain: (domain) => set({ selectedDomain: domain }),
}));
