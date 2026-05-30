"use client";

import { AgentCard } from "@/components/agents/AgentCard";
import { Card } from "@/components/common/Card";
import { useAgentsStore } from "@/store/agents";

export default function AgentsPage() {
  const agents = useAgentsStore((state) => state.agents);

  return (
    <div className="space-y-6">
      <div>
        <p className="text-sm uppercase tracking-[0.2em] text-emerald-300">Agent Dashboard</p>
        <h1 className="mt-2 text-3xl font-semibold text-slate-50">All 8 autonomous agents at a glance</h1>
        <p className="mt-3 text-sm text-slate-400">Track status, health, active tasks, and performance across the operating system.</p>
      </div>
      <div className="grid gap-4 xl:grid-cols-2">
        {agents.map((agent) => (
          <AgentCard key={agent.id} agent={agent} />
        ))}
      </div>
      <Card>
        <h2 className="text-xl font-semibold text-slate-50">Performance leaderboard</h2>
        <div className="mt-5 grid gap-3 md:grid-cols-2 xl:grid-cols-4">
          {[...agents]
            .sort((a, b) => b.performance - a.performance)
            .map((agent, index) => (
              <div key={agent.id} className="rounded-2xl border border-slate-800 bg-slate-950/70 p-4">
                <p className="text-xs uppercase tracking-[0.16em] text-slate-500">Rank #{index + 1}</p>
                <p className="mt-2 font-medium text-slate-100">{agent.name}</p>
                <p className="mt-3 text-3xl font-semibold text-emerald-300">{agent.performance}</p>
                <p className="mt-1 text-sm text-slate-400">{agent.activeTasks} active tasks</p>
              </div>
            ))}
        </div>
      </Card>
    </div>
  );
}
