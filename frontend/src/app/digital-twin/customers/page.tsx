"use client";

import { Users, Award, MapPin, CreditCard } from "lucide-react";
import {
  Bar,
  BarChart,
  CartesianGrid,
  Cell,
  Pie,
  PieChart,
  Area,
  AreaChart,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from "recharts";

import { Card } from "@/components/common/Card";
import { MetricCard } from "@/components/charts/MetricCard";
import {
  customersByLoyaltyTier,
  customersByZipCode,
  customersByAgeGroup,
  customersByPaymentPref,
  customersByHouseholdSize,
  customersByStore,
  customerGrowthByMonth,
} from "@/lib/digital-twin/customers-data";

const COLORS = [
  "#34d399", "#38bdf8", "#f59e0b", "#f87171", "#a78bfa",
  "#fb923c", "#2dd4bf", "#e879f9",
];

const totalCustomers = customersByLoyaltyTier.reduce((s, t) => s + t.count, 0);
const platCount = customersByLoyaltyTier.find(t => t.tier === "Platinum")?.count ?? 0;

export default function CustomersPage() {
  return (
    <div className="space-y-6">
      {/* KPIs */}
      <section className="grid gap-4 md:grid-cols-2 xl:grid-cols-4">
        <MetricCard title="Total Customers" value={totalCustomers.toLocaleString()} delta="loyalty program members" tone="info" icon={Users} />
        <MetricCard title="Platinum Members" value={String(platCount)} delta={`${((platCount / totalCustomers) * 100).toFixed(1)}% of total`} tone="success" icon={Award} />
        <MetricCard title="Zip Codes" value={String(customersByZipCode.length)} delta="coverage area" tone="info" icon={MapPin} />
        <MetricCard title="Payment Methods" value={String(customersByPaymentPref.length)} delta="preferred methods" tone="info" icon={CreditCard} />
      </section>

      <section className="grid gap-6 xl:grid-cols-2">
        {/* Loyalty Tier */}
        <Card className="h-[360px]">
          <div className="mb-4">
            <h3 className="text-lg font-semibold text-slate-50">Customers by Loyalty Tier</h3>
          </div>
          <ResponsiveContainer width="100%" height="70%">
            <PieChart>
              <Pie data={customersByLoyaltyTier} dataKey="count" nameKey="tier" cx="50%" cy="50%" outerRadius={90} label={({ tier, pctOfTotal }: { tier: string; pctOfTotal: number }) => `${tier} ${pctOfTotal}%`} labelLine={{ stroke: "#475569" }}>
                {customersByLoyaltyTier.map((_, i) => (
                  <Cell key={i} fill={COLORS[i % COLORS.length]} />
                ))}
              </Pie>
              <Tooltip contentStyle={{ background: "#020617", border: "1px solid #1e293b", borderRadius: 12, color: "#e2e8f0" }} />
            </PieChart>
          </ResponsiveContainer>
          <div className="flex justify-center gap-6 text-xs text-slate-400">
            {customersByLoyaltyTier.map((t, i) => (
              <span key={t.tier} className="flex items-center gap-1.5">
                <span className="h-2.5 w-2.5 rounded-full" style={{ backgroundColor: COLORS[i] }} />
                {t.tier}: {t.count}
              </span>
            ))}
          </div>
        </Card>

        {/* Age Group */}
        <Card className="h-[360px]">
          <div className="mb-4">
            <h3 className="text-lg font-semibold text-slate-50">Customers by Age Group</h3>
          </div>
          <ResponsiveContainer width="100%" height="80%">
            <BarChart data={customersByAgeGroup}>
              <CartesianGrid stroke="#1e293b" vertical={false} />
              <XAxis dataKey="ageGroup" tick={{ fill: "#94a3b8", fontSize: 11 }} axisLine={false} tickLine={false} />
              <YAxis tick={{ fill: "#94a3b8", fontSize: 11 }} axisLine={false} tickLine={false} />
              <Tooltip contentStyle={{ background: "#020617", border: "1px solid #1e293b", borderRadius: 12, color: "#e2e8f0" }} />
              <Bar dataKey="count" fill="#a78bfa" radius={[6, 6, 0, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </Card>
      </section>

      <section className="grid gap-6 xl:grid-cols-2">
        {/* Payment Preference */}
        <Card className="h-[320px]">
          <div className="mb-4">
            <h3 className="text-lg font-semibold text-slate-50">Preferred Payment Methods</h3>
          </div>
          <ResponsiveContainer width="100%" height="80%">
            <BarChart data={customersByPaymentPref}>
              <CartesianGrid stroke="#1e293b" vertical={false} />
              <XAxis dataKey="method" tick={{ fill: "#94a3b8", fontSize: 11 }} axisLine={false} tickLine={false} />
              <YAxis tick={{ fill: "#94a3b8", fontSize: 11 }} axisLine={false} tickLine={false} />
              <Tooltip contentStyle={{ background: "#020617", border: "1px solid #1e293b", borderRadius: 12, color: "#e2e8f0" }} />
              <Bar dataKey="count" fill="#38bdf8" radius={[6, 6, 0, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </Card>

        {/* Household Size */}
        <Card className="h-[320px]">
          <div className="mb-4">
            <h3 className="text-lg font-semibold text-slate-50">Household Size Distribution</h3>
          </div>
          <ResponsiveContainer width="100%" height="80%">
            <BarChart data={customersByHouseholdSize}>
              <CartesianGrid stroke="#1e293b" vertical={false} />
              <XAxis dataKey="size" tick={{ fill: "#94a3b8", fontSize: 11 }} axisLine={false} tickLine={false} />
              <YAxis tick={{ fill: "#94a3b8", fontSize: 11 }} axisLine={false} tickLine={false} />
              <Tooltip contentStyle={{ background: "#020617", border: "1px solid #1e293b", borderRadius: 12, color: "#e2e8f0" }} />
              <Bar dataKey="count" fill="#f59e0b" radius={[6, 6, 0, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </Card>
      </section>

      {/* Customer Growth */}
      <Card className="h-[360px]">
        <div className="mb-4">
          <h3 className="text-lg font-semibold text-slate-50">Customer Acquisition Over Time</h3>
          <p className="text-sm text-slate-400">New loyalty sign-ups by month</p>
        </div>
        <ResponsiveContainer width="100%" height="80%">
          <AreaChart data={customerGrowthByMonth}>
            <defs>
              <linearGradient id="custFill" x1="0" y1="0" x2="0" y2="1">
                <stop offset="0%" stopColor="#34d399" stopOpacity={0.3} />
                <stop offset="100%" stopColor="#34d399" stopOpacity={0.02} />
              </linearGradient>
            </defs>
            <CartesianGrid stroke="#1e293b" vertical={false} />
            <XAxis dataKey="month" tick={{ fill: "#94a3b8", fontSize: 11 }} axisLine={false} tickLine={false} />
            <YAxis tick={{ fill: "#94a3b8", fontSize: 11 }} axisLine={false} tickLine={false} />
            <Tooltip contentStyle={{ background: "#020617", border: "1px solid #1e293b", borderRadius: 12, color: "#e2e8f0" }} />
            <Area type="monotone" dataKey="newCustomers" stroke="#34d399" fill="url(#custFill)" strokeWidth={2} />
          </AreaChart>
        </ResponsiveContainer>
      </Card>

      {/* Customers by Store */}
      <section>
        <h3 className="mb-4 text-lg font-semibold text-slate-50">Customers by Preferred Store</h3>
        <div className="grid gap-4 md:grid-cols-2 xl:grid-cols-5">
          {customersByStore.map((store) => (
            <Card key={store.storeId} className="space-y-2 text-center">
              <p className="text-sm text-slate-400">{store.storeName.replace("KiranaFresh ", "")}</p>
              <p className="text-3xl font-semibold text-slate-50">{store.count}</p>
              <p className="text-xs text-slate-500">loyalty members</p>
            </Card>
          ))}
        </div>
      </section>
    </div>
  );
}
