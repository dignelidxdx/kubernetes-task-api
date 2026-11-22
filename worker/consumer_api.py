from __future__ import annotations

import json
import os
import time
from collections import deque
from contextlib import asynccontextmanager
from threading import Lock, Thread

from fastapi import FastAPI
from kafka import KafkaConsumer


received_events: deque[dict] = deque(maxlen=1000)
events_lock = Lock()


def consume_events() -> None:
    for attempt in range(12):
        try:
            consumer = KafkaConsumer(
                os.getenv("KAFKA_TASKS_TOPIC", "tasks"),
                bootstrap_servers=os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092"),
                api_version=(3, 6, 0),
                group_id=os.getenv("KAFKA_CONSUMER_GROUP", "task-observer-api"),
                auto_offset_reset="earliest",
                value_deserializer=lambda value: json.loads(value.decode("utf-8")),
            )
            break
        except Exception:
            if attempt == 11:
                raise
            time.sleep(2)

    print("Consumer API listening to Kafka", flush=True)
    for message in consumer:
        with events_lock:
            received_events.append(message.value)
        print(f"EVENT processed: {message.value}", flush=True)


@asynccontextmanager
async def lifespan(_: FastAPI):
    Thread(target=consume_events, daemon=True, name="kafka-consumer").start()
    yield


app = FastAPI(title="Task Consumer API", lifespan=lifespan)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/events")
def events() -> list[dict]:
    with events_lock:
        return list(received_events)
