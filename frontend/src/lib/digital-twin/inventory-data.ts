// Auto-generated — do not edit manually

export interface DtInventoryByDepartment {
  departmentName: string;
  totalUnits: number;
  totalValue: number;
  avgDaysOfSupply: number;
  itemsBelowReorder: number;
}

export const inventoryByDepartment: DtInventoryByDepartment[] = [
  {
    "departmentName": "Beer, Wine & Spirits",
    "totalUnits": 4544,
    "totalValue": 29111.5,
    "avgDaysOfSupply": 17.71,
    "itemsBelowReorder": 5
  },
  {
    "departmentName": "Meat & Seafood",
    "totalUnits": 7481,
    "totalValue": 28180.1,
    "avgDaysOfSupply": 13.57,
    "itemsBelowReorder": 13
  },
  {
    "departmentName": "Health & Wellness",
    "totalUnits": 3529,
    "totalValue": 22276,
    "avgDaysOfSupply": 11.51,
    "itemsBelowReorder": 4
  },
  {
    "departmentName": "Dairy & Eggs",
    "totalUnits": 10355,
    "totalValue": 21549.5,
    "avgDaysOfSupply": 17.19,
    "itemsBelowReorder": 16
  },
  {
    "departmentName": "Baby & Pet",
    "totalUnits": 3891,
    "totalValue": 21337,
    "avgDaysOfSupply": 14.4,
    "itemsBelowReorder": 7
  },
  {
    "departmentName": "Produce",
    "totalUnits": 14718,
    "totalValue": 16446.61,
    "avgDaysOfSupply": 16.1,
    "itemsBelowReorder": 24
  },
  {
    "departmentName": "Deli & Prepared Foods",
    "totalUnits": 5258,
    "totalValue": 16038.5,
    "avgDaysOfSupply": 15.97,
    "itemsBelowReorder": 8
  },
  {
    "departmentName": "Bakery",
    "totalUnits": 5813,
    "totalValue": 13889.3,
    "avgDaysOfSupply": 18.15,
    "itemsBelowReorder": 6
  },
  {
    "departmentName": "Beverages",
    "totalUnits": 5754,
    "totalValue": 13621.3,
    "avgDaysOfSupply": 14.31,
    "itemsBelowReorder": 11
  },
  {
    "departmentName": "Snacks & Candy",
    "totalUnits": 6572,
    "totalValue": 13596.8,
    "avgDaysOfSupply": 15.86,
    "itemsBelowReorder": 5
  },
  {
    "departmentName": "International Foods",
    "totalUnits": 5338,
    "totalValue": 10908,
    "avgDaysOfSupply": 17.95,
    "itemsBelowReorder": 5
  },
  {
    "departmentName": "Frozen Foods",
    "totalUnits": 4966,
    "totalValue": 10892,
    "avgDaysOfSupply": 16.29,
    "itemsBelowReorder": 9
  },
  {
    "departmentName": "Household & Cleaning",
    "totalUnits": 3782,
    "totalValue": 10592,
    "avgDaysOfSupply": 14.81,
    "itemsBelowReorder": 6
  },
  {
    "departmentName": "Breakfast & Cereal",
    "totalUnits": 4701,
    "totalValue": 8871.2,
    "avgDaysOfSupply": 18.67,
    "itemsBelowReorder": 3
  },
  {
    "departmentName": "Personal Care",
    "totalUnits": 4056,
    "totalValue": 8552.5,
    "avgDaysOfSupply": 17.04,
    "itemsBelowReorder": 6
  },
  {
    "departmentName": "Condiments & Sauces",
    "totalUnits": 5211,
    "totalValue": 7996,
    "avgDaysOfSupply": 14.54,
    "itemsBelowReorder": 8
  },
  {
    "departmentName": "Canned & Packaged Goods",
    "totalUnits": 6178,
    "totalValue": 6910.4,
    "avgDaysOfSupply": 15.78,
    "itemsBelowReorder": 7
  }
];

export interface DtInventoryByStore {
  storeId: string;
  storeName: string;
  totalUnits: number;
  totalValue: number;
  skuCount: number;
  avgDaysOfSupply: number;
}

export const inventoryByStore: DtInventoryByStore[] = [
  {
    "storeId": "STR-004",
    "storeName": "KiranaFresh Redmond",
    "totalUnits": 21909,
    "totalValue": 55154.26,
    "skuCount": 199,
    "avgDaysOfSupply": 17.37
  },
  {
    "storeId": "STR-005",
    "storeName": "KiranaFresh Fremont",
    "totalUnits": 21268,
    "totalValue": 54394.13,
    "skuCount": 199,
    "avgDaysOfSupply": 14.95
  },
  {
    "storeId": "STR-002",
    "storeName": "KiranaFresh Ballard",
    "totalUnits": 20993,
    "totalValue": 53021.54,
    "skuCount": 199,
    "avgDaysOfSupply": 15.55
  },
  {
    "storeId": "STR-003",
    "storeName": "KiranaFresh Bellevue",
    "totalUnits": 18976,
    "totalValue": 50046.87,
    "skuCount": 199,
    "avgDaysOfSupply": 15.44
  },
  {
    "storeId": "STR-001",
    "storeName": "KiranaFresh Capitol Hill",
    "totalUnits": 19001,
    "totalValue": 48151.91,
    "skuCount": 199,
    "avgDaysOfSupply": 16.2
  }
];

export interface DtReorderAlert {
  productId: string;
  productName: string;
  department: string;
  storeId: string;
  storeName: string;
  qtyOnHand: number;
  reorderPoint: number;
  qtyOnOrder: number;
}

export const reorderAlerts: DtReorderAlert[] = [
  {
    "productId": "SKU-10146",
    "productName": "Maple Syrup 12oz",
    "department": "Breakfast & Cereal",
    "storeId": "STR-001",
    "storeName": "KiranaFresh Capitol Hill",
    "qtyOnHand": 0,
    "reorderPoint": 47,
    "qtyOnOrder": 8
  },
  {
    "productId": "SKU-10116",
    "productName": "Fruit Snacks 10ct",
    "department": "Snacks & Candy",
    "storeId": "STR-003",
    "storeName": "KiranaFresh Bellevue",
    "qtyOnHand": 0,
    "reorderPoint": 44,
    "qtyOnOrder": 7
  },
  {
    "productId": "SKU-10149",
    "productName": "Instant Oatmeal packets 10ct",
    "department": "Breakfast & Cereal",
    "storeId": "STR-001",
    "storeName": "KiranaFresh Capitol Hill",
    "qtyOnHand": 2,
    "reorderPoint": 46,
    "qtyOnOrder": 86
  },
  {
    "productId": "SKU-10019",
    "productName": "Limes",
    "department": "Produce",
    "storeId": "STR-004",
    "storeName": "KiranaFresh Redmond",
    "qtyOnHand": 1,
    "reorderPoint": 44,
    "qtyOnOrder": 68
  },
  {
    "productId": "SKU-10054",
    "productName": "Atlantic Salmon Fillet",
    "department": "Meat & Seafood",
    "storeId": "STR-002",
    "storeName": "KiranaFresh Ballard",
    "qtyOnHand": 4,
    "reorderPoint": 47,
    "qtyOnOrder": 87
  },
  {
    "productId": "SKU-10178",
    "productName": "Rosé 750ml",
    "department": "Beer, Wine & Spirits",
    "storeId": "STR-001",
    "storeName": "KiranaFresh Capitol Hill",
    "qtyOnHand": 1,
    "reorderPoint": 43,
    "qtyOnOrder": 89
  },
  {
    "productId": "SKU-10125",
    "productName": "Canned Tuna 5oz",
    "department": "Canned & Packaged Goods",
    "storeId": "STR-002",
    "storeName": "KiranaFresh Ballard",
    "qtyOnHand": 6,
    "reorderPoint": 47,
    "qtyOnOrder": 27
  },
  {
    "productId": "SKU-10071",
    "productName": "Cinnamon Rolls 6ct",
    "department": "Bakery",
    "storeId": "STR-002",
    "storeName": "KiranaFresh Ballard",
    "qtyOnHand": 8,
    "reorderPoint": 49,
    "qtyOnOrder": 45
  },
  {
    "productId": "SKU-10123",
    "productName": "Canned Black Beans 15oz",
    "department": "Canned & Packaged Goods",
    "storeId": "STR-004",
    "storeName": "KiranaFresh Redmond",
    "qtyOnHand": 1,
    "reorderPoint": 40,
    "qtyOnOrder": 65
  },
  {
    "productId": "SKU-10135",
    "productName": "Soy Sauce 15oz",
    "department": "Condiments & Sauces",
    "storeId": "STR-002",
    "storeName": "KiranaFresh Ballard",
    "qtyOnHand": 2,
    "reorderPoint": 40,
    "qtyOnOrder": 37
  },
  {
    "productId": "SKU-10081",
    "productName": "Sushi Roll 8pc",
    "department": "Deli & Prepared Foods",
    "storeId": "STR-005",
    "storeName": "KiranaFresh Fremont",
    "qtyOnHand": 3,
    "reorderPoint": 41,
    "qtyOnOrder": 12
  },
  {
    "productId": "SKU-10019",
    "productName": "Limes",
    "department": "Produce",
    "storeId": "STR-005",
    "storeName": "KiranaFresh Fremont",
    "qtyOnHand": 6,
    "reorderPoint": 44,
    "qtyOnOrder": 47
  },
  {
    "productId": "SKU-10199",
    "productName": "Cat Litter 20lb",
    "department": "Baby & Pet",
    "storeId": "STR-001",
    "storeName": "KiranaFresh Capitol Hill",
    "qtyOnHand": 1,
    "reorderPoint": 38,
    "qtyOnOrder": 6
  },
  {
    "productId": "SKU-10118",
    "productName": "Kettle Chips 7.5oz",
    "department": "Snacks & Candy",
    "storeId": "STR-001",
    "storeName": "KiranaFresh Capitol Hill",
    "qtyOnHand": 2,
    "reorderPoint": 39,
    "qtyOnOrder": 37
  },
  {
    "productId": "SKU-10092",
    "productName": "Frozen Burritos 8ct",
    "department": "Frozen Foods",
    "storeId": "STR-003",
    "storeName": "KiranaFresh Bellevue",
    "qtyOnHand": 2,
    "reorderPoint": 39,
    "qtyOnOrder": 68
  },
  {
    "productId": "SKU-10006",
    "productName": "Strawberries 1lb",
    "department": "Produce",
    "storeId": "STR-005",
    "storeName": "KiranaFresh Fremont",
    "qtyOnHand": 11,
    "reorderPoint": 47,
    "qtyOnOrder": 5
  },
  {
    "productId": "SKU-10042",
    "productName": "Heavy Whipping Cream 1pt",
    "department": "Dairy & Eggs",
    "storeId": "STR-003",
    "storeName": "KiranaFresh Bellevue",
    "qtyOnHand": 0,
    "reorderPoint": 35,
    "qtyOnOrder": 17
  },
  {
    "productId": "SKU-10100",
    "productName": "Sparkling Water 12pk",
    "department": "Beverages",
    "storeId": "STR-001",
    "storeName": "KiranaFresh Capitol Hill",
    "qtyOnHand": 2,
    "reorderPoint": 37,
    "qtyOnOrder": 79
  },
  {
    "productId": "SKU-10052",
    "productName": "Ground Beef 80/20 1lb",
    "department": "Meat & Seafood",
    "storeId": "STR-005",
    "storeName": "KiranaFresh Fremont",
    "qtyOnHand": 3,
    "reorderPoint": 38,
    "qtyOnOrder": 63
  },
  {
    "productId": "SKU-10156",
    "productName": "Collagen Peptides 10oz",
    "department": "Health & Wellness",
    "storeId": "STR-003",
    "storeName": "KiranaFresh Bellevue",
    "qtyOnHand": 5,
    "reorderPoint": 40,
    "qtyOnOrder": 39
  },
  {
    "productId": "SKU-10135",
    "productName": "Soy Sauce 15oz",
    "department": "Condiments & Sauces",
    "storeId": "STR-004",
    "storeName": "KiranaFresh Redmond",
    "qtyOnHand": 5,
    "reorderPoint": 40,
    "qtyOnOrder": 84
  },
  {
    "productId": "SKU-10169",
    "productName": "Toothpaste 6oz",
    "department": "Personal Care",
    "storeId": "STR-005",
    "storeName": "KiranaFresh Fremont",
    "qtyOnHand": 7,
    "reorderPoint": 42,
    "qtyOnOrder": 73
  },
  {
    "productId": "SKU-10194",
    "productName": "Diapers Size 3 (28ct)",
    "department": "Baby & Pet",
    "storeId": "STR-001",
    "storeName": "KiranaFresh Capitol Hill",
    "qtyOnHand": 1,
    "reorderPoint": 32,
    "qtyOnOrder": 12
  },
  {
    "productId": "SKU-10020",
    "productName": "Green Grapes (seedless)",
    "department": "Produce",
    "storeId": "STR-004",
    "storeName": "KiranaFresh Redmond",
    "qtyOnHand": 2,
    "reorderPoint": 33,
    "qtyOnOrder": 81
  },
  {
    "productId": "SKU-10033",
    "productName": "Organic Whole Milk 1/2 gallon",
    "department": "Dairy & Eggs",
    "storeId": "STR-001",
    "storeName": "KiranaFresh Capitol Hill",
    "qtyOnHand": 4,
    "reorderPoint": 35,
    "qtyOnOrder": 26
  },
  {
    "productId": "SKU-10028",
    "productName": "Mushrooms 8oz (white)",
    "department": "Produce",
    "storeId": "STR-003",
    "storeName": "KiranaFresh Bellevue",
    "qtyOnHand": 4,
    "reorderPoint": 35,
    "qtyOnOrder": 17
  },
  {
    "productId": "SKU-10168",
    "productName": "Body Wash 16oz",
    "department": "Personal Care",
    "storeId": "STR-005",
    "storeName": "KiranaFresh Fremont",
    "qtyOnHand": 8,
    "reorderPoint": 39,
    "qtyOnOrder": 80
  },
  {
    "productId": "SKU-10017",
    "productName": "Cucumbers",
    "department": "Produce",
    "storeId": "STR-002",
    "storeName": "KiranaFresh Ballard",
    "qtyOnHand": 10,
    "reorderPoint": 41,
    "qtyOnOrder": 59
  },
  {
    "productId": "SKU-10043",
    "productName": "Sour Cream 16oz",
    "department": "Dairy & Eggs",
    "storeId": "STR-001",
    "storeName": "KiranaFresh Capitol Hill",
    "qtyOnHand": 0,
    "reorderPoint": 30,
    "qtyOnOrder": 57
  },
  {
    "productId": "SKU-10022",
    "productName": "Mango",
    "department": "Produce",
    "storeId": "STR-005",
    "storeName": "KiranaFresh Fremont",
    "qtyOnHand": 17,
    "reorderPoint": 47,
    "qtyOnOrder": 38
  },
  {
    "productId": "SKU-10028",
    "productName": "Mushrooms 8oz (white)",
    "department": "Produce",
    "storeId": "STR-005",
    "storeName": "KiranaFresh Fremont",
    "qtyOnHand": 6,
    "reorderPoint": 35,
    "qtyOnOrder": 32
  },
  {
    "productId": "SKU-10080",
    "productName": "Hummus 10oz",
    "department": "Deli & Prepared Foods",
    "storeId": "STR-001",
    "storeName": "KiranaFresh Capitol Hill",
    "qtyOnHand": 10,
    "reorderPoint": 39,
    "qtyOnOrder": 86
  },
  {
    "productId": "SKU-10086",
    "productName": "Frozen Pizza (pepperoni)",
    "department": "Frozen Foods",
    "storeId": "STR-003",
    "storeName": "KiranaFresh Bellevue",
    "qtyOnHand": 11,
    "reorderPoint": 40,
    "qtyOnOrder": 10
  },
  {
    "productId": "SKU-10093",
    "productName": "Frozen Fruit Blend 32oz",
    "department": "Frozen Foods",
    "storeId": "STR-004",
    "storeName": "KiranaFresh Redmond",
    "qtyOnHand": 18,
    "reorderPoint": 47,
    "qtyOnOrder": 90
  },
  {
    "productId": "SKU-10132",
    "productName": "Ketchup 20oz",
    "department": "Condiments & Sauces",
    "storeId": "STR-003",
    "storeName": "KiranaFresh Bellevue",
    "qtyOnHand": 17,
    "reorderPoint": 45,
    "qtyOnOrder": 86
  },
  {
    "productId": "SKU-10146",
    "productName": "Maple Syrup 12oz",
    "department": "Breakfast & Cereal",
    "storeId": "STR-004",
    "storeName": "KiranaFresh Redmond",
    "qtyOnHand": 20,
    "reorderPoint": 47,
    "qtyOnOrder": 33
  },
  {
    "productId": "SKU-10167",
    "productName": "Conditioner 12oz",
    "department": "Personal Care",
    "storeId": "STR-002",
    "storeName": "KiranaFresh Ballard",
    "qtyOnHand": 1,
    "reorderPoint": 27,
    "qtyOnOrder": 22
  },
  {
    "productId": "SKU-10089",
    "productName": "Frozen Waffles 10ct",
    "department": "Frozen Foods",
    "storeId": "STR-003",
    "storeName": "KiranaFresh Bellevue",
    "qtyOnHand": 5,
    "reorderPoint": 31,
    "qtyOnOrder": 65
  },
  {
    "productId": "SKU-10191",
    "productName": "Kimchi 14oz",
    "department": "International Foods",
    "storeId": "STR-004",
    "storeName": "KiranaFresh Redmond",
    "qtyOnHand": 12,
    "reorderPoint": 38,
    "qtyOnOrder": 30
  },
  {
    "productId": "SKU-10005",
    "productName": "Organic Baby Spinach 5oz",
    "department": "Produce",
    "storeId": "STR-002",
    "storeName": "KiranaFresh Ballard",
    "qtyOnHand": 1,
    "reorderPoint": 26,
    "qtyOnOrder": 18
  },
  {
    "productId": "SKU-10004",
    "productName": "Avocados (Hass)",
    "department": "Produce",
    "storeId": "STR-004",
    "storeName": "KiranaFresh Redmond",
    "qtyOnHand": 16,
    "reorderPoint": 41,
    "qtyOnOrder": 60
  },
  {
    "productId": "SKU-10108",
    "productName": "Potato Chips 8oz",
    "department": "Snacks & Candy",
    "storeId": "STR-005",
    "storeName": "KiranaFresh Fremont",
    "qtyOnHand": 5,
    "reorderPoint": 29,
    "qtyOnOrder": 73
  },
  {
    "productId": "SKU-10017",
    "productName": "Cucumbers",
    "department": "Produce",
    "storeId": "STR-001",
    "storeName": "KiranaFresh Capitol Hill",
    "qtyOnHand": 18,
    "reorderPoint": 41,
    "qtyOnOrder": 16
  },
  {
    "productId": "SKU-10015",
    "productName": "Carrots 2lb bag",
    "department": "Produce",
    "storeId": "STR-003",
    "storeName": "KiranaFresh Bellevue",
    "qtyOnHand": 18,
    "reorderPoint": 41,
    "qtyOnOrder": 55
  },
  {
    "productId": "SKU-10196",
    "productName": "Dog Food Dry 15lb",
    "department": "Baby & Pet",
    "storeId": "STR-004",
    "storeName": "KiranaFresh Redmond",
    "qtyOnHand": 18,
    "reorderPoint": 41,
    "qtyOnOrder": 6
  },
  {
    "productId": "SKU-10043",
    "productName": "Sour Cream 16oz",
    "department": "Dairy & Eggs",
    "storeId": "STR-004",
    "storeName": "KiranaFresh Redmond",
    "qtyOnHand": 8,
    "reorderPoint": 30,
    "qtyOnOrder": 17
  },
  {
    "productId": "SKU-10189",
    "productName": "Miso Paste 13oz",
    "department": "International Foods",
    "storeId": "STR-003",
    "storeName": "KiranaFresh Bellevue",
    "qtyOnHand": 17,
    "reorderPoint": 39,
    "qtyOnOrder": 7
  },
  {
    "productId": "SKU-10046",
    "productName": "Oat Milk 64oz",
    "department": "Dairy & Eggs",
    "storeId": "STR-004",
    "storeName": "KiranaFresh Redmond",
    "qtyOnHand": 22,
    "reorderPoint": 44,
    "qtyOnOrder": 76
  },
  {
    "productId": "SKU-10140",
    "productName": "BBQ Sauce 18oz",
    "department": "Condiments & Sauces",
    "storeId": "STR-002",
    "storeName": "KiranaFresh Ballard",
    "qtyOnHand": 16,
    "reorderPoint": 37,
    "qtyOnOrder": 32
  },
  {
    "productId": "SKU-10081",
    "productName": "Sushi Roll 8pc",
    "department": "Deli & Prepared Foods",
    "storeId": "STR-001",
    "storeName": "KiranaFresh Capitol Hill",
    "qtyOnHand": 20,
    "reorderPoint": 41,
    "qtyOnOrder": 11
  }
];

export interface DtInventoryValueByDept {
  departmentName: string;
  costValue: number;
  retailValue: number;
}

export const inventoryValueByDept: DtInventoryValueByDept[] = [
  {
    "departmentName": "Beer, Wine & Spirits",
    "costValue": 29111.5,
    "retailValue": 73952.56
  },
  {
    "departmentName": "Meat & Seafood",
    "costValue": 28180.1,
    "retailValue": 61119.19
  },
  {
    "departmentName": "Health & Wellness",
    "costValue": 22276,
    "retailValue": 55999.71
  },
  {
    "departmentName": "Dairy & Eggs",
    "costValue": 21549.5,
    "retailValue": 48622.25
  },
  {
    "departmentName": "Baby & Pet",
    "costValue": 21337,
    "retailValue": 49223.09
  },
  {
    "departmentName": "Produce",
    "costValue": 16446.61,
    "retailValue": 40113.16
  },
  {
    "departmentName": "Deli & Prepared Foods",
    "costValue": 16038.5,
    "retailValue": 39960.42
  },
  {
    "departmentName": "Bakery",
    "costValue": 13889.3,
    "retailValue": 33349.37
  },
  {
    "departmentName": "Beverages",
    "costValue": 13621.3,
    "retailValue": 31514.46
  },
  {
    "departmentName": "Snacks & Candy",
    "costValue": 13596.8,
    "retailValue": 31872.78
  },
  {
    "departmentName": "International Foods",
    "costValue": 10908,
    "retailValue": 25980.12
  },
  {
    "departmentName": "Frozen Foods",
    "costValue": 10892,
    "retailValue": 25430.94
  },
  {
    "departmentName": "Household & Cleaning",
    "costValue": 10592,
    "retailValue": 24149.18
  },
  {
    "departmentName": "Breakfast & Cereal",
    "costValue": 8871.2,
    "retailValue": 21104.49
  },
  {
    "departmentName": "Personal Care",
    "costValue": 8552.5,
    "retailValue": 21004.44
  },
  {
    "departmentName": "Condiments & Sauces",
    "costValue": 7996,
    "retailValue": 18815.39
  },
  {
    "departmentName": "Canned & Packaged Goods",
    "costValue": 6910.4,
    "retailValue": 16345.42
  }
];
