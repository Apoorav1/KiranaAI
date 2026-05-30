import { Card } from "@/components/common/Card";

interface ReasoningViewerProps {
  reasoning: string[];
}

export function ReasoningViewer({ reasoning }: ReasoningViewerProps) {
  return (
    <Card>
      <h3 className="text-lg font-semibold text-slate-50">Agent Reasoning</h3>
      <ol className="mt-4 space-y-3 text-sm text-slate-300">
        {reasoning.map((step, index) => (
          <li key={step} className="flex gap-3 rounded-2xl border border-slate-800 bg-slate-950/70 p-4">
            <span className="flex h-7 w-7 shrink-0 items-center justify-center rounded-full bg-emerald-500/15 text-xs font-semibold text-emerald-200">
              {index + 1}
            </span>
            <span className="leading-6">{step}</span>
          </li>
        ))}
      </ol>
    </Card>
  );
}
