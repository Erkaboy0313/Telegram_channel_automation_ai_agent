import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent  # app/
STORAGE_DIR = BASE_DIR / "storage"



class TopicManager:
    def __init__(self):
        self.topics_path = STORAGE_DIR / "topic.txt"
        self.memory_path = STORAGE_DIR / "memory.json"

        self._ensure_storage_exists()
        self._ensure_memory_exists()

    def _ensure_storage_exists(self):
        STORAGE_DIR.mkdir(parents=True, exist_ok=True)

    def _ensure_memory_exists(self):
        if not self.memory_path.exists():
            self.memory_path.write_text(json.dumps({"posted_topics": []}, indent=4))

    def _load_memory(self):
        return json.loads(self.memory_path.read_text())

    def _save_memory(self, data):
        self.memory_path.write_text(json.dumps(data, indent=4))

    def get_next_topic(self):
        if not self.topics_path.exists():
            raise FileNotFoundError("topics.txt not found in storage directory")

        topics = [
            t.strip()
            for t in self.topics_path.read_text().splitlines()
            if t.strip()
        ]

        memory = self._load_memory()

        for topic in topics:
            if topic not in memory["posted_topics"]:
                return topic

        return None

    def mark_as_posted(self, topic: str):
        memory = self._load_memory()
        memory["posted_topics"].append(topic)
        self._save_memory(memory)