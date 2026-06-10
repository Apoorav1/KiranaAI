"use client";

import { Users, Briefcase, Clock, Building } from "lucide-react";
import {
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
  employeesByStore,
  employeesByRole,
  employmentTypeBreakdown,
  tenureDistribution,
  salaryByRole,
  headcountByDepartment,
} from "@/lib/digital-twin/workforce-data";

const fmtCurrency = (n: number) =>
  "$" + n.toLocaleString("en-US", { maximumFractionDigits: 0 });

const COLORS = [
  "#34d399", "#38bdf8", "#f59e0b", "#f87171", "#a78bfa",
  "#fb923c", "#2dd4bf", "#e879f9", "#facc15", "#94a3b8",
];

const totalEmployees = employeesByStore.reduce((s, st) => s + st.headcount, 0);
const avgSalary = employeesByStore.reduce((s, st) => s + st.avgSalary * st.headcount, 0) / totalEmployees;

const empTypeData = [
  { name: "Full-Time", value: employmentTypeBreakdown.fullTime },
  { name: "Part-Time", value: employmentTypeBreakdown.partTime },
];

export default function WorkforcePage() {
  return (
    <div className="space-y-6">
      {/* KPIs */}
      <section className="grid gap-4 md:grid-cols-2 xl:grid-cols-4">
        <MetricCard title="Total Employees" value={String(totalEmployees)} delta="across 5 stores" tone="info" icon={Users} />
        <MetricCard title="Avg Salary" value={fmtCurrency(avgSalary)} delta="annual" tone="success" icon={Briefcase} />
        <MetricCard title="Full-Time" value={String(employmentTypeBreakdown.fullTime)} delta={`${employmentTypeBreakdown.partTime} part-time`} tone="info" icon={Clock} />
        <MetricCard title="Roles" value={String(employeesByRole.length)} delta="unique job roles" tone="info" icon={Building} />
      </section>

      <section className="grid gap-6 xl:grid-cols-2">
        {/* Salary by Role */}
        <Card className="h-[420px]">
          <div className="mb-4">
            <h3 className="text-lg font-semibold text-slate-50">Average Salary by Role</h3>
          </div>
          <ResponsiveContainer width="100%" height="85%">
            <BarChart data={salaryByRole} layout="vertical">
              <CartesianGrid stroke="#1e293b" horizontal={false} />
              <XAxis type="number" tick={{ fill: "#94a3b8", fontSize: 11 }} axisLine={false} tickLine={false} tickFormatter={(v: number) => `$${(v / 1000).toFixed(0)}K`} />
              <YAxis type="category" dataKey="role" tick={{ fill: "#94a3b8", fontSize: 10 }} axisLine={false} tickLine={false} width={140} />
              <Tooltip contentStyle={{ background: "#020617", border: "1px solid #1e293b", borderRadius: 12, color: "#e2e8f0" }} formatter={(value: number) => [fmtCurrency(value), "Avg Salary"]} />
              <Bar dataKey="avgSalary" fill="#34d399" radius={[0, 6, 6, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </Card>

        {/* Employment Type */}
        <Card className="h-[420px]">
          <div className="mb-4">
            <h3 className="text-lg font-semibold text-slate-50">Employment Type</h3>
          </div>
          <ResponsiveContainer width="100%" height="60%">
            <PieChart>
              <Pie data={empTypeData} dataKey="value" nameKey="name" cx="50%" cy="50%" outerRadius={90} label={({ name, value }: { name: string; value: number }) => `${name}: ${value}`} labelLine={{ stroke: "#475569" }}>
                <Cell fill="#34d399" />
                <Cell fill="#38bdf8" />
              </Pie>
              <Tooltip contentStyle={{ background: "#020617", border: "1px solid #1e293b", borderRadius: 12, color: "#e2e8f0" }} />
            </PieChart>
          </ResponsiveContainer>
          <div className="mt-4 space-y-2">
            {tenureDistribution.map((t) => (
              <div key={t.bucket} className="flex items-center justify-between rounded-xl bg-slate-950/60 px-4 py-2">
                <span className="text-sm text-slate-300">{t.bucket} tenure</span>
                <span className="text-sm font-semibold text-slate-100">{t.count}</span>
              </div>
            ))}
          </div>
        </Card>
      </section>

      <section className="grid gap-6 xl:grid-cols-2">
        {/* Headcount by Department */}
        <Card className="h-[450px]">
          <div className="mb-4">
            <h3 className="text-lg font-semibold text-slate-50">Headcount by Department</h3>
          </div>
          <ResponsiveContainer width="100%" height="85%">
            <BarChart data={headcountByDepartment} layout="vertical">
              <CartesianGrid stroke="#1e293b" horizontal={false} />
              <XAxis type="number" tick={{ fill: "#94a3b8", fontSize: 11 }} axisLine={false} tickLine={false} />
              <YAxis type="category" dataKey="departmentName" tick={{ fill: "#94a3b8", fontSize: 10 }} axisLine={false} tickLine={false} width={150} />
              <Tooltip contentStyle={{ background: "#020617", border: "1px solid #1e293b", borderRadius: 12, color: "#e2e8f0" }} />
              <Bar dataKey="count" fill="#a78bfa" radius={[0, 6, 6, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </Card>

        {/* Employees by Store */}
        <Card className="h-[450px]">
          <div className="mb-4">
            <h3 className="text-lg font-semibold text-slate-50">Headcount & Salary by Store</h3>
          </div>
          <ResponsiveContainer width="100%" height="50%">
            <BarChart data={employeesByStore}>
              <CartesianGrid stroke="#1e293b" vertical={false} />
              <XAxis dataKey="storeName" tick={{ fill: "#94a3b8", fontSize: 9 }} axisLine={false} tickLine={false} tickFormatter={(v: string) => v.replace("KiranaFresh ", "")} />
              <YAxis tick={{ fill: "#94a3b8", fontSize: 11 }} axisLine={false} tickLine={false} />
              <Tooltip contentStyle={{ background: "#020617", border: "1px solid #1e293b", borderRadius: 12, color: "#e2e8f0" }} />
              <Bar dataKey="headcount" fill="#38bdf8" radius={[6, 6, 0, 0]} />
            </BarChart>
          </ResponsiveContainer>
          <div className="mt-4 space-y-2">
            {employeesByStore.map((s) => (
              <div key={s.storeId} className="flex items-center justify-between rounded-xl bg-slate-950/60 px-4 py-2">
                <span className="text-sm text-slate-300">{s.storeName.replace("KiranaFresh ", "")}</span>
                <span className="text-sm text-slate-100">{s.headcount} staff • {fmtCurrency(s.avgSalary)} avg</span>
              </div>
            ))}
          </div>
        </Card>
      </section>

      {/* Role Breakdown Table */}
      <Card>
        <div className="mb-4">
          <h3 className="text-lg font-semibold text-slate-50">Role Breakdown</h3>
        </div>
        <div className="overflow-x-auto">
          <table className="w-full text-sm">
            <thead>
              <tr className="border-b border-slate-800 text-left text-slate-500">
                <th className="pb-3 pr-4">Role</th>
                <th className="pb-3 pr-4 text-right">Count</th>
                <th className="pb-3 pr-4 text-right">Avg Salary</th>
                <th className="pb-3 pr-4 text-right">Min</th>
                <th className="pb-3 text-right">Max</th>
              </tr>
            </thead>
            <tbody>
              {employeesByRole.map((r) => (
                <tr key={r.role} className="border-b border-slate-800/50">
                  <td className="py-2 pr-4 text-slate-200">{r.role}</td>
                  <td className="py-2 pr-4 text-right text-slate-300">{r.count}</td>
                  <td className="py-2 pr-4 text-right text-emerald-300">{fmtCurrency(r.avgSalary)}</td>
                  <td className="py-2 pr-4 text-right text-slate-400">{fmtCurrency(r.minSalary)}</td>
                  <td className="py-2 text-right text-slate-400">{fmtCurrency(r.maxSalary)}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </Card>
    </div>
  );
}
