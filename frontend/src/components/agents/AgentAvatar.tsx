import { cn } from "@/lib/utils";
import type { AgentStatus } from "@/types/agent";

const statusTone: Record<AgentStatus, string> = {
  healthy: "bg-emerald-400",
  warning: "bg-amber-400",
  critical: "bg-rose-400",
  thinking: "bg-sky-400"
};

interface AgentAvatarProps {
  emoji: string;
  code: string;
  status: AgentStatus;
  size?: "sm" | "md" | "lg";
}

export function AgentAvatar({ emoji, code, status, size = "md" }: AgentAvatarProps) {
  const sizes = {
    sm: "h-10 w-10 text-lg",
    md: "h-14 w-14 text-2xl",
    lg: "h-20 w-20 text-4xl"
  };

  return (
    <div className="relative inline-flex items-center justify-center">
      <div
        className={cn(
          "flex items-center justify-center rounded-2xl border border-emerald-500/20 bg-slate-950 shadow-glow",
          sizes[size]
        )}
        aria-label={code}
      >
        <span role="img" aria-hidden="true">
          {emoji}
        </span>
      </div>
      <span className={cn("absolute -bottom-1 -right-1 h-3.5 w-3.5 rounded-full border-2 border-slate-950", statusTone[status])} />
    </div>
  );
}
