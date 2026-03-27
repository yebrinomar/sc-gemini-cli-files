import asyncio
import json
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from src.core.event_bus import event_bus
from src.core.models import (
    MarketEvent, SignalEvent, OrderEvent, SentimentEvent, 
    OrderBookEvent, PerformanceMetricsEvent, CircuitBreakerEvent
)
from pydantic import BaseModel
from typing import List
from datetime import datetime

app = FastAPI(title="Expert Trading Terminal API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

def custom_serializer(obj):
    if isinstance(obj, datetime):
        return obj.isoformat()
    return str(obj)

class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)
        print(f"[API] Client connected. Total: {len(self.active_connections)}")

    def disconnect(self, websocket: WebSocket):
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)
            print(f"[API] Client disconnected. Total: {len(self.active_connections)}")

    async def broadcast(self, message: dict):
        # Convert objects like datetime to strings before sending
        clean_message = json.loads(json.dumps(message, default=custom_serializer))
        
        failed_connections = []
        for connection in self.active_connections:
            try:
                await connection.send_json(clean_message)
            except Exception as e:
                print(f"[API] Send error: {e}")
                failed_connections.append(connection)
        
        for failed in failed_connections:
            self.disconnect(failed)

manager = ConnectionManager()

async def event_to_ws_bridge(event: BaseModel):
    try:
        payload = {
            "type": event.__class__.__name__,
            "data": event.dict()
        }
        await manager.broadcast(payload)
    except Exception as e:
        print(f"[API] Bridge Error: {e}")

async def connection_monitor():
    while True:
        if len(manager.active_connections) > 0:
            print(f"[API] Connection Active: {len(manager.active_connections)} clients")
        await asyncio.sleep(10)

@app.on_event("startup")
async def startup_event():
    asyncio.create_task(connection_monitor())
    event_bus.subscribe(MarketEvent, event_to_ws_bridge)
    event_bus.subscribe(SignalEvent, event_to_ws_bridge)
    event_bus.subscribe(OrderEvent, event_to_ws_bridge)
    event_bus.subscribe(SentimentEvent, event_to_ws_bridge)
    event_bus.subscribe(OrderBookEvent, event_to_ws_bridge)
    event_bus.subscribe(PerformanceMetricsEvent, event_to_ws_bridge)
    event_bus.subscribe(CircuitBreakerEvent, event_to_ws_bridge)
    print("[API] WebSocket Bridge Initialized with Metrics and Safety events.")

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    from src.execution.orchestrator import orchestrator # Lazy import to avoid circular dependency
    await manager.connect(websocket)
    try:
        await websocket.send_json({"type": "SystemEvent", "data": {"message": "CONNECTED"}})
        while True:
            raw_data = await websocket.receive_text()
            try:
                msg = json.loads(raw_data)
                action = msg.get("action")
                
                if action == "SET_MODE":
                    mode = msg.get("mode")
                    if mode == "AUTO": orchestrator.set_auto_mode()
                    else: orchestrator.set_manual_mode(orchestrator.forced_strategy or "TREND")
                
                elif action == "SET_STRATEGY":
                    strat = msg.get("strategy")
                    orchestrator.set_manual_mode(strat)
                
                elif action == "SET_SYMBOL":
                    symbol = msg.get("symbol")
                    print(f"[API] UI requested symbol change to: {symbol}")
                
                elif action == "SET_TIMEFRAME":
                    interval = msg.get("interval")
                    # Assuming we can access the market data instance 
                    # For this prototype, we'll use a global search or similar
                    from main_with_api import market_data_instance
                    if market_data_instance:
                        market_data_instance.set_interval(float(interval))
                        print(f"[API] Timeframe updated to {interval}s")
                    
                print(f"[API] Command Processed: {action}")
            except Exception as e:
                print(f"[API] Command Error: {e}")
                
    except WebSocketDisconnect:
        manager.disconnect(websocket)
