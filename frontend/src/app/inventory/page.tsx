"use client";

import { Boxes, ShieldAlert, TrendingUp } from "lucide-react";

import { Card } from "@/components/common/Card";
import { InventoryTable } from "@/components/inventory/InventoryTable";
import { MetricCard } from "@/components/charts/MetricCard";
import { StockIndicator } from "@/components/inventory/StockIndicator";
import { useInventoryStore } from "@/store/inventory";

export default function InventoryPage() {
  const items = useInventoryStore((state) => state.items);
  const replenishments = useInventoryStore((state) => state.replenishments);

  const criticalItems = items.filter((item) => item.stockLevel === "critical" || item.stockLevel === "out").length;
  const healthyItems = items.filter((item) => item.stockLevel === "healthy").length;
  const averageCover = (items.reduce((sum, item) => sum + item.daysCover, 0) / items.length).toFixed(1);

  return (
    <div className="space-y-6">
      <div>
        <p className="text-sm uppercase tracking-[0.2em] text-emerald-300">Inventory Center</p>
        <h1 className="mt-2 text-3xl font-semibold text-slate-50">Inventory health, stock signals, and replenishment actions</h1>
      </div>
      <div className="grid gap-4 md:grid-cols-3">
        <MetricCard title="Healthy SKUs" value={String(healthyItems)} delta="+2 since morning" tone="success" icon={Boxes} />
        <MetricCard title="Critical SKUs" value={String(criticalItems)} delta="-1 after intervention" tone="warning" icon={ShieldAlert} />
        <MetricCard title="Average Days Cover" value={`${averageCover}d`} delta="+0.3d" tone="info" icon={TrendingUp} />
      </div>
      <InventoryTable items={items} />
      <div className="grid gap-6 xl:grid-cols-[0.85fr_1.15fr]">
        <Card>
          <h2 className="text-lg font-semibold text-slate-50">Replenishment recommendations</h2>
          <div className="mt-4 space-y-3">
            {replenishments.map((order) => {
              const item = items.find((inventoryItem) => inventoryItem.id === order.productId);
              return (
                <div key={order.id} className="rounded-2xl border border-slate-800 bg-slate-950/70 p-4">
                  <div className="flex items-center justify-between gap-3">
                    <div>
                      <p className="font-medium text-slate-100">{item?.name}</p>
                      <p className="text-sm text-slate-400">{order.supplier} • ETA {order.eta}</p>
                    </div>
                    {item ? <StockIndicator level={item.stockLevel} /> : null}
                  </div>
                  <p className="mt-3 text-sm text-slate-300">{order.reason}</p>
                  <p className="mt-3 text-sm text-emerald-300">Recommended qty: {order.recommendedQty} • {order.savings}</p>
                </div>
              );
            })}
          </div>
        </Card>
        <Card>
          <h2 className="text-lg font-semibold text-slate-50">Inventory health metrics</h2>
          <div className="mt-4 grid gap-4 md:grid-cols-2">
            {items.map((item) => (
              <div key={item.id} className="rounded-2xl border border-slate-800 bg-slate-950/70 p-4">
                <div className="flex items-start justify-between gap-3">
                  <div>
                    <p className="font-medium text-slate-100">{item.name}</p>
                    <p className="text-sm text-slate-400">Velocity {item.velocity}/day</p>
                  </div>
                  <StockIndicator level={item.stockLevel} />
                </div>
                <div className="mt-4 h-2 overflow-hidden rounded-full bg-slate-800">
                  <div className="h-full rounded-full bg-emerald-400" style={{ width: `${Math.min((item.stock / Math.max(item.reorderPoint * 2, 1)) * 100, 100)}%` }} />
                </div>
                <p className="mt-3 text-sm text-slate-300">{item.stock} units on hand • updated {item.lastUpdated}</p>
              </div>
            ))}
          </div>
        </Card>
      </div>
    </div>
  );
}
