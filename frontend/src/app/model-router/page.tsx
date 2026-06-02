"use client";

import { Activity, DollarSign, Router, Timer } from "lucide-react";

import { Badge } from "@/components/common/Badge";
import { Card } from "@/components/common/Card";
import { MetricCard } from "@/components/charts/MetricCard";
import { useDigitalTwinStore } from "@/store/digital-twin";
import type { ModelProvider } from "@/types/digital-twin";

const providerLabel: Record<ModelProvider, string> = {
  ollama: "🏠 Ollama (Local)",
  codex: "⚡ Codex (MVP)",
  opus: "🧠 Opus (Production)",
};

const providerBadge: Record<ModelProvider, "success" | "warning" | "info"> = {
  ollama: "success",
  codex: "warning",
  opus: "info",
};

export default function ModelRouterPage() {
  const { routingDecisions } = useDigitalTwinStore();

  const ollamaCount = routingDecisions.filter((d) => d.selectedProvider === "ollama").length;
  const codexCount = routingDecisions.filter((d) => d.selectedProvider === "codex").length;
  const opusCount = routingDecisions.filter((d) => d.selectedProvider === "opus").length;
  const totalCost = routingDecisions.reduce((sum, d) => sum + (d.estimatedCost ?? 0), 0);

  return (
    <div className="space-y-6">
      <div>
        <p className="text-sm uppercase tracking-[0.2em] text-emerald-300">Model Router</p>
        <h1 className="mt-2 text-3xl font-semibold text-slate-50">Model routing decisions and audit log</h1>
        <p className="mt-1 text-sm text-slate-400">Right model for the right task — Ollama for local, Codex for speed, Opus for quality.</p>
      </div>

      {/* Provider Distribution */}
      <div className="grid gap-4 md:grid-cols-4">
        <MetricCard title="Ollama (Local)" value={String(ollamaCount)} delta="private & low-risk" tone="success" icon={Activity} />
        <MetricCard title="Codex (MVP)" value={String(codexCount)} delta="speed & iteration" tone="warning" icon={Timer} />
        <MetricCard title="Opus (Production)" value={String(opusCount)} delta="quality & security" tone="info" icon={Router} />
        <MetricCard title="Est. Total Cost" value={`$${totalCost.toFixed(2)}`} delta={`across ${routingDecisions.length} tasks`} tone="info" icon={DollarSign} />
      </div>

      {/* Routing Decisions Table */}
      <Card>
        <div className="mb-4 flex items-center justify-between">
          <h2 className="text-lg font-semibold text-slate-100">Routing Decision Log</h2>
          <Badge variant="info">{routingDecisions.length} decisions</Badge>
        </div>
        <div className="overflow-x-auto">
          <table className="w-full text-sm">
            <thead>
              <tr className="border-b border-slate-800 text-left text-slate-400">
                <th className="pb-3 pr-4">Task</th>
                <th className="pb-3 pr-4">Model Selected</th>
                <th className="pb-3 pr-4">Reason</th>
                <th className="pb-3 pr-4">Risk</th>
                <th className="pb-3 pr-4 text-right">Cost</th>
                <th className="pb-3 text-right">Latency</th>
              </tr>
            </thead>
            <tbody>
              {routingDecisions.map((decision, i) => (
                <tr key={i} className="border-b border-slate-800/50 text-slate-300">
                  <td className="py-3 pr-4 font-medium">{decision.taskType.replace(/_/g, " ")}</td>
                  <td className="py-3 pr-4">
                    <Badge variant={providerBadge[decision.selectedProvider]}>
                      {providerLabel[decision.selectedProvider]}
                    </Badge>
                  </td>
                  <td className="py-3 pr-4 text-xs text-slate-400">{decision.reason}</td>
                  <td className="py-3 pr-4">
                    <Badge variant={
                      decision.riskLevel === "critical" ? "danger"
                        : decision.riskLevel === "high" ? "warning"
                          : "outline"
                    }>
                      {decision.riskLevel}
                    </Badge>
                  </td>
                  <td className="py-3 pr-4 text-right font-mono text-xs">
                    {decision.estimatedCost != null ? `$${decision.estimatedCost.toFixed(3)}` : "—"}
                  </td>
                  <td className="py-3 text-right font-mono text-xs">
                    {decision.estimatedLatencyMs != null ? `${decision.estimatedLatencyMs}ms` : "—"}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </Card>

      {/* Routing Rules Overview */}
      <Card>
        <h2 className="mb-4 text-lg font-semibold text-slate-100">Routing Strategy</h2>
        <div className="grid gap-4 md:grid-cols-3">
          <div className="rounded-xl border border-emerald-500/20 bg-emerald-500/5 p-4">
            <p className="text-sm font-semibold text-emerald-300">🏠 Ollama (Local)</p>
            <ul className="mt-2 space-y-1 text-xs text-slate-400">
              <li>• Entity extraction & classification</li>
              <li>• Semantic tagging & memory summarization</li>
              <li>• Context compression & local RAG</li>
              <li>• Schema matching & normalization</li>
            </ul>
          </div>
          <div className="rounded-xl border border-amber-500/20 bg-amber-500/5 p-4">
            <p className="text-sm font-semibold text-amber-300">⚡ Codex (MVP Speed)</p>
            <ul className="mt-2 space-y-1 text-xs text-slate-400">
              <li>• MVP scaffolding & rapid prototyping</li>
              <li>• Backend APIs & frontend components</li>
              <li>• Test generation & UI wiring</li>
              <li>• Data pipeline prototypes</li>
            </ul>
          </div>
          <div className="rounded-xl border border-sky-500/20 bg-sky-500/5 p-4">
            <p className="text-sm font-semibold text-sky-300">🧠 Opus (Production)</p>
            <ul className="mt-2 space-y-1 text-xs text-slate-400">
              <li>• Production code & architecture review</li>
              <li>• Security & reliability review</li>
              <li>• Complex agent & simulation design</li>
              <li>• Ontology quality & model correctness</li>
            </ul>
          </div>
        </div>
      </Card>
    </div>
  );
}
