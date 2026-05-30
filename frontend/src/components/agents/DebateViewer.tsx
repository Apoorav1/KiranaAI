import { Card } from "@/components/common/Card";
import { cn } from "@/lib/utils";
import type { DebateSession } from "@/types/decision";

const stages = ["proposal", "challenge", "counter", "risk", "consensus", "approval"] as const;

interface DebateViewerProps {
  debate: DebateSession;
}

export function DebateViewer({ debate }: DebateViewerProps) {
  const activeIndex = stages.indexOf(debate.stage);

  return (
    <Card className="space-y-5">
      <div>
        <h3 className="text-lg font-semibold text-slate-50">Debate Flow</h3>
        <p className="text-sm text-slate-400">{debate.topic}</p>
      </div>
      <div className="grid gap-3 md:grid-cols-6">
        {stages.map((stage, index) => (
          <div
            key={stage}
            className={cn(
              "rounded-2xl border p-3 text-center text-xs font-medium uppercase tracking-[0.16em]",
              index < activeIndex && "border-emerald-500/30 bg-emerald-500/10 text-emerald-200",
              index === activeIndex && "border-sky-500/30 bg-sky-500/10 text-sky-200",
              index > activeIndex && "border-slate-800 bg-slate-950/60 text-slate-500"
            )}
          >
            {stage}
          </div>
        ))}
      </div>
      <div className="grid gap-5 lg:grid-cols-[1.2fr_0.8fr]">
        <div>
          <p className="text-sm font-medium text-slate-200">Highlights</p>
          <ul className="mt-3 space-y-3 text-sm text-slate-300">
            {debate.highlights.map((item) => (
              <li key={item} className="rounded-xl border border-slate-800 bg-slate-950/70 p-3">
                {item}
              </li>
            ))}
          </ul>
        </div>
        <div className="rounded-2xl border border-slate-800 bg-slate-950/70 p-4">
          <p className="text-sm font-medium text-slate-200">Participants</p>
          <div className="mt-3 flex flex-wrap gap-2">
            {debate.participants.map((participant) => (
              <span key={participant} className="rounded-full border border-slate-700 px-3 py-1 text-xs text-slate-300">
                {participant}
              </span>
            ))}
          </div>
          <p className="mt-4 text-sm text-slate-400">
            Risk level: <span className="font-medium capitalize text-slate-200">{debate.riskLevel}</span>
          </p>
        </div>
      </div>
    </Card>
  );
}
