export interface Score {
  label: string;
  value: number;
  target: number;
}

export interface Reflection {
  id: string;
  title: string;
  observation: string;
  action: string;
  date: string;
}

export interface Evaluation {
  id: string;
  agentId: string;
  level: number;
  title: string;
  score: number;
  summary: string;
  scores: Score[];
  reflections: Reflection[];
  recordedAt: string;
}
