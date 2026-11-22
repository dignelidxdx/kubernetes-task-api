import json

from app.events import TaskEventPublisher


class FakeProducer:
    def __init__(self) -> None:
        self.calls = []

    def send(self, topic: str, value: bytes) -> None:
        self.calls.append((topic, json.loads(value.decode("utf-8"))))

    def flush(self) -> None:
        pass


def test_task_event_publisher_serializes_task() -> None:
    producer = FakeProducer()
    publisher = TaskEventPublisher(producer=producer, topic="tasks")

    publisher.publish_created({"id": 7, "title": "Learn Kafka", "completed": False})

    assert producer.calls == [
        (
            "tasks",
            {
                "event": "task.created",
                "task": {"id": 7, "title": "Learn Kafka", "completed": False},
            },
        )
    ]
