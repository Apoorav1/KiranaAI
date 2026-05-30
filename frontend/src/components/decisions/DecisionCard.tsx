"use client";

import { Check, X } from "lucide-react";

import { Badge } from "@/components/common/Badge";
import { Card } from "@/components/common/Card";
import type { Decision } from "@/types/decision";

interface DecisionCardProps {
  decision: Decision;
  onApprove?: () => void;
  onReject?: () => void;
}

const statusTone = {
  pending: "warning",
  approved: "success",
  rejected: "danger"
} as const;

export function DecisionCard({ decision, onApprove, onReject }: DecisionCardProps) {
  return (
    <Card className="space-y-4">
      <div className="flex flex-col gap-3 md:flex-row md:items-start md:justify-between">
        <div>
          <div className="flex flex-wrap items-center gap-2">
            <h3 className="text-lg font-semibold text-slate-50">{decision.title}</h3>
            <Badge variant={statusTone[decision.status]}>{decision.status}</Badge>
          </div>
          <p className="mt-2 text-sm text-slate-400">{decision.category} • Requested by {decision.requestedBy}</p>
        </div>
        <div className="text-sm text-slate-400">Confidence {decision.confidence}%</div>
      </div>
      <p className="text-sm leading-6 text-slate-300">{decision.summary}</p>
      <div className="rounded-2xl border border-slate-800 bg-slate-950/70 p-4 text-sm text-slate-300">
        <p className="font-medium text-slate-100">Projected impact</p>
        <p className="mt-1">{decision.impact}</p>
      </div>
      <div className="flex flex-wrap gap-3">
        {decision.status === "pending" ? (
          <>
            <button
              onClick={onApprove}
              className="inline-flex items-center gap-2 rounded-2xl bg-emerald-500 px-4 py-2 text-sm font-medium text-slate-950 transition hover:bg-emerald-400"
            >
              <Check className="h-4 w-4" /> Approve
            </button>
            <button
              onClick={onReject}
              className="inline-flex items-center gap-2 rounded-2xl border border-slate-700 px-4 py-2 text-sm font-medium text-slate-100 transition hover:border-rose-500/40 hover:text-rose-200"
            >
              <X className="h-4 w-4" /> Reject
            </button>
          </>
        ) : (
          <p className="text-sm text-slate-400">Outcome: {decision.outcome}</p>
        )}
      </div>
    </Card>
  );
}
