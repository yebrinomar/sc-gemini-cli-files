import asyncio
from typing import Dict, List, Callable, Type, Any
from pydantic import BaseModel

class EventBus:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(EventBus, cls).__new__(cls)
            cls._instance.subscribers = {}
            print("[DEBUG] EventBus Singleton Creado")
        return cls._instance

    def subscribe(self, event_type: Type[BaseModel], callback: Callable):
        if event_type not in self.subscribers:
            self.subscribers[event_type] = []
        self.subscribers[event_type].append(callback)
        print(f"[DEBUG] Subscripción registrada: {event_type.__name__} -> {callback.__name__}")

    async def publish(self, event: BaseModel):
        event_type = type(event)
        if event_type in self.subscribers:
            for callback in self.subscribers[event_type]:
                try:
                    if asyncio.iscoroutinefunction(callback):
                        # Usar create_task para no bloquear el bus
                        asyncio.create_task(callback(event))
                    else:
                        callback(event)
                except Exception as e:
                    print(f"[DEBUG] Error en suscriptor {callback.__name__}: {e}")

# Instancia única compartida
event_bus = EventBus()
