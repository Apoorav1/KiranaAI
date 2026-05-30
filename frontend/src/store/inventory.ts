import { create } from "zustand";

import {
  inventoryItems as initialItems,
  replenishmentOrders as initialReplenishments
} from "@/lib/mock-data";
import type { InventoryItem, ReplenishmentOrder } from "@/types/inventory";

interface InventoryState {
  items: InventoryItem[];
  replenishments: ReplenishmentOrder[];
  search: string;
  setSearch: (search: string) => void;
}

export const useInventoryStore = create<InventoryState>((set) => ({
  items: initialItems,
  replenishments: initialReplenishments,
  search: "",
  setSearch: (search) => set({ search })
}));
