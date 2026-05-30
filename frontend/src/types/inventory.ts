export type StockLevel = "healthy" | "low" | "critical" | "out";

export interface Product {
  id: string;
  name: string;
  sku: string;
  category: string;
  supplier: string;
  unitCost: number;
  price: number;
}

export interface InventoryItem extends Product {
  stock: number;
  reorderPoint: number;
  daysCover: number;
  stockLevel: StockLevel;
  velocity: number;
  lastUpdated: string;
}

export interface ReplenishmentOrder {
  id: string;
  productId: string;
  supplier: string;
  recommendedQty: number;
  eta: string;
  savings: string;
  reason: string;
  status: "draft" | "pending" | "approved";
}
