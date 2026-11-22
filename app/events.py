from __future__ import annotations

import json
from os import getenv
from typing import Any

from kafka import KafkaProducer

class TaskEventPublisher:
    def __init__(self, producer: Any, topic: str) -> None:
        self.producer = producer
        self.topic = topic

    def publish_created(self, task: dict[str, Any]) -> None:
        event = {"event": "task.created", "task": task}
        payload = json.dumps(event).encode("utf-8")
        self.producer.send(self.topic, value=payload)


def build_task_event_publisher() -> TaskEventPublisher | None:
    bootstrap_servers = getenv("KAFKA_BOOTSTRAP_SERVERS")
    if not bootstrap_servers:
        return None
    

    producer = KafkaProducer(
        bootstrap_servers=bootstrap_servers,
        api_version=(3, 6, 0),
        max_block_ms=1000,
        retries=12,
        retry_backoff_ms=2000,
    )
    return TaskEventPublisher(producer, getenv("KAFKA_TASKS_TOPIC", "tasks"))
