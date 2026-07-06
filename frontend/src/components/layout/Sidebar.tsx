"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import {
  Bot,
  Brain,
  Boxes,
  Building2,
  CircleDot,
  Cpu,
  GitBranch,
  LayoutDashboard,
  MessageSquareText,
  Plug,
  Router,
  Scale,
  ShieldCheck,
  Users
} from "lucide-react";

import { Badge } from "@/components/common/Badge";
import { cn } from "@/lib/utils";
import { useAgentsStore } from "@/store/agents";

const items = [
  { href: "/command-center", label: "Command Center", icon: LayoutDashboard },
  { href: "/connectors", label: "Data Sources", icon: Plug },
  { href: "/digital-twin", label: "Digital Twin", icon: Cpu },
  { href: "/agents", label: "Agents", icon: Bot },
  { href: "/conversations", label: "Conversations", icon: MessageSquareText },
  { href: "/knowledge", label: "Knowledge Graph", icon: GitBranch },
  { href: "/inventory", label: "Inventory", icon: Boxes },
  { href: "/procurement", label: "Procurement", icon: Building2 },
  { href: "/customers", label: "Customers", icon: Users },
  { href: "/decisions", label: "Decisions", icon: Scale },
  { href: "/evaluations", label: "Evaluations", icon: Brain },
  { href: "/model-router", label: "Model Router", icon: Router }
];

export function Sidebar() {
  const pathname = usePathname();
  const agents = useAgentsStore((state) => state.agents);
  const healthyAgents = agents.filter((agent) => agent.status === "healthy").length;

  if (pathname.startsWith("/onboarding")) return null;

  return (
    <aside className="hidden w-72 shrink-0 border-r border-slate-800 bg-slate-950/80 p-6 lg:flex lg:flex-col">
      <div className="rounded-2xl border border-emerald-500/20 bg-radar p-5 shadow-glow">
        <p className="text-xs uppercase tracking-[0.3em] text-emerald-300">KiranaAI</p>
        <h1 className="mt-3 text-2xl font-semibold text-slate-50">Mission Control</h1>
        <p className="mt-2 text-sm leading-6 text-slate-400">AI-native operating system for neighborhood commerce.</p>
        <Link
          href="/onboarding"
          className="mt-3 inline-block text-xs font-medium text-emerald-300 underline-offset-2 hover:underline"
        >
          Run guided setup →
        </Link>
      </div>
      <nav className="mt-8 flex-1 space-y-2">
        {items.map((item) => {
          const active = pathname === item.href || pathname.startsWith(`${item.href}/`);
          const Icon = item.icon;
          return (
            <Link
              key={item.href}
              href={item.href}
              className={cn(
                "flex items-center gap-3 rounded-2xl px-4 py-3 text-sm font-medium transition",
                active
                  ? "bg-emerald-500/10 text-emerald-100 shadow-glow"
                  : "text-slate-400 hover:bg-slate-900 hover:text-slate-100"
              )}
            >
              <Icon className="h-4 w-4" />
              {item.label}
            </Link>
          );
        })}
      </nav>
      <div className="space-y-3 rounded-2xl border border-slate-800 bg-slate-900/80 p-4">
        <div className="flex items-center justify-between">
          <p className="text-sm font-medium text-slate-100">Agent Mesh</p>
          <Badge variant="success">{healthyAgents}/{agents.length} healthy</Badge>
        </div>
        <div className="space-y-2 text-sm text-slate-400">
          {agents.slice(0, 4).map((agent) => (
            <div key={agent.id} className="flex items-center justify-between rounded-xl bg-slate-950/70 px-3 py-2">
              <span>{agent.code}</span>
              <span className="flex items-center gap-2 capitalize text-slate-300">
                <CircleDot className={cn(
                  "h-3 w-3",
                  agent.status === "healthy" && "text-emerald-300",
                  agent.status === "warning" && "text-amber-300",
                  agent.status === "critical" && "text-rose-300",
                  agent.status === "thinking" && "text-sky-300"
                )} />
                {agent.status}
              </span>
            </div>
          ))}
        </div>
        <div className="rounded-xl border border-dashed border-slate-700 p-3 text-xs text-slate-500">
          <ShieldCheck className="mb-2 h-4 w-4 text-emerald-300" />
          Autonomous guardrails active for pricing, replenishment, and customer offers.
        </div>
      </div>
    </aside>
  );
}
