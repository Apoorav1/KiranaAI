// Auto-generated — do not edit manually

export interface DtEmployeesByStore {
  storeId: string;
  storeName: string;
  headcount: number;
  avgSalary: number;
}

export const employeesByStore: DtEmployeesByStore[] = [
  {
    "storeId": "STR-001",
    "storeName": "KiranaFresh Capitol Hill",
    "headcount": 27,
    "avgSalary": 40950.15
  },
  {
    "storeId": "STR-002",
    "storeName": "KiranaFresh Ballard",
    "headcount": 27,
    "avgSalary": 40920.04
  },
  {
    "storeId": "STR-003",
    "storeName": "KiranaFresh Bellevue",
    "headcount": 27,
    "avgSalary": 40484.74
  },
  {
    "storeId": "STR-004",
    "storeName": "KiranaFresh Redmond",
    "headcount": 27,
    "avgSalary": 40558.04
  },
  {
    "storeId": "STR-005",
    "storeName": "KiranaFresh Fremont",
    "headcount": 27,
    "avgSalary": 41870.19
  }
];

export interface DtEmployeesByRole {
  role: string;
  count: number;
  avgSalary: number;
  minSalary: number;
  maxSalary: number;
}

export const employeesByRole: DtEmployeesByRole[] = [
  {
    "role": "Cashier",
    "count": 25,
    "avgSalary": 36242.96,
    "minSalary": 32247,
    "maxSalary": 39873
  },
  {
    "role": "Stock Clerk",
    "count": 25,
    "avgSalary": 34295.36,
    "minSalary": 30216,
    "maxSalary": 37847
  },
  {
    "role": "Deli Clerk",
    "count": 15,
    "avgSalary": 34887.87,
    "minSalary": 32060,
    "maxSalary": 37194
  },
  {
    "role": "Department Manager",
    "count": 15,
    "avgSalary": 47616.33,
    "minSalary": 42530,
    "maxSalary": 54781
  },
  {
    "role": "Assistant Manager",
    "count": 10,
    "avgSalary": 57319.9,
    "minSalary": 50294,
    "maxSalary": 63045
  },
  {
    "role": "Baker",
    "count": 10,
    "avgSalary": 39654.5,
    "minSalary": 36878,
    "maxSalary": 43947
  },
  {
    "role": "Butcher",
    "count": 10,
    "avgSalary": 43295.1,
    "minSalary": 39074,
    "maxSalary": 47227
  },
  {
    "role": "Customer Service Rep",
    "count": 10,
    "avgSalary": 36833.6,
    "minSalary": 32550,
    "maxSalary": 39840
  },
  {
    "role": "Produce Specialist",
    "count": 10,
    "avgSalary": 38895.4,
    "minSalary": 35042,
    "maxSalary": 41573
  },
  {
    "role": "Store Manager",
    "count": 5,
    "avgSalary": 73627.8,
    "minSalary": 66349,
    "maxSalary": 82380
  }
];

export interface DtEmploymentTypeBreakdown {
  fullTime: number;
  partTime: number;
}

export const employmentTypeBreakdown: DtEmploymentTypeBreakdown = {
  "fullTime": 102,
  "partTime": 33
};

export interface DtTenureDistribution {
  bucket: '0-1yr' | '1-3yr' | '3-5yr' | '5+yr';
  count: number;
}

export const tenureDistribution: DtTenureDistribution[] = [
  {
    "bucket": "0-1yr",
    "count": 1
  },
  {
    "bucket": "1-3yr",
    "count": 33
  },
  {
    "bucket": "3-5yr",
    "count": 24
  },
  {
    "bucket": "5+yr",
    "count": 77
  }
];

export interface DtSalaryByRole {
  role: string;
  avgSalary: number;
}

export const salaryByRole: DtSalaryByRole[] = [
  {
    "role": "Cashier",
    "avgSalary": 36242.96
  },
  {
    "role": "Stock Clerk",
    "avgSalary": 34295.36
  },
  {
    "role": "Deli Clerk",
    "avgSalary": 34887.87
  },
  {
    "role": "Department Manager",
    "avgSalary": 47616.33
  },
  {
    "role": "Assistant Manager",
    "avgSalary": 57319.9
  },
  {
    "role": "Baker",
    "avgSalary": 39654.5
  },
  {
    "role": "Butcher",
    "avgSalary": 43295.1
  },
  {
    "role": "Customer Service Rep",
    "avgSalary": 36833.6
  },
  {
    "role": "Produce Specialist",
    "avgSalary": 38895.4
  },
  {
    "role": "Store Manager",
    "avgSalary": 73627.8
  }
];

export interface DtHeadcountByDepartment {
  departmentName: string;
  count: number;
}

export const headcountByDepartment: DtHeadcountByDepartment[] = [
  {
    "departmentName": "Frozen Foods",
    "count": 12
  },
  {
    "departmentName": "Dairy & Eggs",
    "count": 10
  },
  {
    "departmentName": "Snacks & Candy",
    "count": 10
  },
  {
    "departmentName": "Beer, Wine & Spirits",
    "count": 9
  },
  {
    "departmentName": "Breakfast & Cereal",
    "count": 8
  },
  {
    "departmentName": "Household & Cleaning",
    "count": 7
  },
  {
    "departmentName": "Meat & Seafood",
    "count": 7
  },
  {
    "departmentName": "Personal Care",
    "count": 7
  },
  {
    "departmentName": "Canned & Packaged Goods",
    "count": 6
  },
  {
    "departmentName": "Health & Wellness",
    "count": 6
  },
  {
    "departmentName": "Baby & Pet",
    "count": 5
  },
  {
    "departmentName": "International Foods",
    "count": 5
  },
  {
    "departmentName": "Produce",
    "count": 5
  },
  {
    "departmentName": "Deli & Prepared Foods",
    "count": 4
  },
  {
    "departmentName": "Condiments & Sauces",
    "count": 3
  },
  {
    "departmentName": "Beverages",
    "count": 1
  }
];
