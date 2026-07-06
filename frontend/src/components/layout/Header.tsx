"use client";

import { usePathname } from "next/navigation";
import { Bell, Store, Wifi } from "lucide-react";

import { Badge } from "@/components/common/Badge";
import { notifications } from "@/lib/mock-data";

export function Header() {
  const pathname = usePathname();
  if (pathname.startsWith("/onboarding")) return null;

  return (
    <header className="sticky top-0 z-20 border-b border-slate-800 bg-slate-950/75 px-4 py-4 backdrop-blur xl:px-8">
      <div className="flex flex-col gap-4 lg:flex-row lg:items-center lg:justify-between">
        <div className="flex items-center gap-3">
          <div className="flex h-11 w-11 items-center justify-center rounded-2xl border border-emerald-500/20 bg-emerald-500/10 text-emerald-200">
            <Store className="h-5 w-5" />
          </div>
          <div>
            <p className="text-xs uppercase tracking-[0.24em] text-slate-500">Store</p>
            <h2 className="text-xl font-semibold text-slate-50">KiranaAI Neighborhood Hub</h2>
          </div>
        </div>
        <div className="flex flex-wrap items-center gap-3">
          <Badge variant="info" className="gap-2">
            <Wifi className="h-3.5 w-3.5" /> live telemetry
          </Badge>
          <div className="flex items-center gap-2 rounded-2xl border border-slate-800 bg-slate-900/80 px-4 py-2 text-sm text-slate-300">
            <Bell className="h-4 w-4 text-amber-300" />
            {notifications[0]}
          </div>
        </div>
      </div>
    </header>
  );
}
