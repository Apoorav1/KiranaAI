"use client";

import { useEffect, useMemo, useRef, useState } from "react";
import Link from "next/link";
import {
  Activity,
  AlertTriangle,
  Cable,
  Database,
  FileSpreadsheet,
  Globe,
  Pencil,
  Plug,
  RadioTower,
  RefreshCw,
  Sparkles,
  Thermometer,
  Trash2,
  Upload
} from "lucide-react";

import { Badge } from "@/components/common/Badge";
import { Card } from "@/components/common/Card";
import { connectorCatalog } from "@/lib/connector-data";
import { cn } from "@/lib/utils";
import { useConnectorsStore } from "@/store/connectors";
import type { ConnectorCategory, ConnectorSpec } from "@/types/connector";

const categoryIcons: Record<ConnectorCategory, typeof Globe> = {
  api: Globe,
  file: FileSpreadsheet,
  sensor: RadioTower,
  database: Database,
  enterprise: Cable,
  manual: Pencil
};

const TEMPERATURE_ALERT_THRESHOLD = 6;

function timeAgo(iso: string | null): string {
  if (!iso) return "never";
  const seconds = Math.max(0, Math.floor((Date.now() - new Date(iso).getTime()) / 1000));
  if (seconds < 60) return `${seconds}s ago`;
  const minutes = Math.floor(seconds / 60);
  if (minutes < 60) return `${minutes}m ago`;
  return `${Math.floor(minutes / 60)}h ago`;
}

export default function ConnectorsPage() {
  const { instances, activity, sensorFeed, streaming, addInstance, removeInstance, syncInstance, pushSensorReading, setStreaming } =
    useConnectorsStore();
  const [selectedSpec, setSelectedSpec] = useState<ConnectorSpec | null>(null);
  const [formName, setFormName] = useState("");
  const [uploadSummary, setUploadSummary] = useState<string | null>(null);
  const fileInputRef = useRef<HTMLInputElement>(null);

  useEffect(() => {
    if (!streaming) return;
    const interval = setInterval(() => pushSensorReading(), 2200);
    return () => clearInterval(interval);
  }, [streaming, pushSensorReading]);

  const latestReading = sensorFeed[0];
  const alertReading = useMemo(
    () => sensorFeed.find((reading) => reading.value > TEMPERATURE_ALERT_THRESHOLD),
    [sensorFeed]
  );

  const handleConnect = () => {
    if (!selectedSpec) return;
    addInstance(selectedSpec.typeId, formName.trim() || selectedSpec.name);
    setSelectedSpec(null);
    setFormName("");
  };

  const handleFile = (file: File) => {
    const reader = new FileReader();
    reader.onload = () => {
      const text = String(reader.result ?? "");
      const rows = Math.max(0, text.split(/\r?\n/).filter((line) => line.trim().length > 0).length - 1);
      addInstance("csv-upload", file.name, rows);
      setUploadSummary(`${file.name}: ${rows} rows parsed, normalized, and published to the event stream.`);
    };
    reader.readAsText(file);
  };

  return (
    <div className="space-y-6">
      <section className="flex flex-col gap-4 lg:flex-row lg:items-end lg:justify-between">
        <div>
          <p className="text-sm uppercase tracking-[0.2em] text-emerald-300">Data Sources</p>
          <h1 className="mt-2 text-3xl font-semibold text-slate-50">Connect your store’s systems in minutes</h1>
          <p className="mt-3 max-w-3xl text-sm leading-6 text-slate-400">
            KiranaAI ingests data from your POS, spreadsheets, sensors, and back-office databases into one live digital
            twin. Every record you connect makes the agent recommendations sharper — no IT project required.
          </p>
        </div>
        <div className="flex items-center gap-3">
          <Badge variant="info">demo mode · simulated connectors</Badge>
          <Link
            href="/onboarding"
            className="rounded-2xl border border-emerald-500/30 bg-emerald-500/10 px-4 py-2 text-sm font-medium text-emerald-200 transition hover:bg-emerald-500/20"
          >
            Run guided setup
          </Link>
        </div>
      </section>

      <section className="grid gap-4 md:grid-cols-2 xl:grid-cols-3">
        {instances.map((instance) => {
          const spec = connectorCatalog.find((entry) => entry.typeId === instance.typeId);
          const Icon = spec ? categoryIcons[spec.category] : Plug;
          return (
            <Card key={instance.id} className="space-y-4">
              <div className="flex items-start justify-between gap-3">
                <div className="flex items-center gap-3">
                  <div className="flex h-10 w-10 items-center justify-center rounded-2xl border border-emerald-500/20 bg-emerald-500/10 text-emerald-200">
                    <Icon className="h-4 w-4" />
                  </div>
                  <div>
                    <h3 className="text-sm font-semibold text-slate-50">{instance.name}</h3>
                    <p className="text-xs text-slate-500">{spec?.name ?? instance.typeId}</p>
                  </div>
                </div>
                <Badge
                  variant={instance.status === "connected" ? "success" : instance.status === "syncing" ? "info" : "danger"}
                >
                  {instance.status}
                </Badge>
              </div>
              <p className="text-xs leading-5 text-slate-400">{instance.statusMessage}</p>
              <div className="flex items-center justify-between text-xs text-slate-500">
                <span>Last sync {timeAgo(instance.lastSyncAt)}</span>
                <span>{instance.totalRecords.toLocaleString()} records</span>
              </div>
              <div className="flex gap-2">
                <button
                  onClick={() => void syncInstance(instance.id)}
                  disabled={instance.status === "syncing"}
                  className="flex flex-1 items-center justify-center gap-2 rounded-xl border border-slate-700 bg-slate-950/70 px-3 py-2 text-xs font-medium text-slate-200 transition hover:border-emerald-500/40 hover:text-emerald-200 disabled:opacity-60"
                >
                  <RefreshCw className={cn("h-3.5 w-3.5", instance.status === "syncing" && "animate-spin")} />
                  {instance.status === "syncing" ? "Syncing…" : "Sync now"}
                </button>
                <button
                  onClick={() => removeInstance(instance.id)}
                  className="flex items-center justify-center rounded-xl border border-slate-800 bg-slate-950/70 px-3 py-2 text-slate-500 transition hover:border-rose-500/40 hover:text-rose-300"
                  aria-label={`Remove ${instance.name}`}
                >
                  <Trash2 className="h-3.5 w-3.5" />
                </button>
              </div>
            </Card>
          );
        })}
      </section>

      <section className="grid gap-6 xl:grid-cols-[1.1fr_0.9fr]">
        <Card className="space-y-4">
          <div className="flex items-center justify-between">
            <div>
              <h2 className="text-lg font-semibold text-slate-50">Live sensor feed</h2>
              <p className="text-sm text-slate-400">Cold-storage telemetry streaming into the digital twin.</p>
            </div>
            <button
              onClick={() => setStreaming(!streaming)}
              className={cn(
                "flex items-center gap-2 rounded-xl border px-3 py-2 text-xs font-medium transition",
                streaming
                  ? "border-emerald-500/40 bg-emerald-500/10 text-emerald-200"
                  : "border-slate-700 bg-slate-950/70 text-slate-400"
              )}
            >
              <RadioTower className="h-3.5 w-3.5" />
              {streaming ? "Streaming" : "Paused"}
            </button>
          </div>
          <div className="flex items-center gap-4 rounded-2xl border border-slate-800 bg-slate-950/70 p-4">
            <Thermometer
              className={cn(
                "h-8 w-8",
                latestReading && latestReading.value > TEMPERATURE_ALERT_THRESHOLD ? "text-rose-300" : "text-emerald-300"
              )}
            />
            <div>
              <p className="text-2xl font-semibold text-slate-50">
                {latestReading ? `${latestReading.value.toFixed(1)} ${latestReading.unit}` : "—"}
              </p>
              <p className="text-xs text-slate-500">cold-storage-1 · reading every ~2s</p>
            </div>
          </div>
          {alertReading && (
            <div className="flex items-start gap-3 rounded-2xl border border-amber-500/30 bg-amber-500/10 p-4 text-sm text-amber-100">
              <AlertTriangle className="mt-0.5 h-4 w-4 shrink-0" />
              <span>
                Temperature excursion detected ({alertReading.value.toFixed(1)}°C &gt; {TEMPERATURE_ALERT_THRESHOLD}°C safe
                limit). The Inventory agent has flagged dairy stock for inspection and drafted a spoilage-prevention action.
              </span>
            </div>
          )}
          <div className="max-h-64 space-y-2 overflow-y-auto pr-1">
            {sensorFeed.map((reading) => (
              <div
                key={reading.id}
                className="flex items-center justify-between rounded-xl border border-slate-800 bg-slate-950/60 px-4 py-2 text-xs"
              >
                <span className="text-slate-400">{new Date(reading.timestamp).toLocaleTimeString()}</span>
                <span className="text-slate-300">{reading.deviceId}</span>
                <span
                  className={cn(
                    "font-semibold",
                    reading.value > TEMPERATURE_ALERT_THRESHOLD ? "text-rose-300" : "text-emerald-200"
                  )}
                >
                  {reading.value.toFixed(1)} {reading.unit}
                </span>
              </div>
            ))}
            {sensorFeed.length === 0 && <p className="py-6 text-center text-xs text-slate-500">Waiting for readings…</p>}
          </div>
        </Card>

        <div className="space-y-6">
          <Card className="space-y-4">
            <div>
              <h2 className="text-lg font-semibold text-slate-50">Upload a file</h2>
              <p className="text-sm text-slate-400">
                Drop a CSV export from your billing software or khata app. Sales columns are auto-detected and turned into
                events.
              </p>
            </div>
            <button
              onClick={() => fileInputRef.current?.click()}
              className="flex w-full flex-col items-center gap-2 rounded-2xl border border-dashed border-slate-700 bg-slate-950/60 p-6 text-sm text-slate-400 transition hover:border-emerald-500/40 hover:text-emerald-200"
            >
              <Upload className="h-5 w-5" />
              Click to choose a .csv file
            </button>
            <input
              ref={fileInputRef}
              type="file"
              accept=".csv,text/csv"
              className="hidden"
              onChange={(event) => {
                const file = event.target.files?.[0];
                if (file) handleFile(file);
                event.target.value = "";
              }}
            />
            {uploadSummary && (
              <div className="rounded-2xl border border-emerald-500/30 bg-emerald-500/10 p-4 text-xs leading-5 text-emerald-100">
                {uploadSummary}
              </div>
            )}
            <a href="/samples/pos_sales_sample.csv" download className="text-xs text-sky-300 underline-offset-2 hover:underline">
              Download a sample sales CSV to try it
            </a>
          </Card>

          <Card className="space-y-3">
            <div className="flex items-center gap-2">
              <Activity className="h-4 w-4 text-emerald-300" />
              <h2 className="text-lg font-semibold text-slate-50">Ingestion activity</h2>
            </div>
            <div className="max-h-72 space-y-2 overflow-y-auto pr-1">
              {activity.map((entry) => (
                <div key={entry.id} className="rounded-xl border border-slate-800 bg-slate-950/60 p-3">
                  <div className="flex items-center justify-between text-[11px] uppercase tracking-[0.14em] text-slate-500">
                    <span>{entry.eventType}</span>
                    <span>{timeAgo(entry.timestamp)}</span>
                  </div>
                  <p className="mt-1 text-xs font-medium text-slate-200">{entry.connectorName}</p>
                  <p className="mt-1 text-xs leading-5 text-slate-400">{entry.summary}</p>
                </div>
              ))}
            </div>
          </Card>
        </div>
      </section>

      <section className="space-y-4">
        <div>
          <h2 className="text-xl font-semibold text-slate-50">Add a data source</h2>
          <p className="text-sm text-slate-400">
            Every source below implements the same connector contract, so real integrations swap in without changing
            anything downstream.
          </p>
        </div>
        <div className="grid gap-4 md:grid-cols-2 xl:grid-cols-3">
          {connectorCatalog.map((spec) => {
            const Icon = categoryIcons[spec.category];
            const selected = selectedSpec?.typeId === spec.typeId;
            return (
              <button
                key={spec.typeId}
                disabled={spec.comingSoon}
                onClick={() => {
                  setSelectedSpec(selected ? null : spec);
                  setFormName("");
                }}
                className={cn(
                  "rounded-2xl border p-5 text-left transition",
                  spec.comingSoon
                    ? "cursor-not-allowed border-slate-800 bg-slate-950/40 opacity-60"
                    : selected
                      ? "border-emerald-500/50 bg-emerald-500/10 shadow-glow"
                      : "border-slate-800 bg-slate-900/70 hover:border-emerald-500/30"
                )}
              >
                <div className="flex items-center justify-between">
                  <Icon className="h-5 w-5 text-emerald-300" />
                  <div className="flex gap-2">
                    <Badge variant="outline">{spec.mode}</Badge>
                    {spec.comingSoon && <Badge variant="warning">soon</Badge>}
                  </div>
                </div>
                <h3 className="mt-3 text-sm font-semibold text-slate-50">{spec.name}</h3>
                <p className="mt-2 text-xs leading-5 text-slate-400">{spec.description}</p>
              </button>
            );
          })}
        </div>

        {selectedSpec && (
          <Card className="space-y-4">
            <div className="flex items-center gap-2">
              <Sparkles className="h-4 w-4 text-emerald-300" />
              <h3 className="text-sm font-semibold text-slate-50">Connect {selectedSpec.name}</h3>
            </div>
            <div className="grid gap-3 md:grid-cols-2">
              <label className="space-y-1 text-xs text-slate-400">
                Display name
                <input
                  value={formName}
                  onChange={(event) => setFormName(event.target.value)}
                  placeholder={selectedSpec.name}
                  className="w-full rounded-xl border border-slate-700 bg-slate-950/70 px-3 py-2 text-sm text-slate-100 outline-none focus:border-emerald-500/50"
                />
              </label>
              {selectedSpec.configFields.map((field) => (
                <label key={field.key} className="space-y-1 text-xs text-slate-400">
                  {field.label}
                  {field.required ? " *" : ""}
                  <input
                    type={field.secret ? "password" : "text"}
                    placeholder={field.placeholder}
                    className="w-full rounded-xl border border-slate-700 bg-slate-950/70 px-3 py-2 text-sm text-slate-100 outline-none focus:border-emerald-500/50"
                  />
                </label>
              ))}
            </div>
            <div className="flex items-center justify-between">
              <p className="text-xs text-slate-500">
                Demo mode simulates the handshake. In production this calls POST /api/connectors and runs a live
                connection test.
              </p>
              <button
                onClick={handleConnect}
                className="rounded-xl border border-emerald-500/40 bg-emerald-500/10 px-4 py-2 text-sm font-medium text-emerald-200 transition hover:bg-emerald-500/20"
              >
                Connect &amp; test
              </button>
            </div>
          </Card>
        )}
      </section>
    </div>
  );
}
