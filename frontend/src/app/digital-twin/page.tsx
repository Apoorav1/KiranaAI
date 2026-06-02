"use client";

import { Boxes, Database, GitBranch, Layers, Zap } from "lucide-react";

import { Badge } from "@/components/common/Badge";
import { Card } from "@/components/common/Card";
import { MetricCard } from "@/components/charts/MetricCard";
import { useDigitalTwinStore } from "@/store/digital-twin";

export default function DigitalTwinPage() {
  const { domains, entities, simulations, selectedDomain } = useDigitalTwinStore();
  const domain = domains.find((d) => d.domain === selectedDomain);

  const entityTypes = [...new Set(entities.map((e) => e.entityType))];
  const totalEvents = entities.reduce((sum, e) => sum + e.eventCount, 0);
  const totalRelationships = entities.reduce((sum, e) => sum + e.relationshipCount, 0);

  return (
    <div className="space-y-6">
      <div>
        <p className="text-sm uppercase tracking-[0.2em] text-emerald-300">Digital Twin Factory</p>
        <h1 className="mt-2 text-3xl font-semibold text-slate-50">
          Domain: <span className="capitalize">{selectedDomain}</span>
        </h1>
        <p className="mt-1 text-sm text-slate-400">
          {domain?.description ?? "AI-native digital twin for commerce"}
        </p>
      </div>

      {/* Metrics */}
      <div className="grid gap-4 md:grid-cols-4">
        <MetricCard title="Entity Types" value={String(entityTypes.length)} delta={`of ${domain?.entities.length ?? 0} defined`} tone="info" icon={Boxes} />
        <MetricCard title="Twin Entities" value={String(entities.length)} delta="active instances" tone="success" icon={Layers} />
        <MetricCard title="Relationships" value={String(totalRelationships)} delta="graph edges" tone="info" icon={GitBranch} />
        <MetricCard title="Events Logged" value={String(totalEvents)} delta="state changes" tone="success" icon={Zap} />
      </div>

      {/* Entities Table */}
      <Card>
        <div className="mb-4 flex items-center justify-between">
          <h2 className="text-lg font-semibold text-slate-100">Twin Entities</h2>
          <Badge variant="info">{entities.length} entities</Badge>
        </div>
        <div className="overflow-x-auto">
          <table className="w-full text-sm">
            <thead>
              <tr className="border-b border-slate-800 text-left text-slate-400">
                <th className="pb-3 pr-4">ID</th>
                <th className="pb-3 pr-4">Type</th>
                <th className="pb-3 pr-4">Name</th>
                <th className="pb-3 pr-4 text-right">Events</th>
                <th className="pb-3 pr-4 text-right">Relationships</th>
                <th className="pb-3 text-right">Updated</th>
              </tr>
            </thead>
            <tbody>
              {entities.map((entity) => (
                <tr key={entity.id} className="border-b border-slate-800/50 text-slate-300">
                  <td className="py-3 pr-4 font-mono text-xs text-slate-400">{entity.id}</td>
                  <td className="py-3 pr-4">
                    <Badge variant="outline">{entity.entityType}</Badge>
                  </td>
                  <td className="py-3 pr-4">{(entity.state as Record<string, string>).name ?? "—"}</td>
                  <td className="py-3 pr-4 text-right">{entity.eventCount}</td>
                  <td className="py-3 pr-4 text-right">{entity.relationshipCount}</td>
                  <td className="py-3 text-right text-xs text-slate-500">
                    {new Date(entity.updatedAt).toLocaleDateString()}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </Card>

      {/* Simulations */}
      <Card>
        <div className="mb-4 flex items-center justify-between">
          <h2 className="text-lg font-semibold text-slate-100">Available Simulations</h2>
          <Badge variant="info">{simulations.length} plugins</Badge>
        </div>
        <div className="grid gap-3 md:grid-cols-2 lg:grid-cols-3">
          {simulations.map((sim) => (
            <div key={sim.type} className="rounded-xl border border-slate-800 bg-slate-900/50 p-4">
              <p className="font-medium capitalize text-slate-200">{sim.type.replace(/_/g, " ")}</p>
              <p className="mt-1 text-xs text-slate-400">{sim.description}</p>
              <button className="mt-3 rounded-lg bg-emerald-500/10 px-3 py-1.5 text-xs font-medium text-emerald-300 transition hover:bg-emerald-500/20">
                Run Simulation
              </button>
            </div>
          ))}
        </div>
      </Card>

      {/* Domain Config */}
      {domain && (
        <Card>
          <h2 className="mb-4 text-lg font-semibold text-slate-100">Domain Configuration</h2>
          <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-3">
            <div>
              <p className="text-xs font-medium uppercase tracking-wider text-slate-400">Entities ({domain.entities.length})</p>
              <div className="mt-2 flex flex-wrap gap-1.5">
                {domain.entities.map((e) => <Badge key={e} variant="outline">{e}</Badge>)}
              </div>
            </div>
            <div>
              <p className="text-xs font-medium uppercase tracking-wider text-slate-400">Agents ({domain.agents.length})</p>
              <div className="mt-2 flex flex-wrap gap-1.5">
                {domain.agents.map((a) => <Badge key={a} variant="success">{a}</Badge>)}
              </div>
            </div>
            <div>
              <p className="text-xs font-medium uppercase tracking-wider text-slate-400">Metrics ({domain.metrics.length})</p>
              <div className="mt-2 flex flex-wrap gap-1.5">
                {domain.metrics.map((m) => <Badge key={m} variant="info">{m}</Badge>)}
              </div>
            </div>
          </div>
        </Card>
      )}

      {/* Data Sources */}
      <Card>
        <div className="mb-4 flex items-center justify-between">
          <h2 className="text-lg font-semibold text-slate-100">Data Sources</h2>
          <Badge variant="success">Connected</Badge>
        </div>
        <div className="grid gap-3 md:grid-cols-2">
          <div className="rounded-xl border border-slate-800 bg-slate-900/50 p-4">
            <div className="flex items-center gap-2">
              <Database className="h-4 w-4 text-emerald-400" />
              <p className="font-medium text-slate-200">GroceryDataset.csv</p>
            </div>
            <p className="mt-1 text-xs text-slate-400">Product catalog — ~5,000 products with category, price, discount, rating, descriptions</p>
            <div className="mt-2 flex gap-2">
              <Badge variant="outline">1.5 MB</Badge>
              <Badge variant="outline">8 columns</Badge>
              <Badge variant="info">Products</Badge>
            </div>
          </div>
          <div className="rounded-xl border border-slate-800 bg-slate-900/50 p-4">
            <div className="flex items-center gap-2">
              <Database className="h-4 w-4 text-emerald-400" />
              <p className="font-medium text-slate-200">RetailTransactions_data_Kaggle.csv</p>
            </div>
            <p className="mt-1 text-xs text-slate-400">Retail transactions — ~10M rows with customer, product, cost, payment, promotions, seasonality</p>
            <div className="mt-2 flex gap-2">
              <Badge variant="outline">157 MB</Badge>
              <Badge variant="outline">13 columns</Badge>
              <Badge variant="info">Transactions</Badge>
            </div>
          </div>
          <div className="rounded-xl border border-slate-800 bg-slate-900/50 p-4">
            <div className="flex items-center gap-2">
              <Database className="h-4 w-4 text-sky-400" />
              <p className="font-medium text-slate-200">FoodData_Central (USDA)</p>
            </div>
            <p className="mt-1 text-xs text-slate-400">Food nutrition data — branded foods, nutrients, categories, portions, retention factors</p>
            <div className="mt-2 flex gap-2">
              <Badge variant="outline">~3 GB</Badge>
              <Badge variant="outline">35 tables</Badge>
              <Badge variant="warning">Nutrition</Badge>
            </div>
          </div>
          <div className="rounded-xl border border-slate-800 bg-slate-900/50 p-4">
            <div className="flex items-center gap-2">
              <Database className="h-4 w-4 text-sky-400" />
              <p className="font-medium text-slate-200">GroceryStoreDataset</p>
            </div>
            <p className="mt-1 text-xs text-slate-400">Product image classification — 81 product classes (fruits, vegetables, packages) with iconic images</p>
            <div className="mt-2 flex gap-2">
              <Badge variant="outline">Images</Badge>
              <Badge variant="outline">81 classes</Badge>
              <Badge variant="warning">Vision</Badge>
            </div>
          </div>
        </div>
      </Card>
    </div>
  );
}
