"use client";

import { useMemo, useState } from "react";

import { DebateViewer } from "@/components/agents/DebateViewer";
import { Card } from "@/components/common/Card";
import { DecisionCard } from "@/components/decisions/DecisionCard";
import { ReasoningViewer } from "@/components/decisions/ReasoningViewer";
import { useDecisionsStore } from "@/store/decisions";

export default function DecisionsPage() {
  const decisions = useDecisionsStore((state) => state.decisions);
  const approveDecision = useDecisionsStore((state) => state.approveDecision);
  const rejectDecision = useDecisionsStore((state) => state.rejectDecision);
  const [selectedDecisionId, setSelectedDecisionId] = useState<string>(decisions[0]?.id ?? "");

  const pendingDecisions = decisions.filter((decision) => decision.status === "pending");
  const history = decisions.filter((decision) => decision.status !== "pending");
  const selectedDecision = useMemo(
    () => decisions.find((decision) => decision.id === selectedDecisionId) ?? decisions[0],
    [decisions, selectedDecisionId]
  );

  return (
    <div className="space-y-6">
      <div>
        <p className="text-sm uppercase tracking-[0.2em] text-emerald-300">Decision Review Center</p>
        <h1 className="mt-2 text-3xl font-semibold text-slate-50">Approve, reject, and inspect agent reasoning</h1>
      </div>
      <div className="grid gap-6 xl:grid-cols-[1.05fr_0.95fr]">
        <div className="space-y-4">
          <Card>
            <h2 className="text-lg font-semibold text-slate-50">Pending decisions</h2>
            <div className="mt-4 grid gap-4">
              {pendingDecisions.map((decision) => (
                <div key={decision.id} onClick={() => setSelectedDecisionId(decision.id)} className="cursor-pointer text-left">
                  <DecisionCard
                    decision={decision}
                    onApprove={() => approveDecision(decision.id)}
                    onReject={() => rejectDecision(decision.id)}
                  />
                </div>
              ))}
            </div>
          </Card>
          <Card>
            <h2 className="text-lg font-semibold text-slate-50">Decision history</h2>
            <div className="mt-4 space-y-3">
              {history.map((decision) => (
                <div key={decision.id} className="rounded-2xl border border-slate-800 bg-slate-950/70 p-4">
                  <p className="font-medium text-slate-100">{decision.title}</p>
                  <p className="mt-2 text-sm text-slate-400">{decision.outcome}</p>
                </div>
              ))}
            </div>
          </Card>
        </div>
        <div className="space-y-4">
          {selectedDecision ? <ReasoningViewer reasoning={selectedDecision.reasoning} /> : null}
          {selectedDecision?.debate ? <DebateViewer debate={selectedDecision.debate} /> : null}
        </div>
      </div>
    </div>
  );
}
