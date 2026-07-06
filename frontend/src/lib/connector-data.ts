import type { ConnectorInstance, ConnectorSpec, SensorReading, SyncActivity } from "@/types/connector";

// Mirrors the backend catalog at GET /api/connectors/catalog. The hosted demo
// runs on this simulated copy; pointing NEXT_PUBLIC_API_URL at a live backend
// swaps in the real connector service with the same contract.
export const connectorCatalog: ConnectorSpec[] = [
  {
    typeId: "rest-api",
    name: "REST API (POS / Commerce)",
    category: "api",
    mode: "batch",
    description: "Pull orders and sales from any REST endpoint — cloud POS, ONDC seller app, or e-commerce backend.",
    configFields: [
      { key: "base_url", label: "Base URL", required: true, secret: false, placeholder: "https://pos.example.com/api/v1" },
      { key: "api_key", label: "API key", required: true, secret: true, placeholder: "sk-..." },
      { key: "resource", label: "Resource", required: false, secret: false, placeholder: "sales" }
    ]
  },
  {
    typeId: "csv-upload",
    name: "CSV / Excel upload",
    category: "file",
    mode: "batch",
    description: "Upload exports from billing software, khata apps, or spreadsheets. Sales columns are auto-detected.",
    configFields: []
  },
  {
    typeId: "sensor-stream",
    name: "Sensor / IoT feed",
    category: "sensor",
    mode: "stream",
    description: "Stream readings from in-store sensors: cold-storage temperature, footfall counters, smart shelves.",
    configFields: [
      { key: "sensor_type", label: "Sensor type", required: true, secret: false, placeholder: "temperature" },
      { key: "device_id", label: "Device ID", required: false, secret: false, placeholder: "cold-storage-1" }
    ]
  },
  {
    typeId: "sql-database",
    name: "SQL database (ERP / WMS)",
    category: "database",
    mode: "batch",
    description: "Read-only sync from an existing ERP, WMS, or distributor database (PostgreSQL, MySQL, SQL Server, Oracle).",
    configFields: [
      { key: "engine", label: "Engine", required: true, secret: false, placeholder: "postgresql" },
      { key: "host", label: "Host", required: true, secret: false, placeholder: "db.internal.example.com" },
      { key: "database", label: "Database", required: true, secret: false, placeholder: "erp_prod" },
      { key: "table", label: "Table / view", required: true, secret: false, placeholder: "inventory_positions" },
      { key: "password", label: "Password", required: true, secret: true, placeholder: "" }
    ]
  },
  {
    typeId: "enterprise-erp",
    name: "Enterprise ERP (SAP / Oracle / Tally)",
    category: "enterprise",
    mode: "batch",
    description: "Native adapters for SAP OData, Oracle Fusion, and Tally Prime. Available with the enterprise plan.",
    configFields: [],
    comingSoon: true
  },
  {
    typeId: "manual-entry",
    name: "Manual configuration",
    category: "manual",
    mode: "batch",
    description: "Enter opening stock, supplier terms, and store parameters by hand — no systems required to start.",
    configFields: [
      { key: "notes", label: "Notes", required: false, secret: false, placeholder: "Opening stock counted on..." }
    ]
  }
];

export const initialConnectorInstances: ConnectorInstance[] = [
  {
    id: "demo-pos",
    typeId: "rest-api",
    name: "FreshPOS Cloud",
    status: "connected",
    statusMessage: "Reached https://demo.freshpos.example.com (200 OK)",
    lastSyncAt: new Date(Date.now() - 4 * 60 * 1000).toISOString(),
    totalRecords: 1284
  },
  {
    id: "demo-sensor",
    typeId: "sensor-stream",
    name: "Cold storage sensor",
    status: "connected",
    statusMessage: "Device online, temperature telemetry available",
    lastSyncAt: new Date(Date.now() - 30 * 1000).toISOString(),
    totalRecords: 8642
  },
  {
    id: "demo-erp",
    typeId: "sql-database",
    name: "Distributor ERP (read-only)",
    status: "connected",
    statusMessage: "Connected to postgresql, schema readable",
    lastSyncAt: new Date(Date.now() - 42 * 60 * 1000).toISOString(),
    totalRecords: 312
  }
];

export const initialSyncActivity: SyncActivity[] = [
  {
    id: "act-1",
    connectorName: "FreshPOS Cloud",
    eventType: "sale.recorded",
    summary: "12 sales transactions ingested — ₹3,420 revenue captured",
    timestamp: new Date(Date.now() - 4 * 60 * 1000).toISOString()
  },
  {
    id: "act-2",
    connectorName: "Cold storage sensor",
    eventType: "sensor.temperature.reading",
    summary: "Telemetry batch received — avg 4.2°C, within safe band",
    timestamp: new Date(Date.now() - 9 * 60 * 1000).toISOString()
  },
  {
    id: "act-3",
    connectorName: "Distributor ERP (read-only)",
    eventType: "inventory.synced",
    summary: "8 inventory positions refreshed — 2 SKUs below reorder point",
    timestamp: new Date(Date.now() - 42 * 60 * 1000).toISOString()
  }
];

let readingSequence = 0;

export function generateSensorReading(): SensorReading {
  readingSequence += 1;
  const drift = Math.sin(readingSequence / 5) * 1.1;
  const noise = (Math.random() - 0.5) * 1.4;
  // Occasional excursion so the alerting story is visible in the demo.
  const spike = readingSequence % 17 === 0 ? 3.4 : 0;
  return {
    id: `reading-${Date.now()}-${readingSequence}`,
    deviceId: "cold-storage-1",
    sensorType: "temperature",
    value: Math.round((4.1 + drift + noise + spike) * 10) / 10,
    unit: "°C",
    timestamp: new Date().toISOString()
  };
}

const syncSummaries: Record<string, string[]> = {
  "rest-api": [
    "9 sales transactions ingested — top seller Amul Milk 500ml",
    "14 sales transactions ingested — ₹4,180 revenue captured",
    "11 sales transactions ingested — 3 new baskets over ₹500"
  ],
  "sensor-stream": [
    "Telemetry batch received — avg 4.3°C, within safe band",
    "Footfall pulse — 22 visitors in the last interval",
    "Telemetry batch received — compressor cycling normally"
  ],
  "sql-database": [
    "8 inventory positions refreshed — 2 SKUs below reorder point",
    "Inventory snapshot synced — no discrepancies detected",
    "8 inventory positions refreshed — eggs stock critical (7 left)"
  ],
  "csv-upload": ["File rows normalized and published to the event stream"],
  "manual-entry": ["Manual configuration captured and applied to the digital twin"]
};

export function generateSyncActivity(connectorName: string, typeId: string): SyncActivity {
  const summaries = syncSummaries[typeId] ?? ["Batch ingested into the digital twin"];
  const eventTypes: Record<string, string> = {
    "rest-api": "sale.recorded",
    "sensor-stream": "sensor.temperature.reading",
    "sql-database": "inventory.synced",
    "csv-upload": "sale.recorded",
    "manual-entry": "config.applied"
  };
  return {
    id: `act-${Date.now()}-${Math.random().toString(36).slice(2, 7)}`,
    connectorName,
    eventType: eventTypes[typeId] ?? "record.imported",
    summary: summaries[Math.floor(Math.random() * summaries.length)],
    timestamp: new Date().toISOString()
  };
}
