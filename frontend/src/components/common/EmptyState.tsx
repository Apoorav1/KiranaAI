import { SearchX } from "lucide-react";

import { Card } from "@/components/common/Card";

interface EmptyStateProps {
  title: string;
  description: string;
}

export function EmptyState({ title, description }: EmptyStateProps) {
  return (
    <Card className="flex min-h-52 flex-col items-center justify-center gap-3 text-center">
      <SearchX className="h-10 w-10 text-slate-500" />
      <div>
        <h3 className="text-lg font-semibold text-slate-100">{title}</h3>
        <p className="mt-1 max-w-sm text-sm text-slate-400">{description}</p>
      </div>
    </Card>
  );
}
