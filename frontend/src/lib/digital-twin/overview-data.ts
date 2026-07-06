// Auto-generated — do not edit manually

export interface DtDateRange {
  start: string;
  end: string;
}

export interface DtRowCounts {
  stores: number;
  departments: number;
  suppliers: number;
  products: number;
  customers: number;
  employees: number;
  inventory: number;
  transactions: number;
  transactionItems: number;
  purchaseOrders: number;
  purchaseOrderItems: number;
  promotions: number;
}

export interface DtMetadata {
  generatedAt: string;
  dateRange: DtDateRange;
  rowCounts: DtRowCounts;
}

export const dtMetadata: DtMetadata = {
  "generatedAt": "2026-06-04T03:38:57.919Z",
  "dateRange": {
    "start": "2017-01-04",
    "end": "2026-12-31"
  },
  "rowCounts": {
    "stores": 5,
    "departments": 17,
    "suppliers": 40,
    "products": 199,
    "customers": 2000,
    "employees": 135,
    "inventory": 995,
    "transactions": 64682,
    "transactionItems": 369129,
    "purchaseOrders": 1665,
    "purchaseOrderItems": 12371,
    "promotions": 83
  }
};

export interface DtStoreSummary {
  store_id: string;
  store_name: string;
  neighborhood: string;
  city: string;
  sqft: number;
  latitude: number;
  longitude: number;
}

export const stores: DtStoreSummary[] = [
  {
    "store_id": "STR-001",
    "store_name": "KiranaFresh Capitol Hill",
    "neighborhood": "Capitol Hill",
    "city": "Seattle",
    "sqft": 28000,
    "latitude": 47.6143,
    "longitude": -122.3209
  },
  {
    "store_id": "STR-002",
    "store_name": "KiranaFresh Ballard",
    "neighborhood": "Ballard",
    "city": "Seattle",
    "sqft": 35000,
    "latitude": 47.6686,
    "longitude": -122.3846
  },
  {
    "store_id": "STR-003",
    "store_name": "KiranaFresh Bellevue",
    "neighborhood": "Downtown Bellevue",
    "city": "Bellevue",
    "sqft": 42000,
    "latitude": 47.6177,
    "longitude": -122.1953
  },
  {
    "store_id": "STR-004",
    "store_name": "KiranaFresh Redmond",
    "neighborhood": "Overlake",
    "city": "Redmond",
    "sqft": 32000,
    "latitude": 47.674,
    "longitude": -122.1215
  },
  {
    "store_id": "STR-005",
    "store_name": "KiranaFresh Fremont",
    "neighborhood": "Fremont",
    "city": "Seattle",
    "sqft": 22000,
    "latitude": 47.6516,
    "longitude": -122.3499
  }
];

export interface DtKpiSummary {
  totalRevenue: number;
  totalTransactions: number;
  avgBasketSize: number;
  avgItemsPerTransaction: number;
  totalCustomers: number;
  totalProducts: number;
  totalEmployees: number;
}

export const kpiSummary: DtKpiSummary = {
  "totalRevenue": 3802938.77,
  "totalTransactions": 64682,
  "avgBasketSize": 58.79,
  "avgItemsPerTransaction": 9.97,
  "totalCustomers": 2000,
  "totalProducts": 199,
  "totalEmployees": 135
};

export interface DtKpiByStore {
  storeId: string;
  storeName: string;
  revenue: number;
  transactions: number;
  avgBasket: number;
}

export const kpiByStore: DtKpiByStore[] = [
  {
    "storeId": "STR-003",
    "storeName": "KiranaFresh Bellevue",
    "revenue": 1004144.35,
    "transactions": 16929,
    "avgBasket": 59.32
  },
  {
    "storeId": "STR-002",
    "storeName": "KiranaFresh Ballard",
    "revenue": 833206.41,
    "transactions": 14187,
    "avgBasket": 58.73
  },
  {
    "storeId": "STR-004",
    "storeName": "KiranaFresh Redmond",
    "revenue": 761351.96,
    "transactions": 13098,
    "avgBasket": 58.13
  },
  {
    "storeId": "STR-001",
    "storeName": "KiranaFresh Capitol Hill",
    "revenue": 658320.42,
    "transactions": 11166,
    "avgBasket": 58.96
  },
  {
    "storeId": "STR-005",
    "storeName": "KiranaFresh Fremont",
    "revenue": 545915.63,
    "transactions": 9302,
    "avgBasket": 58.69
  }
];

export interface DtMonthlyRevenue {
  month: string;
  revenue: number;
  transactions: number;
}

export const monthlyRevenue: DtMonthlyRevenue[] = [
  {
    "month": "2025-06",
    "revenue": 305976.64,
    "transactions": 5202
  },
  {
    "month": "2025-07",
    "revenue": 329484.9,
    "transactions": 5651
  },
  {
    "month": "2025-08",
    "revenue": 336026.99,
    "transactions": 5779
  },
  {
    "month": "2025-09",
    "revenue": 306161.61,
    "transactions": 5196
  },
  {
    "month": "2025-10",
    "revenue": 316653.13,
    "transactions": 5426
  },
  {
    "month": "2025-11",
    "revenue": 363295.17,
    "transactions": 6197
  },
  {
    "month": "2025-12",
    "revenue": 395412.34,
    "transactions": 6739
  },
  {
    "month": "2026-01",
    "revenue": 277150.44,
    "transactions": 4653
  },
  {
    "month": "2026-02",
    "revenue": 238901.72,
    "transactions": 3971
  },
  {
    "month": "2026-03",
    "revenue": 293300.62,
    "transactions": 5014
  },
  {
    "month": "2026-04",
    "revenue": 293670.36,
    "transactions": 4963
  },
  {
    "month": "2026-05",
    "revenue": 329643.97,
    "transactions": 5606
  },
  {
    "month": "2026-06",
    "revenue": 17260.88,
    "transactions": 285
  }
];

export interface DtMonthlyRevenueByStore {
  month: string;
  storeId: string;
  revenue: number;
}

export const monthlyRevenueByStore: DtMonthlyRevenueByStore[] = [
  {
    "month": "2025-06",
    "storeId": "STR-001",
    "revenue": 52666.75
  },
  {
    "month": "2025-06",
    "storeId": "STR-002",
    "revenue": 63593.64
  },
  {
    "month": "2025-06",
    "storeId": "STR-003",
    "revenue": 84693.58
  },
  {
    "month": "2025-06",
    "storeId": "STR-004",
    "revenue": 61240.01
  },
  {
    "month": "2025-06",
    "storeId": "STR-005",
    "revenue": 43782.66
  },
  {
    "month": "2025-07",
    "storeId": "STR-001",
    "revenue": 57021.06
  },
  {
    "month": "2025-07",
    "storeId": "STR-002",
    "revenue": 74201.66
  },
  {
    "month": "2025-07",
    "storeId": "STR-003",
    "revenue": 87227.79
  },
  {
    "month": "2025-07",
    "storeId": "STR-004",
    "revenue": 65576.8
  },
  {
    "month": "2025-07",
    "storeId": "STR-005",
    "revenue": 45457.59
  },
  {
    "month": "2025-08",
    "storeId": "STR-001",
    "revenue": 58135.67
  },
  {
    "month": "2025-08",
    "storeId": "STR-002",
    "revenue": 74020.71
  },
  {
    "month": "2025-08",
    "storeId": "STR-003",
    "revenue": 88015.74
  },
  {
    "month": "2025-08",
    "storeId": "STR-004",
    "revenue": 66472.81
  },
  {
    "month": "2025-08",
    "storeId": "STR-005",
    "revenue": 49382.06
  },
  {
    "month": "2025-09",
    "storeId": "STR-001",
    "revenue": 51337.35
  },
  {
    "month": "2025-09",
    "storeId": "STR-002",
    "revenue": 66349.61
  },
  {
    "month": "2025-09",
    "storeId": "STR-003",
    "revenue": 81285.8
  },
  {
    "month": "2025-09",
    "storeId": "STR-004",
    "revenue": 62278.13
  },
  {
    "month": "2025-09",
    "storeId": "STR-005",
    "revenue": 44910.72
  },
  {
    "month": "2025-10",
    "storeId": "STR-001",
    "revenue": 53942.86
  },
  {
    "month": "2025-10",
    "storeId": "STR-002",
    "revenue": 70446.48
  },
  {
    "month": "2025-10",
    "storeId": "STR-003",
    "revenue": 81188.68
  },
  {
    "month": "2025-10",
    "storeId": "STR-004",
    "revenue": 63019.72
  },
  {
    "month": "2025-10",
    "storeId": "STR-005",
    "revenue": 48055.39
  },
  {
    "month": "2025-11",
    "storeId": "STR-001",
    "revenue": 64618.78
  },
  {
    "month": "2025-11",
    "storeId": "STR-002",
    "revenue": 77738.74
  },
  {
    "month": "2025-11",
    "storeId": "STR-003",
    "revenue": 97482.49
  },
  {
    "month": "2025-11",
    "storeId": "STR-004",
    "revenue": 71216.11
  },
  {
    "month": "2025-11",
    "storeId": "STR-005",
    "revenue": 52239.05
  },
  {
    "month": "2025-12",
    "storeId": "STR-001",
    "revenue": 68166.01
  },
  {
    "month": "2025-12",
    "storeId": "STR-002",
    "revenue": 86121.09
  },
  {
    "month": "2025-12",
    "storeId": "STR-003",
    "revenue": 105730.06
  },
  {
    "month": "2025-12",
    "storeId": "STR-004",
    "revenue": 78909.88
  },
  {
    "month": "2025-12",
    "storeId": "STR-005",
    "revenue": 56485.3
  },
  {
    "month": "2026-01",
    "storeId": "STR-001",
    "revenue": 50582.53
  },
  {
    "month": "2026-01",
    "storeId": "STR-002",
    "revenue": 60611.51
  },
  {
    "month": "2026-01",
    "storeId": "STR-003",
    "revenue": 71112.61
  },
  {
    "month": "2026-01",
    "storeId": "STR-004",
    "revenue": 54377.21
  },
  {
    "month": "2026-01",
    "storeId": "STR-005",
    "revenue": 40466.58
  },
  {
    "month": "2026-02",
    "storeId": "STR-001",
    "revenue": 44144.19
  },
  {
    "month": "2026-02",
    "storeId": "STR-002",
    "revenue": 53427.27
  },
  {
    "month": "2026-02",
    "storeId": "STR-003",
    "revenue": 60171.65
  },
  {
    "month": "2026-02",
    "storeId": "STR-004",
    "revenue": 48520.93
  },
  {
    "month": "2026-02",
    "storeId": "STR-005",
    "revenue": 32637.68
  },
  {
    "month": "2026-03",
    "storeId": "STR-001",
    "revenue": 47109.37
  },
  {
    "month": "2026-03",
    "storeId": "STR-002",
    "revenue": 65488.03
  },
  {
    "month": "2026-03",
    "storeId": "STR-003",
    "revenue": 77294.63
  },
  {
    "month": "2026-03",
    "storeId": "STR-004",
    "revenue": 62542.62
  },
  {
    "month": "2026-03",
    "storeId": "STR-005",
    "revenue": 40865.97
  },
  {
    "month": "2026-04",
    "storeId": "STR-001",
    "revenue": 48327.06
  },
  {
    "month": "2026-04",
    "storeId": "STR-002",
    "revenue": 67909.25
  },
  {
    "month": "2026-04",
    "storeId": "STR-003",
    "revenue": 78569.75
  },
  {
    "month": "2026-04",
    "storeId": "STR-004",
    "revenue": 57029.17
  },
  {
    "month": "2026-04",
    "storeId": "STR-005",
    "revenue": 41835.13
  },
  {
    "month": "2026-05",
    "storeId": "STR-001",
    "revenue": 59508.23
  },
  {
    "month": "2026-05",
    "storeId": "STR-002",
    "revenue": 69902.55
  },
  {
    "month": "2026-05",
    "storeId": "STR-003",
    "revenue": 86219.81
  },
  {
    "month": "2026-05",
    "storeId": "STR-004",
    "revenue": 66696.11
  },
  {
    "month": "2026-05",
    "storeId": "STR-005",
    "revenue": 47317.27
  },
  {
    "month": "2026-06",
    "storeId": "STR-001",
    "revenue": 2760.56
  },
  {
    "month": "2026-06",
    "storeId": "STR-002",
    "revenue": 3395.87
  },
  {
    "month": "2026-06",
    "storeId": "STR-003",
    "revenue": 5151.76
  },
  {
    "month": "2026-06",
    "storeId": "STR-004",
    "revenue": 3472.46
  },
  {
    "month": "2026-06",
    "storeId": "STR-005",
    "revenue": 2480.23
  }
];

export interface DtDepartmentRevenue {
  departmentId: string;
  departmentName: string;
  revenue: number;
  itemsSold: number;
}

export const departmentRevenue: DtDepartmentRevenue[] = [
  {
    "departmentId": "DEPT-03",
    "departmentName": "Meat & Seafood",
    "revenue": 569296.99,
    "itemsSold": 73636
  },
  {
    "departmentId": "DEPT-02",
    "departmentName": "Dairy & Eggs",
    "revenue": 502134.13,
    "itemsSold": 110495
  },
  {
    "departmentId": "DEPT-15",
    "departmentName": "Beer, Wine & Spirits",
    "revenue": 371579.37,
    "itemsSold": 24157
  },
  {
    "departmentId": "DEPT-01",
    "departmentName": "Produce",
    "revenue": 351382.73,
    "itemsSold": 134092
  },
  {
    "departmentId": "DEPT-07",
    "departmentName": "Beverages",
    "revenue": 266158.02,
    "itemsSold": 48140
  },
  {
    "departmentId": "DEPT-05",
    "departmentName": "Deli & Prepared Foods",
    "revenue": 264640.62,
    "itemsSold": 36469
  },
  {
    "departmentId": "DEPT-04",
    "departmentName": "Bakery",
    "revenue": 257752.25,
    "itemsSold": 48225
  },
  {
    "departmentId": "DEPT-06",
    "departmentName": "Frozen Foods",
    "revenue": 181101.49,
    "itemsSold": 36272
  },
  {
    "departmentId": "DEPT-08",
    "departmentName": "Snacks & Candy",
    "revenue": 139753.42,
    "itemsSold": 30129
  },
  {
    "departmentId": "DEPT-12",
    "departmentName": "Health & Wellness",
    "revenue": 94939.03,
    "itemsSold": 6103
  },
  {
    "departmentId": "DEPT-13",
    "departmentName": "Household & Cleaning",
    "revenue": 85135.96,
    "itemsSold": 12457
  },
  {
    "departmentId": "DEPT-11",
    "departmentName": "Breakfast & Cereal",
    "revenue": 82915.55,
    "itemsSold": 18260
  },
  {
    "departmentId": "DEPT-09",
    "departmentName": "Canned & Packaged Goods",
    "revenue": 78162.76,
    "itemsSold": 30075
  },
  {
    "departmentId": "DEPT-17",
    "departmentName": "Baby & Pet",
    "revenue": 74927.22,
    "itemsSold": 6067
  },
  {
    "departmentId": "DEPT-16",
    "departmentName": "International Foods",
    "revenue": 55026.48,
    "itemsSold": 11990
  },
  {
    "departmentId": "DEPT-10",
    "departmentName": "Condiments & Sauces",
    "revenue": 42107.29,
    "itemsSold": 12298
  },
  {
    "departmentId": "DEPT-14",
    "departmentName": "Personal Care",
    "revenue": 32363.71,
    "itemsSold": 6222
  }
];

export interface DtInventoryHealthSummary {
  healthy: number;
  low: number;
  critical: number;
  outOfStock: number;
}

export const inventoryHealthSummary: DtInventoryHealthSummary = {
  "healthy": 789,
  "low": 129,
  "critical": 72,
  "outOfStock": 5
};

export interface DtInventoryHealthByStore {
  storeId: string;
  healthy: number;
  low: number;
  critical: number;
  outOfStock: number;
}

export const inventoryHealthByStore: DtInventoryHealthByStore[] = [
  {
    "storeId": "STR-001",
    "healthy": 149,
    "low": 30,
    "critical": 18,
    "outOfStock": 2
  },
  {
    "storeId": "STR-002",
    "healthy": 166,
    "low": 22,
    "critical": 11,
    "outOfStock": 0
  },
  {
    "storeId": "STR-003",
    "healthy": 147,
    "low": 37,
    "critical": 13,
    "outOfStock": 2
  },
  {
    "storeId": "STR-004",
    "healthy": 166,
    "low": 17,
    "critical": 15,
    "outOfStock": 1
  },
  {
    "storeId": "STR-005",
    "healthy": 161,
    "low": 23,
    "critical": 15,
    "outOfStock": 0
  }
];
