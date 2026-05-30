"use client";

import { useMemo, useState } from "react";

import { AgentConversation } from "@/components/agents/AgentConversation";
import { DebateViewer } from "@/components/agents/DebateViewer";
import { Card } from "@/components/common/Card";
import { allAgentMessages, decisions } from "@/lib/mock-data";
import { useAgentsStore } from "@/store/agents";
import type { ConversationType } from "@/types/agent";

export default function ConversationsPage() {
  const agents = useAgentsStore((state) => state.agents);
  const [selectedAgent, setSelectedAgent] = useState<string>("all");
  const [selectedType, setSelectedType] = useState<ConversationType | "all">("all");

  const filteredMessages = useMemo(() => {
    return allAgentMessages.filter((message) => {
      const matchesAgent =
        selectedAgent === "all" || message.from === selectedAgent || message.to === selectedAgent;
      const matchesType = selectedType === "all" || message.type === selectedType;
      return matchesAgent && matchesType;
    });
  }, [selectedAgent, selectedType]);

  const latestDebate = decisions.find((decision) => decision.debate)?.debate;

  return (
    <div className="space-y-6">
      <div>
        <p className="text-sm uppercase tracking-[0.2em] text-emerald-300">Agent Conversations</p>
        <h1 className="mt-2 text-3xl font-semibold text-slate-50">Live collaboration across the agent mesh</h1>
        <p className="mt-3 text-sm text-slate-400">Filter by agent or conversation type and inspect full debate stages from proposal to approval.</p>
      </div>
      <Card className="flex flex-col gap-3 lg:flex-row lg:items-center lg:justify-between">
        <div className="grid gap-3 sm:grid-cols-2">
          <select
            value={selectedAgent}
            onChange={(event) => setSelectedAgent(event.target.value)}
            className="rounded-2xl border border-slate-800 bg-slate-950/80 px-4 py-3 text-sm text-slate-100"
          >
            <option value="all">All agents</option>
            {agents.map((agent) => (
              <option key={agent.id} value={agent.name}>
                {agent.name}
              </option>
            ))}
          </select>
          <select
            value={selectedType}
            onChange={(event) => setSelectedType(event.target.value as ConversationType | "all")}
            className="rounded-2xl border border-slate-800 bg-slate-950/80 px-4 py-3 text-sm text-slate-100"
          >
            <option value="all">All types</option>
            <option value="direct">Direct</option>
            <option value="debate">Debate</option>
            <option value="escalation">Escalation</option>
          </select>
        </div>
        <p className="text-sm text-slate-400">Showing {filteredMessages.length} conversation events</p>
      </Card>
      <div className="grid gap-6 xl:grid-cols-[1.05fr_0.95fr]">
        <AgentConversation messages={filteredMessages} />
        {latestDebate ? (
          <DebateViewer debate={latestDebate} />
        ) : (
          <Card>No debate sessions available.</Card>
        )}
      </div>
    </div>
  );
}
