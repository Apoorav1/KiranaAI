"use client";

import { Package, AlertTriangle, XCircle, CheckCircle } from "lucide-react";
import {
  Bar,
  BarChart,
  CartesianGrid,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from "recharts";

import { Card } from "@/components/common/Card";
import { MetricCard } from "@/components/charts/MetricCard";
import {
  inventoryByDepartment,
  inventoryByStore,
  reorderAlerts,
  inventoryValueByDept,
} from "@/lib/digital-twin/inventory-data";

const fmtCurrency = (n: number) =>
  "$" + n.toLocaleString("en-US", { maximumFractionDigits: 0 });

const totalUnits = inventoryByDepartment.reduce((s, d) => s + d.totalUnits, 0);
const totalValue = inventoryByDepartment.reduce((s, d) => s + d.totalValue, 0);
const totalBelowReorder = inventoryByDepartment.reduce((s, d) => s + d.itemsBelowReorder, 0);
const avgDOS = inventoryByDepartment.reduce((s, d) => s + d.avgDaysOfSupply, 0) / inventoryByDepartment.length;

export default function InventoryPage() {
  return (
    <div className="space-y-6">
      {/* KPIs */}
      <section className="grid gap-4 md:grid-cols-2 xl:grid-cols-4">
        <MetricCard title="Total Units" value={totalUnits.toLocaleString()} delta="across all stores" tone="info" icon={Package} />
        <MetricCard title="Inventory Value" value={fmtCurrency(totalValue)} delta="at cost" tone="success" icon={CheckCircle} />
        <MetricCard title="Below Reorder Point" value={String(totalBelowReorder)} delta="items need restock" tone="warning" icon={AlertTriangle} />
        <MetricCard title="Avg Days of Supply" value={avgDOS.toFixed(1)} delta="days" tone="info" icon={Package} />
      </section>

      <section className="grid gap-6 xl:grid-cols-2">
        {/* Inventory Value by Department */}
        <Card className="h-[420px]">
          <div className="mb-4">
            <h3 className="text-lg font-semibold text-slate-50">Inventory Value by Department</h3>
            <p className="text-sm text-slate-400">At cost, all stores combined</p>
          </div>
          <ResponsiveContainer width="100%" height="85%">
            <BarChart data={inventoryValueByDept.slice(0, 12)} layout="vertical">
              <CartesianGrid stroke="#1e293b" horizontal={false} />
              <XAxis type="number" tick={{ fill: "#94a3b8", fontSize: 11 }} axisLine={false} tickLine={false} tickFormatter={(v: number) => `$${(v / 1000).toFixed(0)}K`} />
              <YAxis type="category" dataKey="departmentName" tick={{ fill: "#94a3b8", fontSize: 10 }} axisLine={false} tickLine={false} width={140} />
              <Tooltip contentStyle={{ background: "#020617", border: "1px solid #1e293b", borderRadius: 12, color: "#e2e8f0" }} formatter={(value: number) => [fmtCurrency(value), "Value"]} />
              <Bar dataKey="costValue" fill="#34d399" radius={[0, 6, 6, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </Card>

        {/* Days of Supply by Department */}
        <Card className="h-[420px]">
          <div className="mb-4">
            <h3 className="text-lg font-semibold text-slate-50">Avg Days of Supply by Department</h3>
          </div>
          <ResponsiveContainer width="100%" height="85%">
            <BarChart data={inventoryByDepartment} layout="vertical">
              <CartesianGrid stroke="#1e293b" horizontal={false} />
              <XAxis type="number" tick={{ fill: "#94a3b8", fontSize: 11 }} axisLine={false} tickLine={false} />
              <YAxis type="category" dataKey="departmentName" tick={{ fill: "#94a3b8", fontSize: 10 }} axisLine={false} tickLine={false} width={140} />
              <Tooltip contentStyle={{ background: "#020617", border: "1px solid #1e293b", borderRadius: 12, color: "#e2e8f0" }} />
              <Bar dataKey="avgDaysOfSupply" fill="#38bdf8" radius={[0, 6, 6, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </Card>
      </section>

      {/* Inventory by Store */}
      <section>
        <h3 className="mb-4 text-lg font-semibold text-slate-50">Inventory by Store</h3>
        <div className="grid gap-4 md:grid-cols-2 xl:grid-cols-5">
          {inventoryByStore.map((store) => (
            <Card key={store.storeId} className="space-y-3">
              <p className="text-sm font-medium text-slate-100">{store.storeName.replace("KiranaFresh ", "")}</p>
              <p className="text-2xl font-semibold text-slate-50">{store.totalUnits.toLocaleString()}</p>
              <p className="text-sm text-slate-400">{fmtCurrency(store.totalValue)} value</p>
              <p className="text-xs text-slate-500">{store.skuCount} SKUs • {store.avgDaysOfSupply.toFixed(1)}d supply</p>
            </Card>
          ))}
        </div>
      </section>

      {/* Reorder Alerts */}
      <Card>
        <div className="mb-4">
          <h3 className="text-lg font-semibold text-slate-50 flex items-center gap-2">
            <XCircle className="h-5 w-5 text-rose-400" /> Reorder Alerts
          </h3>
          <p className="text-sm text-slate-400">Items below reorder point — top 20</p>
        </div>
        <div className="overflow-x-auto">
          <table className="w-full text-sm">
            <thead>
              <tr className="border-b border-slate-800 text-left text-slate-500">
                <th className="pb-3 pr-4">SKU</th>
                <th className="pb-3 pr-4">Product</th>
                <th className="pb-3 pr-4">Store</th>
                <th className="pb-3 pr-4 text-right">On Hand</th>
                <th className="pb-3 pr-4 text-right">Reorder Pt</th>
                <th className="pb-3 text-right">On Order</th>
              </tr>
            </thead>
            <tbody>
              {reorderAlerts.slice(0, 20).map((item, i) => (
                <tr key={i} className="border-b border-slate-800/50">
                  <td className="py-2 pr-4 font-mono text-slate-400">{item.productId}</td>
                  <td className="py-2 pr-4 text-slate-200">{item.productName}</td>
                  <td className="py-2 pr-4 text-slate-400">{item.storeId}</td>
                  <td className="py-2 pr-4 text-right">
                    <span className={item.qtyOnHand <= 5 ? "text-rose-400 font-semibold" : "text-amber-300"}>
                      {item.qtyOnHand}
                    </span>
                  </td>
                  <td className="py-2 pr-4 text-right text-slate-400">{item.reorderPoint}</td>
                  <td className="py-2 text-right text-slate-400">{item.qtyOnOrder}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </Card>
    </div>
  );
}
