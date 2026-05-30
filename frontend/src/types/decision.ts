import type { DebateStage } from "@/types/agent";

export type DecisionStatus = "pending" | "approved" | "rejected";

export interface Approval {
  actor: string;
  status: "pending" | "approved" | "rejected";
  timestamp?: string;
  note?: string;
}

export interface DebateSession {
  id: string;
  topic: string;
  stage: DebateStage;
  participants: string[];
  highlights: string[];
  riskLevel: "low" | "medium" | "high";
}

export interface Decision {
  id: string;
  title: string;
  category: string;
  summary: string;
  requestedBy: string;
  confidence: number;
  impact: string;
  status: DecisionStatus;
  recommendation: "approve" | "hold" | "reject";
  createdAt: string;
  approvals: Approval[];
  reasoning: string[];
  debate?: DebateSession;
  outcome?: string;
}
