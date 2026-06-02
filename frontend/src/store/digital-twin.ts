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
  // Store entity
  { id: "store-001", entityType: "store", domain: "grocery", state: { name: "Sharma General Store", location: "Sector 15, Noida", store_type: "Neighborhood Kirana" }, metadata: { tier: "gold" }, historyCount: 12, relationshipCount: 45, eventCount: 234, createdAt: "2024-01-15T08:00:00Z", updatedAt: "2024-06-01T14:30:00Z" },
  // Products from GroceryDataset.csv schema (Sub Category, Price, Discount, Rating, Title)
  { id: "prod-0001", entityType: "product", domain: "grocery", state: { name: "David's Cookies Mile High Peanut Butter Cake, 6.8 lbs", category: "Bakery & Desserts", price: 56.99, discount: "No Discount", rating: "Rated 4.3 out of 5 stars", currency: "$" }, metadata: { source: "GroceryDataset.csv", row_index: 0 }, historyCount: 5, relationshipCount: 8, eventCount: 42, createdAt: "2024-01-15T08:00:00Z", updatedAt: "2024-06-01T10:00:00Z" },
  { id: "prod-0002", entityType: "product", domain: "grocery", state: { name: "Kirkland Signature Organic Extra Virgin Olive Oil, 2L", category: "Pantry & Dry Goods", price: 16.49, discount: "No Discount", rating: "Rated 4.7 out of 5 stars", currency: "$" }, metadata: { source: "GroceryDataset.csv", row_index: 15 }, historyCount: 12, relationshipCount: 6, eventCount: 98, createdAt: "2024-01-15T08:00:00Z", updatedAt: "2024-06-01T11:00:00Z" },
  { id: "prod-0003", entityType: "product", domain: "grocery", state: { name: "Frito Lay Variety Pack, 54 ct", category: "Snacks", price: 22.99, discount: "No Discount", rating: "Rated 4.5 out of 5 stars", currency: "$" }, metadata: { source: "GroceryDataset.csv", row_index: 30 }, historyCount: 20, relationshipCount: 15, eventCount: 245, createdAt: "2024-01-15T08:00:00Z", updatedAt: "2024-06-01T13:45:00Z" },
  { id: "prod-0004", entityType: "product", domain: "grocery", state: { name: "Starbucks French Roast Whole Bean Coffee, 40 oz", category: "Coffee", price: 24.99, discount: "No Discount", rating: "Rated 4.6 out of 5 stars", currency: "$" }, metadata: { source: "GroceryDataset.csv", row_index: 52 }, historyCount: 8, relationshipCount: 4, eventCount: 78, createdAt: "2024-01-20T08:00:00Z", updatedAt: "2024-06-01T09:30:00Z" },
  { id: "prod-0005", entityType: "product", domain: "grocery", state: { name: "Bounty Advanced Select-A-Size Paper Towels, 12 ct", category: "Paper & Plastic Products", price: 32.99, discount: "No Discount", rating: "Rated 4.8 out of 5 stars", currency: "$" }, metadata: { source: "GroceryDataset.csv", row_index: 80 }, historyCount: 6, relationshipCount: 3, eventCount: 55, createdAt: "2024-02-01T08:00:00Z", updatedAt: "2024-05-31T16:00:00Z" },
  // Customers from RetailTransactions_data_Kaggle.csv schema (Customer_Name, City, Customer_Category, Payment_Method)
  { id: "cust-0001", entityType: "customer", domain: "grocery", state: { name: "Stacey Price", city: "Los Angeles", category: "Homemaker", preferred_payment: "Mobile Payment" }, metadata: { source: "RetailTransactions_data_Kaggle.csv" }, historyCount: 8, relationshipCount: 22, eventCount: 67, createdAt: "2022-01-21T06:27:00Z", updatedAt: "2024-05-30T16:00:00Z" },
  { id: "cust-0002", entityType: "customer", domain: "grocery", state: { name: "Michelle Carlson", city: "San Francisco", category: "Professional", preferred_payment: "Cash" }, metadata: { source: "RetailTransactions_data_Kaggle.csv" }, historyCount: 12, relationshipCount: 18, eventCount: 45, createdAt: "2023-03-01T13:01:00Z", updatedAt: "2024-05-31T11:20:00Z" },
  { id: "cust-0003", entityType: "customer", domain: "grocery", state: { name: "Lisa Graves", city: "Houston", category: "Professional", preferred_payment: "Credit Card" }, metadata: { source: "RetailTransactions_data_Kaggle.csv" }, historyCount: 5, relationshipCount: 14, eventCount: 31, createdAt: "2024-03-21T15:37:00Z", updatedAt: "2024-06-01T08:00:00Z" },
  // Inventory entity
  { id: "inv-0001", entityType: "inventory", domain: "grocery", state: { product_id: "prod-0003", product_name: "Frito Lay Variety Pack", on_hand: 42, reorder_point: 20, velocity_per_day: 8 }, metadata: { stock_status: "healthy" }, historyCount: 30, relationshipCount: 2, eventCount: 312, createdAt: "2024-01-15T08:00:00Z", updatedAt: "2024-06-01T14:00:00Z" },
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
