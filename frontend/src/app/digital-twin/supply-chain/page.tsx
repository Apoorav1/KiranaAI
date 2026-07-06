"use client";

import { Truck, DollarSign, Clock, Star } from "lucide-react";
import {
  Area,
  AreaChart,
  Bar,
  BarChart,
  CartesianGrid,
  Cell,
  Pie,
  PieChart,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from "recharts";

import { Card } from "@/components/common/Card";
import { MetricCard } from "@/components/charts/MetricCard";
import { Badge } from "@/components/common/Badge";
import {
  supplierScorecard,
  poStatusDistribution,
  monthlyPOSpend,
  topSuppliersBySpend,
  activePromotions,
} from "@/lib/digital-twin/supply-chain-data";

const fmtCurrency = (n: number) =>
  "$" + n.toLocaleString("en-US", { maximumFractionDigits: 0 });

const COLORS = ["#34d399", "#38bdf8", "#f59e0b", "#f87171", "#a78bfa"];

const totalSpend = supplierScorecard.reduce((s, x) => s + x.totalSpend, 0);
const totalPOs = supplierScorecard.reduce((s, x) => s + x.poCount, 0);
const avgRating = supplierScorecard.reduce((s, x) => s + x.reliabilityRating, 0) / supplierScorecard.length;

export default function SupplyChainPage() {
  return (
    <div className="space-y-6">
      {/* KPIs */}
      <section className="grid gap-4 md:grid-cols-2 xl:grid-cols-4">
        <MetricCard title="Total PO Spend" value={fmtCurrency(totalSpend)} delta={`${totalPOs} purchase orders`} tone="success" icon={DollarSign} />
        <MetricCard title="Active Suppliers" value={String(supplierScorecard.length)} delta="across all categories" tone="info" icon={Truck} />
        <MetricCard title="Avg Reliability" value={avgRating.toFixed(2)} delta="out of 5.0" tone="success" icon={Star} />
        <MetricCard title="Active Promotions" value={String(activePromotions.length)} delta="currently running" tone="info" icon={Clock} />
      </section>

      <section className="grid gap-6 xl:grid-cols-2">
        {/* Monthly PO Spend */}
        <Card className="h-[360px]">
          <div className="mb-4">
            <h3 className="text-lg font-semibold text-slate-50">Monthly Purchase Order Spend</h3>
          </div>
          <ResponsiveContainer width="100%" height="80%">
            <AreaChart data={monthlyPOSpend}>
              <defs>
                <linearGradient id="poFill" x1="0" y1="0" x2="0" y2="1">
                  <stop offset="0%" stopColor="#38bdf8" stopOpacity={0.3} />
                  <stop offset="100%" stopColor="#38bdf8" stopOpacity={0.02} />
                </linearGradient>
              </defs>
              <CartesianGrid stroke="#1e293b" vertical={false} />
              <XAxis dataKey="month" tick={{ fill: "#94a3b8", fontSize: 11 }} axisLine={false} tickLine={false} />
              <YAxis tick={{ fill: "#94a3b8", fontSize: 11 }} axisLine={false} tickLine={false} tickFormatter={(v: number) => `$${(v / 1000).toFixed(0)}K`} />
              <Tooltip contentStyle={{ background: "#020617", border: "1px solid #1e293b", borderRadius: 12, color: "#e2e8f0" }} formatter={(value: number) => [fmtCurrency(value), "Spend"]} />
              <Area type="monotone" dataKey="totalSpend" stroke="#38bdf8" fill="url(#poFill)" strokeWidth={2} />
            </AreaChart>
          </ResponsiveContainer>
        </Card>

        {/* PO Status */}
        <Card className="h-[360px]">
          <div className="mb-4">
            <h3 className="text-lg font-semibold text-slate-50">Purchase Order Status</h3>
          </div>
          <ResponsiveContainer width="100%" height="70%">
            <PieChart>
              <Pie data={poStatusDistribution} dataKey="count" nameKey="status" cx="50%" cy="50%" outerRadius={90} label={({ status, count }: { status: string; count: number }) => `${status}: ${count}`} labelLine={{ stroke: "#475569" }}>
                {poStatusDistribution.map((_, i) => (
                  <Cell key={i} fill={COLORS[i % COLORS.length]} />
                ))}
              </Pie>
              <Tooltip contentStyle={{ background: "#020617", border: "1px solid #1e293b", borderRadius: 12, color: "#e2e8f0" }} />
            </PieChart>
          </ResponsiveContainer>
        </Card>
      </section>

      {/* Top Suppliers by Spend */}
      <Card className="h-[420px]">
        <div className="mb-4">
          <h3 className="text-lg font-semibold text-slate-50">Top Suppliers by Total Spend</h3>
        </div>
        <ResponsiveContainer width="100%" height="85%">
          <BarChart data={topSuppliersBySpend.slice(0, 15)} layout="vertical">
            <CartesianGrid stroke="#1e293b" horizontal={false} />
            <XAxis type="number" tick={{ fill: "#94a3b8", fontSize: 11 }} axisLine={false} tickLine={false} tickFormatter={(v: number) => `$${(v / 1000).toFixed(0)}K`} />
            <YAxis type="category" dataKey="supplierName" tick={{ fill: "#94a3b8", fontSize: 10 }} axisLine={false} tickLine={false} width={180} />
            <Tooltip contentStyle={{ background: "#020617", border: "1px solid #1e293b", borderRadius: 12, color: "#e2e8f0" }} formatter={(value: number) => [fmtCurrency(value), "Spend"]} />
            <Bar dataKey="totalSpend" fill="#f59e0b" radius={[0, 6, 6, 0]} />
          </BarChart>
        </ResponsiveContainer>
      </Card>

      {/* Supplier Scorecard Table */}
      <Card>
        <div className="mb-4">
          <h3 className="text-lg font-semibold text-slate-50">Supplier Scorecard</h3>
          <p className="text-sm text-slate-400">Delivery performance & reliability ratings</p>
        </div>
        <div className="overflow-x-auto">
          <table className="w-full text-sm">
            <thead>
              <tr className="border-b border-slate-800 text-left text-slate-500">
                <th className="pb-3 pr-4">Supplier</th>
                <th className="pb-3 pr-4">Category</th>
                <th className="pb-3 pr-4 text-right">POs</th>
                <th className="pb-3 pr-4 text-right">Total Spend</th>
                <th className="pb-3 pr-4 text-right">On Time</th>
                <th className="pb-3 pr-4 text-right">Late</th>
                <th className="pb-3 pr-4 text-right">Avg Lead Days</th>
                <th className="pb-3 text-right">Rating</th>
              </tr>
            </thead>
            <tbody>
              {supplierScorecard.slice(0, 15).map((s) => (
                <tr key={s.supplierId} className="border-b border-slate-800/50">
                  <td className="py-2 pr-4 text-slate-200">{s.supplierName}</td>
                  <td className="py-2 pr-4 text-slate-400">{s.category}</td>
                  <td className="py-2 pr-4 text-right text-slate-300">{s.poCount}</td>
                  <td className="py-2 pr-4 text-right text-slate-300">{fmtCurrency(s.totalSpend)}</td>
                  <td className="py-2 pr-4 text-right text-emerald-300">{s.deliveredOnTime}</td>
                  <td className="py-2 pr-4 text-right text-rose-300">{s.deliveredLate}</td>
                  <td className="py-2 pr-4 text-right text-slate-300">{s.avgLeadDays.toFixed(1)}</td>
                  <td className="py-2 text-right">
                    <Badge variant={s.reliabilityRating >= 4.5 ? "success" : s.reliabilityRating >= 4.0 ? "warning" : "danger"}>
                      {s.reliabilityRating}
                    </Badge>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </Card>

      {/* Active Promotions */}
      <Card>
        <div className="mb-4">
          <h3 className="text-lg font-semibold text-slate-50">Active Promotions</h3>
        </div>
        <div className="grid gap-3 md:grid-cols-2 xl:grid-cols-3">
          {activePromotions.map((p) => (
            <div key={p.promotion_id} className="rounded-xl border border-slate-800 bg-slate-950/60 p-4 space-y-2">
              <div className="flex items-center justify-between">
                <p className="text-sm font-medium text-slate-100">{p.promotion_name}</p>
                <Badge variant="success">{p.promotion_type}</Badge>
              </div>
              <p className="text-xs text-slate-400">{p.start_date} → {p.end_date}</p>
              {p.discount_percentage > 0 && <p className="text-sm text-emerald-300">{p.discount_percentage}% off</p>}
            </div>
          ))}
        </div>
      </Card>
    </div>
  );
}
