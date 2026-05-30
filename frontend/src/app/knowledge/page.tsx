import { KnowledgeGraph } from "@/components/knowledge/KnowledgeGraph";
import { knowledgeEdges, knowledgeNodes } from "@/lib/mock-data";

export default function KnowledgePage() {
  return (
    <div className="space-y-6">
      <div>
        <p className="text-sm uppercase tracking-[0.2em] text-emerald-300">Knowledge Graph</p>
        <h1 className="mt-2 text-3xl font-semibold text-slate-50">Living commerce memory for the neighborhood</h1>
        <p className="mt-3 max-w-3xl text-sm text-slate-400">
          Navigate relationships between customers, products, suppliers, orders, and promotions with React Flow-powered exploration.
        </p>
      </div>
      <KnowledgeGraph nodes={knowledgeNodes} edges={knowledgeEdges} />
    </div>
  );
}
