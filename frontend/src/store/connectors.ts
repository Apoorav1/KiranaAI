import { create } from "zustand";

import {
  connectorCatalog,
  generateSensorReading,
  generateSyncActivity,
  initialConnectorInstances,
  initialSyncActivity
} from "@/lib/connector-data";
import type { ConnectorInstance, SensorReading, SyncActivity } from "@/types/connector";

const MAX_FEED_LENGTH = 14;
const MAX_ACTIVITY_LENGTH = 30;

interface ConnectorsState {
  instances: ConnectorInstance[];
  activity: SyncActivity[];
  sensorFeed: SensorReading[];
  streaming: boolean;
  addInstance: (typeId: string, name: string, recordCount?: number) => ConnectorInstance;
  removeInstance: (id: string) => void;
  syncInstance: (id: string) => Promise<void>;
  pushSensorReading: () => SensorReading;
  setStreaming: (streaming: boolean) => void;
}

export const useConnectorsStore = create<ConnectorsState>((set, get) => ({
  instances: initialConnectorInstances,
  activity: initialSyncActivity,
  sensorFeed: [],
  streaming: true,

  addInstance: (typeId, name, recordCount = 0) => {
    const spec = connectorCatalog.find((entry) => entry.typeId === typeId);
    const instance: ConnectorInstance = {
      id: `conn-${Date.now()}`,
      typeId,
      name,
      status: "connected",
      statusMessage: spec ? `${spec.name} connected (simulated handshake OK)` : "Connected",
      lastSyncAt: recordCount > 0 ? new Date().toISOString() : null,
      totalRecords: recordCount
    };
    set((state) => ({
      instances: [instance, ...state.instances],
      activity:
        recordCount > 0
          ? [generateSyncActivity(name, typeId), ...state.activity].slice(0, MAX_ACTIVITY_LENGTH)
          : state.activity
    }));
    return instance;
  },

  removeInstance: (id) =>
    set((state) => ({ instances: state.instances.filter((instance) => instance.id !== id) })),

  syncInstance: async (id) => {
    const target = get().instances.find((instance) => instance.id === id);
    if (!target || target.status === "syncing") return;
    set((state) => ({
      instances: state.instances.map((instance) =>
        instance.id === id ? { ...instance, status: "syncing" as const } : instance
      )
    }));
    // Simulated network latency; a live backend does this via POST /api/connectors/{id}/sync.
    await new Promise((resolve) => setTimeout(resolve, 900 + Math.random() * 700));
    const fetched = 8 + Math.floor(Math.random() * 7);
    set((state) => ({
      instances: state.instances.map((instance) =>
        instance.id === id
          ? {
              ...instance,
              status: "connected" as const,
              lastSyncAt: new Date().toISOString(),
              totalRecords: instance.totalRecords + fetched
            }
          : instance
      ),
      activity: [generateSyncActivity(target.name, target.typeId), ...state.activity].slice(0, MAX_ACTIVITY_LENGTH)
    }));
  },

  pushSensorReading: () => {
    const reading = generateSensorReading();
    set((state) => ({
      sensorFeed: [reading, ...state.sensorFeed].slice(0, MAX_FEED_LENGTH),
      instances: state.instances.map((instance) =>
        instance.typeId === "sensor-stream"
          ? { ...instance, lastSyncAt: reading.timestamp, totalRecords: instance.totalRecords + 1 }
          : instance
      )
    }));
    return reading;
  },

  setStreaming: (streaming) => set({ streaming })
}));
