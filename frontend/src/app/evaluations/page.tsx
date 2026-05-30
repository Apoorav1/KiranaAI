import { Card } from "@/components/common/Card";
import { TrendChart } from "@/components/charts/TrendChart";
import { evaluations, evaluationTrend } from "@/lib/mock-data";

const levels = [
  "Level 1 · Prompt Quality",
  "Level 2 · Tool Use",
  "Level 3 · Decision Accuracy",
  "Level 4 · Business Outcomes",
  "Level 5 · Learning Velocity"
];

export default function EvaluationsPage() {
  return (
    <div className="space-y-6">
      <div>
        <p className="text-sm uppercase tracking-[0.2em] text-emerald-300">Agent Evaluation Center</p>
        <h1 className="mt-2 text-3xl font-semibold text-slate-50">Five-level evaluation dashboard and learning progress</h1>
      </div>
      <Card>
        <h2 className="text-lg font-semibold text-slate-50">5-level evaluation stack</h2>
        <div className="mt-4 grid gap-4 md:grid-cols-5">
          {levels.map((level, index) => (
            <div key={level} className="rounded-2xl border border-slate-800 bg-slate-950/70 p-4">
              <p className="text-xs uppercase tracking-[0.16em] text-slate-500">Stage {index + 1}</p>
              <p className="mt-2 text-sm font-medium text-slate-100">{level}</p>
            </div>
          ))}
        </div>
      </Card>
      <div className="grid gap-6 xl:grid-cols-[0.9fr_1.1fr]">
        <Card>
          <h2 className="text-lg font-semibold text-slate-50">Agent performance comparison</h2>
          <div className="mt-4 space-y-3">
            {evaluations.map((evaluation) => (
              <div key={evaluation.id} className="rounded-2xl border border-slate-800 bg-slate-950/70 p-4">
                <div className="flex items-center justify-between gap-3">
                  <div>
                    <p className="font-medium text-slate-100">{evaluation.title}</p>
                    <p className="text-sm text-slate-400">{evaluation.summary}</p>
                  </div>
                  <p className="text-2xl font-semibold text-emerald-300">{evaluation.score}</p>
                </div>
                <div className="mt-4 grid gap-3 md:grid-cols-3">
                  {evaluation.scores.map((score) => (
                    <div key={score.label} className="rounded-xl border border-slate-800 bg-slate-900/70 p-3">
                      <p className="text-xs uppercase tracking-[0.16em] text-slate-500">{score.label}</p>
                      <p className="mt-2 text-lg font-semibold text-slate-100">{score.value}</p>
                      <p className="text-xs text-slate-500">Target {score.target}</p>
                    </div>
                  ))}
                </div>
              </div>
            ))}
          </div>
        </Card>
        <div className="space-y-6">
          <TrendChart
            title="Evaluation history"
            description="Average evaluation score progression across recent sprints."
            data={evaluationTrend}
            color="#a78bfa"
          />
          <Card>
            <h2 className="text-lg font-semibold text-slate-50">Learning progress</h2>
            <div className="mt-4 space-y-3">
              {evaluations.flatMap((evaluation) => evaluation.reflections).map((reflection) => (
                <div key={reflection.id} className="rounded-2xl border border-slate-800 bg-slate-950/70 p-4">
                  <p className="font-medium text-slate-100">{reflection.title}</p>
                  <p className="mt-2 text-sm text-slate-300">{reflection.observation}</p>
                  <p className="mt-2 text-sm text-emerald-300">Next action: {reflection.action}</p>
                </div>
              ))}
            </div>
          </Card>
        </div>
      </div>
    </div>
  );
}
