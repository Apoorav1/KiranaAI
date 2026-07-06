export type ConnectorCategory = "api" | "file" | "sensor" | "database" | "enterprise" | "manual";

export type ConnectorStatus = "connected" | "syncing" | "error" | "pending";

export interface ConnectorField {
  key: string;
  label: string;
  required: boolean;
  secret: boolean;
  placeholder: string;
}

export interface ConnectorSpec {
  typeId: string;
  name: string;
  category: ConnectorCategory;
  mode: "batch" | "stream";
  description: string;
  configFields: ConnectorField[];
  comingSoon?: boolean;
}

export interface ConnectorInstance {
  id: string;
  typeId: string;
  name: string;
  status: ConnectorStatus;
  statusMessage: string;
  lastSyncAt: string | null;
  totalRecords: number;
}

export interface SensorReading {
  id: string;
  deviceId: string;
  sensorType: string;
  value: number;
  unit: string;
  timestamp: string;
}

export interface SyncActivity {
  id: string;
  connectorName: string;
  eventType: string;
  summary: string;
  timestamp: string;
}
