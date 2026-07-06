"use client";

import { DollarSign, ShoppingCart, TrendingUp, Clock } from "lucide-react";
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
import {
  monthlySalesTrend,
  topProductsByRevenue,
  salesByPaymentMethod,
  salesByDayOfWeek,
  salesByHour,
  salesByDepartment,
} from "@/lib/digital-twin/sales-data";

const fmtCurrency = (n: number) =>
  "$" + n.toLocaleString("en-US", { maximumFractionDigits: 0 });

const COLORS = [
  "#34d399", "#38bdf8", "#f59e0b", "#f87171", "#a78bfa",
  "#fb923c", "#2dd4bf", "#e879f9", "#facc15", "#94a3b8",
];

const totalRevenue = monthlySalesTrend.reduce((s, m) => s + m.revenue, 0);
const totalTxns = monthlySalesTrend.reduce((s, m) => s + m.transactions, 0);
const avgBasket = totalRevenue / totalTxns;

export default function SalesPage() {
  return (
    <div className="space-y-6">
      {/* KPIs */}
      <section className="grid gap-4 md:grid-cols-2 xl:grid-cols-4">
        <MetricCard title="Total Revenue" value={fmtCurrency(totalRevenue)} delta="13 months of data" tone="success" icon={DollarSign} />
        <MetricCard title="Total Transactions" value={totalTxns.toLocaleString()} delta={`${monthlySalesTrend.length} months`} tone="info" icon={ShoppingCart} />
        <MetricCard title="Avg Basket Size" value={`$${avgBasket.toFixed(2)}`} delta="per transaction" tone="success" icon={TrendingUp} />
        <MetricCard title="Peak Month" value={fmtCurrency(Math.max(...monthlySalesTrend.map(m => m.revenue)))} delta="Dec 2025" tone="info" icon={Clock} />
      </section>

      {/* Monthly Trend */}
      <Card className="h-[360px]">
        <div className="mb-4">
          <h3 className="text-lg font-semibold text-slate-50">Monthly Sales Trend</h3>
          <p className="text-sm text-slate-400">Revenue & transaction count over time</p>
        </div>
        <ResponsiveContainer width="100%" height="80%">
          <AreaChart data={monthlySalesTrend}>
            <defs>
              <linearGradient id="salesFill" x1="0" y1="0" x2="0" y2="1">
                <stop offset="0%" stopColor="#34d399" stopOpacity={0.3} />
                <stop offset="100%" stopColor="#34d399" stopOpacity={0.02} />
              </linearGradient>
            </defs>
            <CartesianGrid stroke="#1e293b" vertical={false} />
            <XAxis dataKey="month" tick={{ fill: "#94a3b8", fontSize: 11 }} axisLine={false} tickLine={false} />
            <YAxis tick={{ fill: "#94a3b8", fontSize: 11 }} axisLine={false} tickLine={false} tickFormatter={(v: number) => `$${(v / 1000).toFixed(0)}K`} />
            <Tooltip contentStyle={{ background: "#020617", border: "1px solid #1e293b", borderRadius: 12, color: "#e2e8f0" }} formatter={(value: number) => [fmtCurrency(value), "Revenue"]} />
            <Area type="monotone" dataKey="revenue" stroke="#34d399" fill="url(#salesFill)" strokeWidth={2} />
          </AreaChart>
        </ResponsiveContainer>
      </Card>

      <section className="grid gap-6 xl:grid-cols-2">
        {/* Top Products by Revenue */}
        <Card className="h-[420px]">
          <div className="mb-4">
            <h3 className="text-lg font-semibold text-slate-50">Top 10 Products by Revenue</h3>
          </div>
          <ResponsiveContainer width="100%" height="85%">
            <BarChart data={topProductsByRevenue.slice(0, 10)} layout="vertical">
              <CartesianGrid stroke="#1e293b" horizontal={false} />
              <XAxis type="number" tick={{ fill: "#94a3b8", fontSize: 11 }} axisLine={false} tickLine={false} tickFormatter={(v: number) => `$${(v / 1000).toFixed(0)}K`} />
              <YAxis type="category" dataKey="productName" tick={{ fill: "#94a3b8", fontSize: 10 }} axisLine={false} tickLine={false} width={150} />
              <Tooltip contentStyle={{ background: "#020617", border: "1px solid #1e293b", borderRadius: 12, color: "#e2e8f0" }} formatter={(value: number) => [fmtCurrency(value), "Revenue"]} />
              <Bar dataKey="revenue" fill="#34d399" radius={[0, 6, 6, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </Card>

        {/* Payment Method Breakdown */}
        <Card className="h-[420px]">
          <div className="mb-4">
            <h3 className="text-lg font-semibold text-slate-50">Revenue by Payment Method</h3>
          </div>
          <ResponsiveContainer width="100%" height="70%">
            <PieChart>
              <Pie data={salesByPaymentMethod} dataKey="revenue" nameKey="method" cx="50%" cy="50%" outerRadius={100} label={({ method, pct }: { method: string; pct: number }) => `${method} ${pct.toFixed(1)}%`} labelLine={{ stroke: "#475569" }}>
                {salesByPaymentMethod.map((_, i) => (
                  <Cell key={i} fill={COLORS[i % COLORS.length]} />
                ))}
              </Pie>
              <Tooltip contentStyle={{ background: "#020617", border: "1px solid #1e293b", borderRadius: 12, color: "#e2e8f0" }} formatter={(value: number) => [fmtCurrency(value), "Revenue"]} />
            </PieChart>
          </ResponsiveContainer>
        </Card>
      </section>

      <section className="grid gap-6 xl:grid-cols-2">
        {/* Sales by Day of Week */}
        <Card className="h-[320px]">
          <div className="mb-4">
            <h3 className="text-lg font-semibold text-slate-50">Sales by Day of Week</h3>
          </div>
          <ResponsiveContainer width="100%" height="80%">
            <BarChart data={salesByDayOfWeek}>
              <CartesianGrid stroke="#1e293b" vertical={false} />
              <XAxis dataKey="day" tick={{ fill: "#94a3b8", fontSize: 11 }} axisLine={false} tickLine={false} />
              <YAxis tick={{ fill: "#94a3b8", fontSize: 11 }} axisLine={false} tickLine={false} tickFormatter={(v: number) => `$${(v / 1000).toFixed(0)}K`} />
              <Tooltip contentStyle={{ background: "#020617", border: "1px solid #1e293b", borderRadius: 12, color: "#e2e8f0" }} formatter={(value: number) => [fmtCurrency(value), "Revenue"]} />
              <Bar dataKey="revenue" fill="#38bdf8" radius={[6, 6, 0, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </Card>

        {/* Sales by Hour */}
        <Card className="h-[320px]">
          <div className="mb-4">
            <h3 className="text-lg font-semibold text-slate-50">Hourly Sales Distribution</h3>
          </div>
          <ResponsiveContainer width="100%" height="80%">
            <AreaChart data={salesByHour}>
              <defs>
                <linearGradient id="hourFill" x1="0" y1="0" x2="0" y2="1">
                  <stop offset="0%" stopColor="#a78bfa" stopOpacity={0.3} />
                  <stop offset="100%" stopColor="#a78bfa" stopOpacity={0.02} />
                </linearGradient>
              </defs>
              <CartesianGrid stroke="#1e293b" vertical={false} />
              <XAxis dataKey="hour" tick={{ fill: "#94a3b8", fontSize: 11 }} axisLine={false} tickLine={false} />
              <YAxis tick={{ fill: "#94a3b8", fontSize: 11 }} axisLine={false} tickLine={false} />
              <Tooltip contentStyle={{ background: "#020617", border: "1px solid #1e293b", borderRadius: 12, color: "#e2e8f0" }} />
              <Area type="monotone" dataKey="transactions" stroke="#a78bfa" fill="url(#hourFill)" strokeWidth={2} />
            </AreaChart>
          </ResponsiveContainer>
        </Card>
      </section>

      {/* Department Sales */}
      <Card className="h-[450px]">
        <div className="mb-4">
          <h3 className="text-lg font-semibold text-slate-50">Revenue by Department</h3>
        </div>
        <ResponsiveContainer width="100%" height="85%">
          <BarChart data={salesByDepartment} layout="vertical">
            <CartesianGrid stroke="#1e293b" horizontal={false} />
            <XAxis type="number" tick={{ fill: "#94a3b8", fontSize: 11 }} axisLine={false} tickLine={false} tickFormatter={(v: number) => `$${(v / 1000).toFixed(0)}K`} />
            <YAxis type="category" dataKey="departmentName" tick={{ fill: "#94a3b8", fontSize: 10 }} axisLine={false} tickLine={false} width={150} />
            <Tooltip contentStyle={{ background: "#020617", border: "1px solid #1e293b", borderRadius: 12, color: "#e2e8f0" }} formatter={(value: number) => [fmtCurrency(value), "Revenue"]} />
            <Bar dataKey="revenue" fill="#f59e0b" radius={[0, 6, 6, 0]} />
          </BarChart>
        </ResponsiveContainer>
      </Card>
    </div>
  );
}
