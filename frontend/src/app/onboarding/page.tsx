"use client";

import { useEffect, useMemo, useState } from "react";
import { useRouter } from "next/navigation";
import {
  ArrowRight,
  Cable,
  CheckCircle2,
  Database,
  FileSpreadsheet,
  Globe,
  Loader2,
  Pencil,
  RadioTower,
  Rocket,
  Sparkles,
  Store
} from "lucide-react";

import { Badge } from "@/components/common/Badge";
import { connectorCatalog, generateSyncActivity } from "@/lib/connector-data";
import { cn } from "@/lib/utils";
import { useConnectorsStore } from "@/store/connectors";
import type { ConnectorCategory } from "@/types/connector";

const categoryIcons: Record<ConnectorCategory, typeof Globe> = {
  api: Globe,
  file: FileSpreadsheet,
  sensor: RadioTower,
  database: Database,
  enterprise: Cable,
  manual: Pencil
};

const steps = ["Store profile", "Choose sources", "Connect & test", "First ingestion", "Ready"];

type ConnectPhase = "waiting" | "testing" | "connected";

interface IngestedEvent {
  id: string;
  label: string;
  detail: string;
}

export default function OnboardingPage() {
  const router = useRouter();
  const addInstance = useConnectorsStore((state) => state.addInstance);

  const [step, setStep] = useState(0);
  const [storeName, setStoreName] = useState("");
  const [city, setCity] = useState("");
  const [storeFormat, setStoreFormat] = useState("Neighborhood kirana");
  const [selectedTypes, setSelectedTypes] = useState<string[]>(["rest-api", "sensor-stream"]);
  const [connectPhases, setConnectPhases] = useState<Record<string, ConnectPhase>>({});
  const [ingested, setIngested] = useState<IngestedEvent[]>([]);
  const [recordCount, setRecordCount] = useState(0);

  const selectableCatalog = useMemo(() => connectorCatalog.filter((spec) => !spec.comingSoon), []);
  const selectedSpecs = useMemo(
    () => selectableCatalog.filter((spec) => selectedTypes.includes(spec.typeId)),
    [selectableCatalog, selectedTypes]
  );

  // Step 2: sequentially "test" each selected source.
  useEffect(() => {
    if (step !== 2) return;
    setConnectPhases(Object.fromEntries(selectedTypes.map((typeId) => [typeId, "waiting" as ConnectPhase])));
    let cancelled = false;
    const run = async () => {
      for (const typeId of selectedTypes) {
        if (cancelled) return;
        setConnectPhases((previous) => ({ ...previous, [typeId]: "testing" }));
        await new Promise((resolve) => setTimeout(resolve, 1100 + Math.random() * 600));
        if (cancelled) return;
        setConnectPhases((previous) => ({ ...previous, [typeId]: "connected" }));
      }
    };
    void run();
    return () => {
      cancelled = true;
    };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [step]);

  // Step 3: stream simulated ingestion events.
  useEffect(() => {
    if (step !== 3) return;
    setIngested([]);
    setRecordCount(0);
    const interval = setInterval(() => {
      const specs = selectedSpecs.length > 0 ? selectedSpecs : selectableCatalog.slice(0, 2);
      const spec = specs[Math.floor(Math.random() * specs.length)];
      const activity = generateSyncActivity(spec.name, spec.typeId);
      setIngested((previous) => [{ id: activity.id, label: activity.eventType, detail: activity.summary }, ...previous].slice(0, 8));
      setRecordCount((previous) => previous + 6 + Math.floor(Math.random() * 9));
    }, 750);
    return () => clearInterval(interval);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [step]);

  const allConnected = selectedTypes.length > 0 && selectedTypes.every((typeId) => connectPhases[typeId] === "connected");

  const finish = () => {
    for (const spec of selectedSpecs) {
      addInstance(spec.typeId, `${spec.name} — ${storeName || "My store"}`, Math.floor(recordCount / Math.max(selectedSpecs.length, 1)));
    }
    window.localStorage.setItem("kiranaai:onboarded", "1");
    window.localStorage.setItem(
      "kiranaai:store-profile",
      JSON.stringify({ storeName: storeName || "My store", city, storeFormat })
    );
    router.push("/command-center");
  };

  return (
    <div className="mx-auto max-w-4xl space-y-8 py-8">
      <header className="text-center">
        <p className="text-xs uppercase tracking-[0.3em] text-emerald-300">KiranaAI setup</p>
        <h1 className="mt-3 text-3xl font-semibold text-slate-50">Bring your store online in five minutes</h1>
        <p className="mx-auto mt-3 max-w-2xl text-sm leading-6 text-slate-400">
          KiranaAI turns your sales, stock, and sensor data into a live digital twin managed by eight AI agents — so you
          stop losing money to stockouts, spoilage, and guesswork. Connect what you have; we handle the rest.
        </p>
      </header>

      <ol className="flex items-center justify-center gap-2">
        {steps.map((label, index) => (
          <li key={label} className="flex items-center gap-2">
            <span
              className={cn(
                "flex h-7 w-7 items-center justify-center rounded-full border text-xs font-semibold",
                index < step && "border-emerald-500/50 bg-emerald-500/20 text-emerald-200",
                index === step && "border-emerald-400 bg-emerald-500/10 text-emerald-100 shadow-glow",
                index > step && "border-slate-700 bg-slate-900 text-slate-500"
              )}
            >
              {index < step ? <CheckCircle2 className="h-4 w-4" /> : index + 1}
            </span>
            <span className={cn("hidden text-xs sm:block", index === step ? "text-slate-200" : "text-slate-500")}>{label}</span>
            {index < steps.length - 1 && <span className="h-px w-6 bg-slate-800" />}
          </li>
        ))}
      </ol>

      <section className="rounded-3xl border border-slate-800 bg-slate-900/80 p-8 shadow-glow backdrop-blur-sm">
        {step === 0 && (
          <div className="space-y-6">
            <div className="flex items-center gap-3">
              <div className="flex h-11 w-11 items-center justify-center rounded-2xl border border-emerald-500/20 bg-emerald-500/10 text-emerald-200">
                <Store className="h-5 w-5" />
              </div>
              <div>
                <h2 className="text-lg font-semibold text-slate-50">Tell us about your store</h2>
                <p className="text-sm text-slate-400">This seeds your digital twin and calibrates the agents.</p>
              </div>
            </div>
            <div className="grid gap-4 sm:grid-cols-2">
              <label className="space-y-1 text-xs text-slate-400">
                Store name *
                <input
                  value={storeName}
                  onChange={(event) => setStoreName(event.target.value)}
                  placeholder="Sharma General Store"
                  className="w-full rounded-xl border border-slate-700 bg-slate-950/70 px-3 py-2.5 text-sm text-slate-100 outline-none focus:border-emerald-500/50"
                />
              </label>
              <label className="space-y-1 text-xs text-slate-400">
                City
                <input
                  value={city}
                  onChange={(event) => setCity(event.target.value)}
                  placeholder="Pune"
                  className="w-full rounded-xl border border-slate-700 bg-slate-950/70 px-3 py-2.5 text-sm text-slate-100 outline-none focus:border-emerald-500/50"
                />
              </label>
              <label className="space-y-1 text-xs text-slate-400 sm:col-span-2">
                Store format
                <select
                  value={storeFormat}
                  onChange={(event) => setStoreFormat(event.target.value)}
                  className="w-full rounded-xl border border-slate-700 bg-slate-950/70 px-3 py-2.5 text-sm text-slate-100 outline-none focus:border-emerald-500/50"
                >
                  <option>Neighborhood kirana</option>
                  <option>Supermarket</option>
                  <option>Pharmacy</option>
                  <option>Convenience / forecourt</option>
                </select>
              </label>
            </div>
          </div>
        )}

        {step === 1 && (
          <div className="space-y-6">
            <div>
              <h2 className="text-lg font-semibold text-slate-50">Where does your data live today?</h2>
              <p className="text-sm text-slate-400">
                Pick everything that applies — you can add more later. No system at all? Manual configuration works too.
              </p>
            </div>
            <div className="grid gap-3 sm:grid-cols-2">
              {selectableCatalog.map((spec) => {
                const Icon = categoryIcons[spec.category];
                const selected = selectedTypes.includes(spec.typeId);
                return (
                  <button
                    key={spec.typeId}
                    onClick={() =>
                      setSelectedTypes((previous) =>
                        selected ? previous.filter((typeId) => typeId !== spec.typeId) : [...previous, spec.typeId]
                      )
                    }
                    className={cn(
                      "rounded-2xl border p-4 text-left transition",
                      selected ? "border-emerald-500/50 bg-emerald-500/10 shadow-glow" : "border-slate-800 bg-slate-950/60 hover:border-emerald-500/30"
                    )}
                  >
                    <div className="flex items-center justify-between">
                      <Icon className="h-5 w-5 text-emerald-300" />
                      {selected && <CheckCircle2 className="h-4 w-4 text-emerald-300" />}
                    </div>
                    <h3 className="mt-3 text-sm font-semibold text-slate-50">{spec.name}</h3>
                    <p className="mt-1 text-xs leading-5 text-slate-400">{spec.description}</p>
                  </button>
                );
              })}
            </div>
          </div>
        )}

        {step === 2 && (
          <div className="space-y-6">
            <div>
              <h2 className="text-lg font-semibold text-slate-50">Connecting your sources</h2>
              <p className="text-sm text-slate-400">
                Each source is verified with a handshake before any data moves. In this demo the connections are simulated.
              </p>
            </div>
            <div className="space-y-3">
              {selectedSpecs.map((spec) => {
                const phase = connectPhases[spec.typeId] ?? "waiting";
                const Icon = categoryIcons[spec.category];
                return (
                  <div key={spec.typeId} className="flex items-center justify-between rounded-2xl border border-slate-800 bg-slate-950/60 px-5 py-4">
                    <div className="flex items-center gap-3">
                      <Icon className="h-5 w-5 text-emerald-300" />
                      <div>
                        <p className="text-sm font-medium text-slate-100">{spec.name}</p>
                        <p className="text-xs text-slate-500">
                          {phase === "waiting" && "Queued"}
                          {phase === "testing" && "Testing credentials and reachability…"}
                          {phase === "connected" && "Handshake OK — schema mapped to the digital twin"}
                        </p>
                      </div>
                    </div>
                    {phase === "testing" && <Loader2 className="h-5 w-5 animate-spin text-sky-300" />}
                    {phase === "connected" && <CheckCircle2 className="h-5 w-5 text-emerald-300" />}
                    {phase === "waiting" && <span className="h-5 w-5 rounded-full border border-slate-700" />}
                  </div>
                );
              })}
            </div>
          </div>
        )}

        {step === 3 && (
          <div className="space-y-6">
            <div className="flex items-center justify-between">
              <div>
                <h2 className="text-lg font-semibold text-slate-50">First data flowing in</h2>
                <p className="text-sm text-slate-400">Records are normalized into events and briefed to your agents in real time.</p>
              </div>
              <Badge variant="success">{recordCount.toLocaleString()} records ingested</Badge>
            </div>
            <div className="max-h-72 space-y-2 overflow-y-auto pr-1">
              {ingested.map((event) => (
                <div key={event.id} className="rounded-xl border border-slate-800 bg-slate-950/60 p-3">
                  <p className="text-[11px] uppercase tracking-[0.14em] text-slate-500">{event.label}</p>
                  <p className="mt-1 text-xs leading-5 text-slate-300">{event.detail}</p>
                </div>
              ))}
              {ingested.length === 0 && <p className="py-8 text-center text-xs text-slate-500">Opening the pipes…</p>}
            </div>
          </div>
        )}

        {step === 4 && (
          <div className="space-y-6 text-center">
            <div className="mx-auto flex h-14 w-14 items-center justify-center rounded-full border border-emerald-500/40 bg-emerald-500/10 text-emerald-200">
              <Rocket className="h-6 w-6" />
            </div>
            <div>
              <h2 className="text-2xl font-semibold text-slate-50">{storeName || "Your store"} is live on KiranaAI</h2>
              <p className="mx-auto mt-2 max-w-xl text-sm leading-6 text-slate-400">
                {recordCount.toLocaleString()} records from {selectedSpecs.length} source{selectedSpecs.length === 1 ? "" : "s"} now
                power your digital twin. Eight AI agents are already at work:
              </p>
            </div>
            <div className="grid gap-3 text-left sm:grid-cols-3">
              {[
                "Demand Forecast is building your first 7-day sales forecast",
                "Inventory has flagged SKUs approaching reorder points",
                "Procurement is drafting a replenishment plan for your approval"
              ].map((item) => (
                <div key={item} className="flex gap-2 rounded-2xl border border-slate-800 bg-slate-950/60 p-4 text-xs leading-5 text-slate-300">
                  <Sparkles className="h-4 w-4 shrink-0 text-emerald-300" />
                  {item}
                </div>
              ))}
            </div>
            <button
              onClick={finish}
              className="mx-auto flex items-center gap-2 rounded-2xl border border-emerald-500/40 bg-emerald-500/15 px-6 py-3 text-sm font-semibold text-emerald-100 transition hover:bg-emerald-500/25"
            >
              Enter your Command Center <ArrowRight className="h-4 w-4" />
            </button>
          </div>
        )}

        {step < 4 && (
          <div className="mt-8 flex items-center justify-between border-t border-slate-800 pt-6">
            <button
              onClick={() => setStep((previous) => Math.max(0, previous - 1))}
              disabled={step === 0}
              className="rounded-xl border border-slate-700 bg-slate-950/70 px-4 py-2 text-sm text-slate-300 transition hover:text-slate-100 disabled:opacity-40"
            >
              Back
            </button>
            <button
              onClick={() => setStep((previous) => previous + 1)}
              disabled={(step === 0 && storeName.trim() === "") || (step === 1 && selectedTypes.length === 0) || (step === 2 && !allConnected)}
              className="flex items-center gap-2 rounded-xl border border-emerald-500/40 bg-emerald-500/10 px-5 py-2 text-sm font-medium text-emerald-200 transition hover:bg-emerald-500/20 disabled:opacity-40"
            >
              {step === 2 && !allConnected ? "Connecting…" : step === 3 ? "Looks good" : "Continue"}
              <ArrowRight className="h-4 w-4" />
            </button>
          </div>
        )}
      </section>

      <p className="text-center text-xs text-slate-600">
        Demo environment — connections are simulated. Production deployments use the same flow against live systems.
      </p>
    </div>
  );
}
