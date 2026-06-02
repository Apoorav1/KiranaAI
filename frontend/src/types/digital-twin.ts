// Digital Twin Factory types

export type ModelProvider = "ollama" | "codex" | "opus";
export type RiskLevel = "low" | "medium" | "high" | "critical";

export interface RoutingDecision {
  taskType: string;
  selectedProvider: ModelProvider;
  reason: string;
  riskLevel: RiskLevel;
  fallbackProviders: ModelProvider[];
  estimatedCost: number | null;
  estimatedLatencyMs: number | null;
  decidedAt: string;
}

export interface DomainConfig {
  domain: string;
  description: string;
  entities: string[];
  relationships: string[];
  events: string[];
  agents: string[];
  simulations: string[];
  metrics: string[];
}

export interface TwinEntity {
  id: string;
  entityType: string;
  domain: string;
  state: Record<string, unknown>;
  metadata: Record<string, unknown>;
  historyCount: number;
  relationshipCount: number;
  eventCount: number;
  createdAt: string;
  updatedAt: string;
}

export interface TwinEvent {
  eventId: string;
  eventType: string;
  entityId: string;
  entityType: string;
  domain: string;
  payload: Record<string, unknown>;
  occurredAt: string;
  source: string;
  correlationId: string | null;
}

export interface SimulationPlugin {
  domain: string;
  type: string;
  description: string;
}

export interface SimulationRun {
  runId: string;
  simulationType: string;
  domain: string;
  status: "pending" | "running" | "completed" | "failed";
  summary: Record<string, unknown>;
  startedAt: string;
  completedAt: string | null;
}

export interface RoutingRule {
  taskPattern: string;
  provider: ModelProvider;
  reason: string;
  maxRisk: RiskLevel;
  estimatedCost: number | null;
  estimatedLatencyMs: number | null;
}
