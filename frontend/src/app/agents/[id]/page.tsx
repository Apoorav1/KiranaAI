"use client";

import { useParams } from "next/navigation";

import { AgentAvatar } from "@/components/agents/AgentAvatar";
import { AgentConversation } from "@/components/agents/AgentConversation";
import { Badge } from "@/components/common/Badge";
import { Card } from "@/components/common/Card";
import { EmptyState } from "@/components/common/EmptyState";
import { useAgentsStore } from "@/store/agents";

const toneMap = {
  healthy: "success",
  warning: "warning",
  critical: "danger",
  thinking: "info"
} as const;

export default function AgentDetailPage() {
  const params = useParams<{ id: string }>();
  const agent = useAgentsStore((state) =>
    state.agents.find((item) => item.id === params.id)
  );

  if (!agent) {
    return <EmptyState title="Agent not found" description="The selected agent could not be located in the mission control mesh." />;
  }

  return (
    <div className="space-y-6">
      <Card className="grid gap-6 lg:grid-cols-[0.85fr_1.15fr]">
        <div className="flex flex-col gap-4">
          <AgentAvatar emoji={agent.emoji} code={agent.code} status={agent.status} size="lg" />
          <div>
            <div className="flex items-center gap-2">
              <h1 className="text-3xl font-semibold text-slate-50">{agent.name}</h1>
              <Badge variant={toneMap[agent.status]}>{agent.status}</Badge>
            </div>
            <p className="mt-2 text-slate-400">{agent.role}</p>
          </div>
          <div className="rounded-2xl border border-slate-800 bg-slate-950/70 p-4 text-sm text-slate-300">
            <p className="font-medium text-slate-100">Personality</p>
            <p className="mt-2 leading-6">{agent.personality}</p>
          </div>
          <div className="rounded-2xl border border-dashed border-slate-700 p-4 text-sm text-slate-300">
            <p className="font-medium text-slate-100">Primary objective</p>
            <p className="mt-2 leading-6">{agent.objective}</p>
          </div>
        </div>
        <div className="grid gap-4 md:grid-cols-3">
          {agent.kpis.map((kpi) => (
            <div key={kpi.label} className="rounded-2xl border border-slate-800 bg-slate-950/70 p-4">
              <p className="text-xs uppercase tracking-[0.16em] text-slate-500">{kpi.label}</p>
              <p className="mt-3 text-2xl font-semibold text-slate-50">{kpi.value}</p>
              <p className="mt-2 text-sm text-emerald-300">{kpi.trend > 0 ? "+" : ""}{kpi.trend}% vs prior window</p>
            </div>
          ))}
          <div className="rounded-2xl border border-slate-800 bg-slate-950/70 p-4 md:col-span-3">
            <p className="text-sm font-medium text-slate-100">Evaluation scores</p>
            <div className="mt-4 grid gap-3 md:grid-cols-3">
              {agent.evaluationScores.map((score) => (
                <div key={score.label} className="rounded-xl border border-slate-800 bg-slate-900/70 p-3">
                  <p className="text-xs uppercase tracking-[0.16em] text-slate-500">{score.label}</p>
                  <p className="mt-2 text-xl font-semibold text-emerald-300">{score.score}</p>
                </div>
              ))}
            </div>
          </div>
        </div>
      </Card>

      <div className="grid gap-6 xl:grid-cols-[1.1fr_0.9fr]">
        <AgentConversation messages={agent.conversationHistory} />
        <Card>
          <h2 className="text-lg font-semibold text-slate-50">Memory Explorer</h2>
          <div className="mt-4 space-y-3">
            {agent.memories.map((memory) => (
              <div key={memory.id} className="rounded-2xl border border-slate-800 bg-slate-950/70 p-4">
                <div className="flex items-center justify-between gap-3">
                  <p className="font-medium text-slate-100">{memory.title}</p>
                  <span className="text-xs text-slate-500">{memory.updatedAt}</span>
                </div>
                <p className="mt-2 text-sm leading-6 text-slate-300">{memory.summary}</p>
                <p className="mt-3 text-xs uppercase tracking-[0.16em] text-emerald-300">Confidence {memory.confidence}%</p>
              </div>
            ))}
          </div>
        </Card>
      </div>

      <Card>
        <h2 className="text-lg font-semibold text-slate-50">Learning History</h2>
        <div className="mt-4 grid gap-4 md:grid-cols-2 xl:grid-cols-3">
          {agent.learningHistory.map((entry) => (
            <div key={entry.id} className="rounded-2xl border border-slate-800 bg-slate-950/70 p-4">
              <p className="text-xs uppercase tracking-[0.16em] text-slate-500">{entry.date}</p>
              <h3 className="mt-2 font-medium text-slate-100">{entry.title}</h3>
              <p className="mt-2 text-sm leading-6 text-slate-300">{entry.description}</p>
              <p className="mt-3 text-sm text-emerald-300">{entry.impact}</p>
            </div>
          ))}
        </div>
      </Card>
    </div>
  );
}
