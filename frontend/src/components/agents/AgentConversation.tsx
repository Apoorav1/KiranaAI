import { AgentAvatar } from "@/components/agents/AgentAvatar";
import { Card } from "@/components/common/Card";
import { agents } from "@/lib/mock-data";
import type { AgentMessage } from "@/types/agent";

interface AgentConversationProps {
  messages: AgentMessage[];
}

export function AgentConversation({ messages }: AgentConversationProps) {
  const agentMap = Object.fromEntries(agents.map((agent) => [agent.name, agent]));

  return (
    <Card className="space-y-4">
      <div>
        <h3 className="text-lg font-semibold text-slate-50">Conversation History</h3>
        <p className="text-sm text-slate-400">Agent-to-agent context, escalations, and debates.</p>
      </div>
      <div className="space-y-4">
        {messages.map((message) => {
          const sender = agentMap[message.from];
          return (
            <div key={message.id} className="flex gap-3 rounded-2xl border border-slate-800 bg-slate-950/70 p-4">
              <AgentAvatar
                emoji={sender?.emoji ?? "🤖"}
                code={sender?.code ?? "AI"}
                status={sender?.status ?? "thinking"}
                size="sm"
              />
              <div className="flex-1">
                <div className="flex flex-wrap items-center gap-2 text-sm">
                  <span className="font-medium text-slate-100">{message.from}</span>
                  <span className="text-slate-500">→ {message.to}</span>
                  <span className="text-xs uppercase tracking-[0.16em] text-slate-500">{message.type}</span>
                  <span className="ml-auto text-xs text-slate-500">{message.timestamp}</span>
                </div>
                <p className="mt-2 text-sm leading-6 text-slate-300">{message.content}</p>
              </div>
            </div>
          );
        })}
      </div>
    </Card>
  );
}
