"use client";

import { useMemo, useState } from "react";
import {
  Background,
  Controls,
  MiniMap,
  ReactFlow,
  ReactFlowProvider,
  type Edge,
  type Node
} from "@xyflow/react";
import "@xyflow/react/dist/style.css";

import { Card } from "@/components/common/Card";
import { EmptyState } from "@/components/common/EmptyState";
import type { GraphEdge, GraphNode, KnowledgeEntity } from "@/types/knowledge";

interface KnowledgeGraphProps {
  nodes: GraphNode[];
  edges: GraphEdge[];
}

const colorMap: Record<KnowledgeEntity, string> = {
  customer: "#34d399",
  product: "#38bdf8",
  supplier: "#f59e0b",
  order: "#a78bfa",
  promotion: "#f472b6"
};

function KnowledgeGraphCanvas({ nodes, edges }: KnowledgeGraphProps) {
  const [search, setSearch] = useState("");
  const [entityFilter, setEntityFilter] = useState<KnowledgeEntity | "all">("all");

  const filteredNodes = useMemo(() => {
    return nodes.filter((node) => {
      const matchesFilter = entityFilter === "all" || node.entityType === entityFilter;
      const matchesSearch = node.label.toLowerCase().includes(search.toLowerCase());
      return matchesFilter && matchesSearch;
    });
  }, [entityFilter, nodes, search]);

  const visibleNodeIds = new Set(filteredNodes.map((node) => node.id));

  const flowNodes: Node[] = filteredNodes.map((node) => ({
    id: node.id,
    position: node.position,
    data: { label: node.label },
    style: {
      borderRadius: 18,
      border: `1px solid ${colorMap[node.entityType]}55`,
      background: "#020617",
      color: "#e2e8f0",
      padding: 10,
      width: 190,
      boxShadow: `0 0 0 1px ${colorMap[node.entityType]}22`
    }
  }));

  const flowEdges: Edge[] = edges
    .filter((edge) => visibleNodeIds.has(edge.source) && visibleNodeIds.has(edge.target))
    .map((edge) => ({
      id: edge.id,
      source: edge.source,
      target: edge.target,
      label: edge.label,
      animated: edge.strength > 0.8,
      style: { stroke: "#334155" },
      labelStyle: { fill: "#cbd5e1", fontSize: 12 }
    }));

  return (
    <Card className="space-y-4">
      <div className="flex flex-col gap-3 lg:flex-row lg:items-center lg:justify-between">
        <div>
          <h3 className="text-lg font-semibold text-slate-50">Knowledge Graph</h3>
          <p className="text-sm text-slate-400">Explore live relationships between customers, products, suppliers, orders, and promotions.</p>
        </div>
        <div className="flex flex-col gap-3 sm:flex-row">
          <input
            value={search}
            onChange={(event) => setSearch(event.target.value)}
            placeholder="Search entities..."
            className="rounded-2xl border border-slate-800 bg-slate-950/80 px-4 py-3 text-sm text-slate-100 placeholder:text-slate-500"
          />
          <select
            value={entityFilter}
            onChange={(event) => setEntityFilter(event.target.value as KnowledgeEntity | "all")}
            className="rounded-2xl border border-slate-800 bg-slate-950/80 px-4 py-3 text-sm text-slate-100"
          >
            <option value="all">All entities</option>
            <option value="customer">Customers</option>
            <option value="product">Products</option>
            <option value="supplier">Suppliers</option>
            <option value="order">Orders</option>
            <option value="promotion">Promotions</option>
          </select>
        </div>
      </div>
      {flowNodes.length ? (
        <div className="h-[520px] overflow-hidden rounded-2xl border border-slate-800 bg-slate-950/60">
          <ReactFlow nodes={flowNodes} edges={flowEdges} fitView>
            <MiniMap pannable zoomable style={{ background: "#020617" }} />
            <Controls />
            <Background color="#1e293b" gap={24} />
          </ReactFlow>
        </div>
      ) : (
        <EmptyState title="No entities found" description="Adjust the search query or entity filter to reveal relationships." />
      )}
    </Card>
  );
}

export function KnowledgeGraph(props: KnowledgeGraphProps) {
  return (
    <ReactFlowProvider>
      <KnowledgeGraphCanvas {...props} />
    </ReactFlowProvider>
  );
}
