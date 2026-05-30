import Link from "next/link";
import { Activity, BrainCircuit, ChevronRight } from "lucide-react";

import { AgentAvatar } from "@/components/agents/AgentAvatar";
import { Badge } from "@/components/common/Badge";
import { Card } from "@/components/common/Card";
import type { AgentCard as AgentCardType } from "@/types/agent";

interface AgentCardProps {
  agent: AgentCardType;
}

const toneMap = {
  healthy: "success",
  warning: "warning",
  critical: "danger",
  thinking: "info"
} as const;

export function AgentCard({ agent }: AgentCardProps) {
  return (
    <Card className="flex h-full flex-col gap-4">
      <div className="flex items-start justify-between gap-4">
        <div className="flex items-center gap-4">
          <AgentAvatar emoji={agent.emoji} code={agent.code} status={agent.status} />
          <div>
            <div className="flex items-center gap-2">
              <h3 className="text-lg font-semibold text-slate-50">{agent.name}</h3>
              <Badge variant={toneMap[agent.status]}>{agent.status}</Badge>
            </div>
            <p className="text-sm text-slate-400">{agent.role}</p>
          </div>
        </div>
        <Link
          href={`/agents/${agent.id}`}
          className="rounded-xl border border-slate-800 p-2 text-slate-400 transition hover:border-emerald-500/40 hover:text-emerald-200"
        >
          <ChevronRight className="h-4 w-4" />
        </Link>
      </div>
      <p className="text-sm leading-6 text-slate-300">{agent.recentActivity}</p>
      <div className="grid grid-cols-3 gap-3 text-sm">
        <div className="rounded-xl border border-slate-800 bg-slate-950/80 p-3">
          <div className="flex items-center gap-2 text-slate-500">
            <Activity className="h-4 w-4" /> Health
          </div>
          <p className="mt-2 text-xl font-semibold text-slate-50">{agent.health}%</p>
        </div>
        <div className="rounded-xl border border-slate-800 bg-slate-950/80 p-3">
          <div className="flex items-center gap-2 text-slate-500">
            <BrainCircuit className="h-4 w-4" /> Performance
          </div>
          <p className="mt-2 text-xl font-semibold text-slate-50">{agent.performance}</p>
        </div>
        <div className="rounded-xl border border-slate-800 bg-slate-950/80 p-3">
          <div className="text-slate-500">Active Tasks</div>
          <p className="mt-2 text-xl font-semibold text-slate-50">{agent.activeTasks}</p>
        </div>
      </div>
      <div className="rounded-xl border border-dashed border-slate-800 bg-slate-950/50 p-3 text-sm text-slate-400">
        Objective: <span className="text-slate-200">{agent.objective}</span>
      </div>
    </Card>
  );
}
