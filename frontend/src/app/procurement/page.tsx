import { Badge } from "@/components/common/Badge";
import { Card } from "@/components/common/Card";
import { costInsights, decisions, purchaseOrders, supplierPerformance } from "@/lib/mock-data";

export default function ProcurementPage() {
  const pendingApprovals = decisions.filter((decision) => decision.category === "Procurement" && decision.status === "pending");

  return (
    <div className="space-y-6">
      <div>
        <p className="text-sm uppercase tracking-[0.2em] text-emerald-300">Procurement Center</p>
        <h1 className="mt-2 text-3xl font-semibold text-slate-50">Supplier performance, POs, and cost optimization</h1>
      </div>
      <div className="grid gap-4 xl:grid-cols-4">
        {supplierPerformance.map((supplier) => (
          <Card key={supplier.name} className="space-y-3">
            <div className="flex items-center justify-between gap-3">
              <h3 className="font-semibold text-slate-50">{supplier.name}</h3>
              <Badge variant={supplier.status === "healthy" ? "success" : supplier.status === "warning" ? "warning" : "danger"}>
                {supplier.status}
              </Badge>
            </div>
            <p className="text-sm text-slate-400">OTIF {supplier.otif}</p>
            <p className="text-sm text-slate-400">Quality {supplier.quality}</p>
            <p className="text-sm text-emerald-300">Savings {supplier.savings}</p>
          </Card>
        ))}
      </div>
      <div className="grid gap-6 xl:grid-cols-[1fr_1fr]">
        <Card>
          <h2 className="text-lg font-semibold text-slate-50">Purchase orders</h2>
          <div className="mt-4 space-y-3">
            {purchaseOrders.map((po) => (
              <div key={po.id} className="flex flex-col gap-3 rounded-2xl border border-slate-800 bg-slate-950/70 p-4 md:flex-row md:items-center md:justify-between">
                <div>
                  <p className="font-medium text-slate-100">{po.id}</p>
                  <p className="text-sm text-slate-400">{po.supplier} • ETA {po.eta}</p>
                </div>
                <div className="text-right">
                  <p className="font-medium text-slate-100">{po.amount}</p>
                  <p className="text-sm text-slate-400">{po.status}</p>
                </div>
              </div>
            ))}
          </div>
        </Card>
        <Card>
          <h2 className="text-lg font-semibold text-slate-50">Pending PO approvals</h2>
          <div className="mt-4 space-y-3">
            {pendingApprovals.map((decision) => (
              <div key={decision.id} className="rounded-2xl border border-slate-800 bg-slate-950/70 p-4">
                <p className="font-medium text-slate-100">{decision.title}</p>
                <p className="mt-2 text-sm text-slate-300">{decision.summary}</p>
                <p className="mt-3 text-sm text-emerald-300">{decision.impact}</p>
              </div>
            ))}
          </div>
        </Card>
      </div>
      <Card>
        <h2 className="text-lg font-semibold text-slate-50">Cost optimization insights</h2>
        <div className="mt-4 grid gap-4 md:grid-cols-3">
          {costInsights.map((insight) => (
            <div key={insight} className="rounded-2xl border border-slate-800 bg-slate-950/70 p-4 text-sm leading-6 text-slate-300">
              {insight}
            </div>
          ))}
        </div>
      </Card>
    </div>
  );
}
