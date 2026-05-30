import { create } from "zustand";

import { decisions as initialDecisions } from "@/lib/mock-data";
import type { Decision } from "@/types/decision";

interface DecisionsState {
  decisions: Decision[];
  approveDecision: (id: string) => void;
  rejectDecision: (id: string) => void;
}

export const useDecisionsStore = create<DecisionsState>((set) => ({
  decisions: initialDecisions,
  approveDecision: (id) =>
    set((state) => ({
      decisions: state.decisions.map((decision) =>
        decision.id === id
          ? {
              ...decision,
              status: "approved",
              outcome: "Approved from Decision Review Center.",
              approvals: decision.approvals.map((approval, index) =>
                index === 0
                  ? {
                      ...approval,
                      status: "approved",
                      timestamp: "Now"
                    }
                  : approval
              )
            }
          : decision
      )
    })),
  rejectDecision: (id) =>
    set((state) => ({
      decisions: state.decisions.map((decision) =>
        decision.id === id
          ? {
              ...decision,
              status: "rejected",
              outcome: "Rejected from Decision Review Center.",
              approvals: decision.approvals.map((approval, index) =>
                index === 0
                  ? {
                      ...approval,
                      status: "rejected",
                      timestamp: "Now"
                    }
                  : approval
              )
            }
          : decision
      )
    }))
}));
