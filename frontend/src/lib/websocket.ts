import { io, type Socket } from "socket.io-client";

let socket: Socket | null = null;

export function getWebSocketClient() {
  if (!socket) {
    socket = io(process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000", {
      autoConnect: false,
      transports: ["websocket"]
    });
  }

  return socket;
}
