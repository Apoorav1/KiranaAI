"use client";

import { useMemo, useState } from "react";

import { DataTable, type DataColumn } from "@/components/common/DataTable";
import { EmptyState } from "@/components/common/EmptyState";
import { StockIndicator } from "@/components/inventory/StockIndicator";
import type { InventoryItem } from "@/types/inventory";

interface InventoryTableProps {
  items: InventoryItem[];
}

export function InventoryTable({ items }: InventoryTableProps) {
  const [query, setQuery] = useState("");

  const filteredItems = useMemo(() => {
    return items.filter((item) =>
      [item.name, item.sku, item.category, item.supplier].some((value) =>
        value.toLowerCase().includes(query.toLowerCase())
      )
    );
  }, [items, query]);

  const columns: DataColumn<InventoryItem>[] = [
    {
      key: "product",
      header: "Product",
      render: (item) => (
        <div>
          <p className="font-medium text-slate-100">{item.name}</p>
          <p className="text-xs text-slate-500">{item.sku} • {item.category}</p>
        </div>
      )
    },
    {
      key: "stock",
      header: "Stock",
      render: (item) => (
        <div>
          <p className="font-medium text-slate-100">{item.stock}</p>
          <p className="text-xs text-slate-500">Reorder @ {item.reorderPoint}</p>
        </div>
      )
    },
    {
      key: "coverage",
      header: "Cover",
      render: (item) => `${item.daysCover} days`
    },
    {
      key: "velocity",
      header: "Velocity",
      render: (item) => `${item.velocity}/day`
    },
    {
      key: "supplier",
      header: "Supplier",
      render: (item) => item.supplier
    },
    {
      key: "status",
      header: "Status",
      render: (item) => <StockIndicator level={item.stockLevel} />
    }
  ];

  return (
    <div className="space-y-4">
      <div className="flex flex-col gap-3 md:flex-row md:items-center md:justify-between">
        <div>
          <h3 className="text-lg font-semibold text-slate-50">Inventory Table</h3>
          <p className="text-sm text-slate-400">Search live SKU inventory and stock health.</p>
        </div>
        <input
          value={query}
          onChange={(event) => setQuery(event.target.value)}
          placeholder="Search products, SKU, supplier..."
          className="w-full rounded-2xl border border-slate-800 bg-slate-950/80 px-4 py-3 text-sm text-slate-100 outline-none ring-0 placeholder:text-slate-500 md:max-w-sm"
        />
      </div>
      {filteredItems.length ? (
        <DataTable columns={columns} data={filteredItems} rowKey={(item) => item.id} />
      ) : (
        <EmptyState title="No inventory match" description="Try a different SKU, supplier, or product category filter." />
      )}
    </div>
  );
}
