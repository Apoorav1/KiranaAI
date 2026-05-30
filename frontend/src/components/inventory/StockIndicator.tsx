import { Badge } from "@/components/common/Badge";
import type { StockLevel } from "@/types/inventory";

interface StockIndicatorProps {
  level: StockLevel;
}

const toneMap = {
  healthy: "success",
  low: "warning",
  critical: "danger",
  out: "danger"
} as const;

export function StockIndicator({ level }: StockIndicatorProps) {
  return <Badge variant={toneMap[level]}>{level}</Badge>;
}
