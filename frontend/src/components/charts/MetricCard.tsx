import type { LucideIcon } from "lucide-react";
import { ArrowDownRight, ArrowUpRight } from "lucide-react";

import { Card } from "@/components/common/Card";
import { cn } from "@/lib/utils";

interface MetricCardProps {
  title: string;
  value: string;
  delta: string;
  tone?: "success" | "warning" | "danger" | "info";
  icon?: LucideIcon;
}

export function MetricCard({ title, value, delta, tone = "success", icon: Icon }: MetricCardProps) {
  const positive = delta.trim().startsWith("+") || delta.trim().startsWith("-") === false;
  const toneMap = {
    success: "text-emerald-300",
    warning: "text-amber-300",
    danger: "text-rose-300",
    info: "text-sky-300"
  };

  return (
    <Card className="space-y-4">
      <div className="flex items-center justify-between">
        <div>
          <p className="text-sm uppercase tracking-[0.14em] text-slate-500">{title}</p>
          <h3 className="mt-2 text-3xl font-semibold text-slate-50">{value}</h3>
        </div>
        {Icon ? <Icon className={cn("h-8 w-8", toneMap[tone])} /> : null}
      </div>
      <div className={cn("inline-flex items-center gap-1 text-sm", toneMap[tone])}>
        {positive ? <ArrowUpRight className="h-4 w-4" /> : <ArrowDownRight className="h-4 w-4" />}
        {delta}
      </div>
    </Card>
  );
}
