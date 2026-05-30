"use client";

import { Activity, AlertTriangle, IndianRupee, Layers3, RotateCw } from "lucide-react";

import { Badge } from "@/components/common/Badge";
import { Card } from "@/components/common/Card";
import { DecisionCard } from "@/components/decisions/DecisionCard";
import { MetricCard } from "@/components/charts/MetricCard";
import { TrendChart } from "@/components/charts/TrendChart";
import {
  allAgentMessages,
  commandMetrics,
  revenueTrend,
  todayRecommendations
} from "@/lib/mock-data";
import { useAgentsStore } from "@/store/agents";
import { useDecisionsStore } from "@/store/decisions";

const icons = [IndianRupee, AlertTriangle, Activity, RotateCw];

export default function CommandCenterPage() {
  const agents = useAgentsStore((state) => state.agents);
  const decisions = useDecisionsStore((state) => state.decisions);
  const pendingDecisions = decisions.filter((decision) => decision.status === "pending");

  return (
    <div className="space-y-6">
      <section className="flex flex-col gap-4 lg:flex-row lg:items-end lg:justify-between">
        <div>
          <p className="text-sm uppercase tracking-[0.2em] text-emerald-300">Store Command Center</p>
          <h1 className="mt-2 text-3xl font-semibold text-slate-50">Real-time store health and autonomous operations</h1>
          <p className="mt-3 max-w-3xl text-sm leading-6 text-slate-400">
            Monitor revenue, stock health, agent coordination, and approval-ready decisions from a single mission control surface.
          </p>
        </div>
        <Badge variant="info">{agents.length} agents active</Badge>
      </section>

      <section className="grid gap-4 md:grid-cols-2 xl:grid-cols-4">
        {commandMetrics.map((metric, index) => {
          const Icon = icons[index];
          return <MetricCard key={metric.title} {...metric} icon={Icon} />;
        })}
      </section>

      <section className="grid gap-6 xl:grid-cols-[1.35fr_0.65fr]">
        <TrendChart
          title="Weekly revenue pulse"
          description="Live trading line for neighborhood commerce performance."
          data={revenueTrend}
        />
        <Card className="space-y-4">
          <div className="flex items-center justify-between">
            <div>
              <h2 className="text-lg font-semibold text-slate-50">Agent activity feed</h2>
              <p className="text-sm text-slate-400">Latest cross-agent messages and escalations.</p>
            </div>
            <Layers3 className="h-5 w-5 text-emerald-300" />
          </div>
          <div className="space-y-3">
            {allAgentMessages.slice(0, 6).map((message) => (
              <div key={message.id} className="rounded-2xl border border-slate-800 bg-slate-950/70 p-4">
                <div className="flex items-center gap-2 text-xs uppercase tracking-[0.18em] text-slate-500">
                  <span>{message.type}</span>
                  <span>•</span>
                  <span>{message.timestamp}</span>
                </div>
                <p className="mt-2 text-sm font-medium text-slate-100">{message.from} → {message.to}</p>
                <p className="mt-2 text-sm leading-6 text-slate-300">{message.content}</p>
              </div>
            ))}
          </div>
        </Card>
      </section>

      <section className="grid gap-6 xl:grid-cols-[1.1fr_0.9fr]">
        <div className="space-y-4">
          <div>
            <h2 className="text-xl font-semibold text-slate-50">Active decisions pending approval</h2>
            <p className="text-sm text-slate-400">High-confidence recommendations prepared by the agent mesh.</p>
          </div>
          <div className="grid gap-4">
            {pendingDecisions.map((decision) => (
              <DecisionCard key={decision.id} decision={decision} />
            ))}
          </div>
        </div>
        <Card className="space-y-5">
          <div>
            <h2 className="text-xl font-semibold text-slate-50">Today’s recommendations</h2>
            <p className="text-sm text-slate-400">Commerce actions surfaced by the operating system.</p>
          </div>
          <div className="space-y-3">
            {todayRecommendations.map((recommendation, index) => (
              <div key={recommendation} className="flex gap-3 rounded-2xl border border-slate-800 bg-slate-950/70 p-4 text-sm text-slate-300">
                <span className="flex h-7 w-7 shrink-0 items-center justify-center rounded-full bg-emerald-500/10 text-xs font-semibold text-emerald-200">
                  {index + 1}
                </span>
                <span className="leading-6">{recommendation}</span>
              </div>
            ))}
          </div>
        </Card>
      </section>
    </div>
  );
}
