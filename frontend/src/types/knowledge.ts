export type KnowledgeEntity = "customer" | "product" | "supplier" | "order" | "promotion";

export interface GraphNode {
  id: string;
  label: string;
  entityType: KnowledgeEntity;
  position: {
    x: number;
    y: number;
  };
  metrics?: Record<string, string | number>;
}

export interface GraphEdge {
  id: string;
  source: string;
  target: string;
  label: string;
  strength: number;
}
