"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import type { ReactNode } from "react";

import { cn } from "@/lib/utils";

const tabs = [
  { href: "/digital-twin", label: "Overview" },
  { href: "/digital-twin/sales", label: "Sales" },
  { href: "/digital-twin/inventory", label: "Inventory" },
  { href: "/digital-twin/supply-chain", label: "Supply Chain" },
  { href: "/digital-twin/customers", label: "Customers" },
  { href: "/digital-twin/workforce", label: "Workforce" },
];

export default function DigitalTwinLayout({ children }: { children: ReactNode }) {
  const pathname = usePathname();

  return (
    <div className="space-y-6">
      <div>
        <p className="text-sm uppercase tracking-[0.2em] text-emerald-300">Digital Twin</p>
        <h1 className="mt-2 text-3xl font-semibold text-slate-50">
          KiranaFresh Seattle — Business Digital Twin
        </h1>
        <p className="mt-3 max-w-3xl text-sm leading-6 text-slate-400">
          Comprehensive operational view across 5 stores, 199 products, 2,000 customers, and 64K+ transactions.
        </p>
      </div>

      <nav className="flex gap-1 overflow-x-auto rounded-2xl border border-slate-800 bg-slate-950/80 p-1.5">
        {tabs.map((tab) => {
          const active = pathname === tab.href;
          return (
            <Link
              key={tab.href}
              href={tab.href}
              className={cn(
                "whitespace-nowrap rounded-xl px-4 py-2 text-sm font-medium transition",
                active
                  ? "bg-emerald-500/15 text-emerald-100 shadow-glow"
                  : "text-slate-400 hover:bg-slate-900 hover:text-slate-200"
              )}
            >
              {tab.label}
            </Link>
          );
        })}
      </nav>

      {children}
    </div>
  );
}
