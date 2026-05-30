export type AgentStatus = "healthy" | "warning" | "critical" | "thinking";
export type ConversationType = "direct" | "debate" | "escalation";
export type DebateStage =
  | "proposal"
  | "challenge"
  | "counter"
  | "risk"
  | "consensus"
  | "approval";

export interface AgentKpi {
  label: string;
  value: string;
  trend: number;
}

export interface AgentMessage {
  id: string;
  from: string;
  to: string;
  content: string;
  timestamp: string;
  type: ConversationType;
  stage?: DebateStage;
}

export interface AgentEvaluationScore {
  label: string;
  score: number;
}

export interface AgentMemoryItem {
  id: string;
  title: string;
  summary: string;
  confidence: number;
  updatedAt: string;
}

export interface AgentLearningItem {
  id: string;
  title: string;
  description: string;
  impact: string;
  date: string;
}

export interface AgentTask {
  id: string;
  title: string;
  priority: "low" | "medium" | "high";
  status: "queued" | "running" | "blocked" | "done";
}

export interface AgentCard {
  id: string;
  name: string;
  code: string;
  emoji: string;
  role: string;
  status: AgentStatus;
  health: number;
  recentActivity: string;
  activeTasks: number;
  performance: number;
  objective: string;
}

export interface Agent extends AgentCard {
  personality: string;
  kpis: AgentKpi[];
  evaluationScores: AgentEvaluationScore[];
  tasks: AgentTask[];
  memories: AgentMemoryItem[];
  learningHistory: AgentLearningItem[];
  conversationHistory: AgentMessage[];
}
