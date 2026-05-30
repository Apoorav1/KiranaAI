import { create } from "zustand";

import { agents as initialAgents } from "@/lib/mock-data";
import type { Agent, AgentStatus } from "@/types/agent";

interface AgentsState {
  agents: Agent[];
  selectedAgentId?: string;
  setSelectedAgent: (id: string) => void;
  updateAgentStatus: (id: string, status: AgentStatus) => void;
}

export const useAgentsStore = create<AgentsState>((set) => ({
  agents: initialAgents,
  selectedAgentId: initialAgents[0]?.id,
  setSelectedAgent: (id) => set({ selectedAgentId: id }),
  updateAgentStatus: (id, status) =>
    set((state) => ({
      agents: state.agents.map((agent) =>
        agent.id === id ? { ...agent, status } : agent
      )
    }))
}));
