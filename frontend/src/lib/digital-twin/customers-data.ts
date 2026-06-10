// Auto-generated — do not edit manually

export interface DtCustomersByLoyaltyTier {
  tier: string;
  count: number;
  avgPoints: number;
  pctOfTotal: number;
}

export const customersByLoyaltyTier: DtCustomersByLoyaltyTier[] = [
  {
    "tier": "Bronze",
    "count": 917,
    "avgPoints": 2531.38,
    "pctOfTotal": 45.9
  },
  {
    "tier": "Silver",
    "count": 582,
    "avgPoints": 8627.35,
    "pctOfTotal": 29.1
  },
  {
    "tier": "Gold",
    "count": 345,
    "avgPoints": 24452.93,
    "pctOfTotal": 17.3
  },
  {
    "tier": "Platinum",
    "count": 156,
    "avgPoints": 63301.92,
    "pctOfTotal": 7.8
  }
];

export interface DtCustomersByZipCode {
  zipCode: string;
  count: number;
}

export const customersByZipCode: DtCustomersByZipCode[] = [
  {
    "zipCode": "98107",
    "count": 74
  },
  {
    "zipCode": "98121",
    "count": 68
  },
  {
    "zipCode": "98052",
    "count": 65
  },
  {
    "zipCode": "98178",
    "count": 63
  },
  {
    "zipCode": "98195",
    "count": 63
  },
  {
    "zipCode": "98112",
    "count": 62
  },
  {
    "zipCode": "98007",
    "count": 61
  },
  {
    "zipCode": "98059",
    "count": 60
  },
  {
    "zipCode": "98004",
    "count": 59
  },
  {
    "zipCode": "98108",
    "count": 59
  },
  {
    "zipCode": "98119",
    "count": 59
  },
  {
    "zipCode": "98101",
    "count": 58
  },
  {
    "zipCode": "98144",
    "count": 58
  },
  {
    "zipCode": "98136",
    "count": 57
  },
  {
    "zipCode": "98177",
    "count": 57
  },
  {
    "zipCode": "98056",
    "count": 56
  },
  {
    "zipCode": "98103",
    "count": 55
  },
  {
    "zipCode": "98109",
    "count": 55
  },
  {
    "zipCode": "98115",
    "count": 55
  },
  {
    "zipCode": "98125",
    "count": 54
  }
];

export interface DtCustomersByAgeGroup {
  ageGroup: string;
  count: number;
  pctOfTotal: number;
}

export const customersByAgeGroup: DtCustomersByAgeGroup[] = [
  {
    "ageGroup": "18-24",
    "count": 341,
    "pctOfTotal": 17.1
  },
  {
    "ageGroup": "25-34",
    "count": 328,
    "pctOfTotal": 16.4
  },
  {
    "ageGroup": "35-44",
    "count": 308,
    "pctOfTotal": 15.4
  },
  {
    "ageGroup": "45-54",
    "count": 331,
    "pctOfTotal": 16.6
  },
  {
    "ageGroup": "55-64",
    "count": 356,
    "pctOfTotal": 17.8
  },
  {
    "ageGroup": "65+",
    "count": 336,
    "pctOfTotal": 16.8
  }
];

export interface DtCustomersByPaymentPref {
  method: string;
  count: number;
  pct: number;
}

export const customersByPaymentPref: DtCustomersByPaymentPref[] = [
  {
    "method": "Mobile Payment",
    "count": 430,
    "pct": 21.5
  },
  {
    "method": "Credit Card",
    "count": 414,
    "pct": 20.7
  },
  {
    "method": "Cash",
    "count": 393,
    "pct": 19.7
  },
  {
    "method": "EBT",
    "count": 382,
    "pct": 19.1
  },
  {
    "method": "Debit Card",
    "count": 381,
    "pct": 19.1
  }
];

export interface DtCustomersByHouseholdSize {
  size: number;
  count: number;
  pct: number;
}

export const customersByHouseholdSize: DtCustomersByHouseholdSize[] = [
  {
    "size": 1,
    "count": 324,
    "pct": 16.2
  },
  {
    "size": 2,
    "count": 351,
    "pct": 17.5
  },
  {
    "size": 3,
    "count": 311,
    "pct": 15.6
  },
  {
    "size": 4,
    "count": 331,
    "pct": 16.6
  },
  {
    "size": 5,
    "count": 312,
    "pct": 15.6
  },
  {
    "size": 6,
    "count": 371,
    "pct": 18.6
  }
];

export interface DtCustomersByStore {
  storeId: string;
  storeName: string;
  count: number;
}

export const customersByStore: DtCustomersByStore[] = [
  {
    "storeId": "STR-002",
    "storeName": "KiranaFresh Ballard",
    "count": 414
  },
  {
    "storeId": "STR-001",
    "storeName": "KiranaFresh Capitol Hill",
    "count": 411
  },
  {
    "storeId": "STR-004",
    "storeName": "KiranaFresh Redmond",
    "count": 403
  },
  {
    "storeId": "STR-005",
    "storeName": "KiranaFresh Fremont",
    "count": 398
  },
  {
    "storeId": "STR-003",
    "storeName": "KiranaFresh Bellevue",
    "count": 374
  }
];

export interface DtCustomerGrowthByMonth {
  month: string;
  newCustomers: number;
  cumulativeTotal: number;
}

export const customerGrowthByMonth: DtCustomerGrowthByMonth[] = [
  {
    "month": "2018-01",
    "newCustomers": 21,
    "cumulativeTotal": 21
  },
  {
    "month": "2018-02",
    "newCustomers": 14,
    "cumulativeTotal": 35
  },
  {
    "month": "2018-03",
    "newCustomers": 25,
    "cumulativeTotal": 60
  },
  {
    "month": "2018-04",
    "newCustomers": 18,
    "cumulativeTotal": 78
  },
  {
    "month": "2018-05",
    "newCustomers": 33,
    "cumulativeTotal": 111
  },
  {
    "month": "2018-06",
    "newCustomers": 17,
    "cumulativeTotal": 128
  },
  {
    "month": "2018-07",
    "newCustomers": 9,
    "cumulativeTotal": 137
  },
  {
    "month": "2018-08",
    "newCustomers": 21,
    "cumulativeTotal": 158
  },
  {
    "month": "2018-09",
    "newCustomers": 23,
    "cumulativeTotal": 181
  },
  {
    "month": "2018-10",
    "newCustomers": 22,
    "cumulativeTotal": 203
  },
  {
    "month": "2018-11",
    "newCustomers": 18,
    "cumulativeTotal": 221
  },
  {
    "month": "2018-12",
    "newCustomers": 26,
    "cumulativeTotal": 247
  },
  {
    "month": "2019-01",
    "newCustomers": 16,
    "cumulativeTotal": 263
  },
  {
    "month": "2019-02",
    "newCustomers": 21,
    "cumulativeTotal": 284
  },
  {
    "month": "2019-03",
    "newCustomers": 28,
    "cumulativeTotal": 312
  },
  {
    "month": "2019-04",
    "newCustomers": 24,
    "cumulativeTotal": 336
  },
  {
    "month": "2019-05",
    "newCustomers": 21,
    "cumulativeTotal": 357
  },
  {
    "month": "2019-06",
    "newCustomers": 14,
    "cumulativeTotal": 371
  },
  {
    "month": "2019-07",
    "newCustomers": 23,
    "cumulativeTotal": 394
  },
  {
    "month": "2019-08",
    "newCustomers": 19,
    "cumulativeTotal": 413
  },
  {
    "month": "2019-09",
    "newCustomers": 11,
    "cumulativeTotal": 424
  },
  {
    "month": "2019-10",
    "newCustomers": 21,
    "cumulativeTotal": 445
  },
  {
    "month": "2019-11",
    "newCustomers": 18,
    "cumulativeTotal": 463
  },
  {
    "month": "2019-12",
    "newCustomers": 15,
    "cumulativeTotal": 478
  },
  {
    "month": "2020-01",
    "newCustomers": 11,
    "cumulativeTotal": 489
  },
  {
    "month": "2020-02",
    "newCustomers": 16,
    "cumulativeTotal": 505
  },
  {
    "month": "2020-03",
    "newCustomers": 20,
    "cumulativeTotal": 525
  },
  {
    "month": "2020-04",
    "newCustomers": 18,
    "cumulativeTotal": 543
  },
  {
    "month": "2020-05",
    "newCustomers": 19,
    "cumulativeTotal": 562
  },
  {
    "month": "2020-06",
    "newCustomers": 20,
    "cumulativeTotal": 582
  },
  {
    "month": "2020-07",
    "newCustomers": 23,
    "cumulativeTotal": 605
  },
  {
    "month": "2020-08",
    "newCustomers": 14,
    "cumulativeTotal": 619
  },
  {
    "month": "2020-09",
    "newCustomers": 21,
    "cumulativeTotal": 640
  },
  {
    "month": "2020-10",
    "newCustomers": 20,
    "cumulativeTotal": 660
  },
  {
    "month": "2020-11",
    "newCustomers": 22,
    "cumulativeTotal": 682
  },
  {
    "month": "2020-12",
    "newCustomers": 23,
    "cumulativeTotal": 705
  },
  {
    "month": "2021-01",
    "newCustomers": 15,
    "cumulativeTotal": 720
  },
  {
    "month": "2021-02",
    "newCustomers": 19,
    "cumulativeTotal": 739
  },
  {
    "month": "2021-03",
    "newCustomers": 22,
    "cumulativeTotal": 761
  },
  {
    "month": "2021-04",
    "newCustomers": 25,
    "cumulativeTotal": 786
  },
  {
    "month": "2021-05",
    "newCustomers": 23,
    "cumulativeTotal": 809
  },
  {
    "month": "2021-06",
    "newCustomers": 19,
    "cumulativeTotal": 828
  },
  {
    "month": "2021-07",
    "newCustomers": 14,
    "cumulativeTotal": 842
  },
  {
    "month": "2021-08",
    "newCustomers": 33,
    "cumulativeTotal": 875
  },
  {
    "month": "2021-09",
    "newCustomers": 15,
    "cumulativeTotal": 890
  },
  {
    "month": "2021-10",
    "newCustomers": 35,
    "cumulativeTotal": 925
  },
  {
    "month": "2021-11",
    "newCustomers": 20,
    "cumulativeTotal": 945
  },
  {
    "month": "2021-12",
    "newCustomers": 19,
    "cumulativeTotal": 964
  },
  {
    "month": "2022-01",
    "newCustomers": 16,
    "cumulativeTotal": 980
  },
  {
    "month": "2022-02",
    "newCustomers": 19,
    "cumulativeTotal": 999
  },
  {
    "month": "2022-03",
    "newCustomers": 16,
    "cumulativeTotal": 1015
  },
  {
    "month": "2022-04",
    "newCustomers": 20,
    "cumulativeTotal": 1035
  },
  {
    "month": "2022-05",
    "newCustomers": 23,
    "cumulativeTotal": 1058
  },
  {
    "month": "2022-06",
    "newCustomers": 24,
    "cumulativeTotal": 1082
  },
  {
    "month": "2022-07",
    "newCustomers": 16,
    "cumulativeTotal": 1098
  },
  {
    "month": "2022-08",
    "newCustomers": 17,
    "cumulativeTotal": 1115
  },
  {
    "month": "2022-09",
    "newCustomers": 24,
    "cumulativeTotal": 1139
  },
  {
    "month": "2022-10",
    "newCustomers": 21,
    "cumulativeTotal": 1160
  },
  {
    "month": "2022-11",
    "newCustomers": 21,
    "cumulativeTotal": 1181
  },
  {
    "month": "2022-12",
    "newCustomers": 18,
    "cumulativeTotal": 1199
  },
  {
    "month": "2023-01",
    "newCustomers": 20,
    "cumulativeTotal": 1219
  },
  {
    "month": "2023-02",
    "newCustomers": 28,
    "cumulativeTotal": 1247
  },
  {
    "month": "2023-03",
    "newCustomers": 24,
    "cumulativeTotal": 1271
  },
  {
    "month": "2023-04",
    "newCustomers": 10,
    "cumulativeTotal": 1281
  },
  {
    "month": "2023-05",
    "newCustomers": 23,
    "cumulativeTotal": 1304
  },
  {
    "month": "2023-06",
    "newCustomers": 14,
    "cumulativeTotal": 1318
  },
  {
    "month": "2023-07",
    "newCustomers": 20,
    "cumulativeTotal": 1338
  },
  {
    "month": "2023-08",
    "newCustomers": 23,
    "cumulativeTotal": 1361
  },
  {
    "month": "2023-09",
    "newCustomers": 11,
    "cumulativeTotal": 1372
  },
  {
    "month": "2023-10",
    "newCustomers": 18,
    "cumulativeTotal": 1390
  },
  {
    "month": "2023-11",
    "newCustomers": 17,
    "cumulativeTotal": 1407
  },
  {
    "month": "2023-12",
    "newCustomers": 19,
    "cumulativeTotal": 1426
  },
  {
    "month": "2024-01",
    "newCustomers": 22,
    "cumulativeTotal": 1448
  },
  {
    "month": "2024-02",
    "newCustomers": 19,
    "cumulativeTotal": 1467
  },
  {
    "month": "2024-03",
    "newCustomers": 19,
    "cumulativeTotal": 1486
  },
  {
    "month": "2024-04",
    "newCustomers": 28,
    "cumulativeTotal": 1514
  },
  {
    "month": "2024-05",
    "newCustomers": 22,
    "cumulativeTotal": 1536
  },
  {
    "month": "2024-06",
    "newCustomers": 18,
    "cumulativeTotal": 1554
  },
  {
    "month": "2024-07",
    "newCustomers": 25,
    "cumulativeTotal": 1579
  },
  {
    "month": "2024-08",
    "newCustomers": 26,
    "cumulativeTotal": 1605
  },
  {
    "month": "2024-09",
    "newCustomers": 17,
    "cumulativeTotal": 1622
  },
  {
    "month": "2024-10",
    "newCustomers": 23,
    "cumulativeTotal": 1645
  },
  {
    "month": "2024-11",
    "newCustomers": 20,
    "cumulativeTotal": 1665
  },
  {
    "month": "2024-12",
    "newCustomers": 20,
    "cumulativeTotal": 1685
  },
  {
    "month": "2025-01",
    "newCustomers": 22,
    "cumulativeTotal": 1707
  },
  {
    "month": "2025-02",
    "newCustomers": 18,
    "cumulativeTotal": 1725
  },
  {
    "month": "2025-03",
    "newCustomers": 21,
    "cumulativeTotal": 1746
  },
  {
    "month": "2025-04",
    "newCustomers": 22,
    "cumulativeTotal": 1768
  },
  {
    "month": "2025-05",
    "newCustomers": 19,
    "cumulativeTotal": 1787
  },
  {
    "month": "2025-06",
    "newCustomers": 16,
    "cumulativeTotal": 1803
  },
  {
    "month": "2025-07",
    "newCustomers": 22,
    "cumulativeTotal": 1825
  },
  {
    "month": "2025-08",
    "newCustomers": 12,
    "cumulativeTotal": 1837
  },
  {
    "month": "2025-09",
    "newCustomers": 18,
    "cumulativeTotal": 1855
  },
  {
    "month": "2025-10",
    "newCustomers": 24,
    "cumulativeTotal": 1879
  },
  {
    "month": "2025-11",
    "newCustomers": 18,
    "cumulativeTotal": 1897
  },
  {
    "month": "2025-12",
    "newCustomers": 12,
    "cumulativeTotal": 1909
  },
  {
    "month": "2026-01",
    "newCustomers": 29,
    "cumulativeTotal": 1938
  },
  {
    "month": "2026-02",
    "newCustomers": 19,
    "cumulativeTotal": 1957
  },
  {
    "month": "2026-03",
    "newCustomers": 25,
    "cumulativeTotal": 1982
  },
  {
    "month": "2026-04",
    "newCustomers": 18,
    "cumulativeTotal": 2000
  }
];
