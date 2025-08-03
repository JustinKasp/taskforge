import json
import os

class TaskManager:
    def __init__(self, path="tasks.json"):
        self.path = path
        self.tasks = self._load()

    def _load(self):
        if os.path.exists(self.path):
            with open(self.path, "r") as f:
                return json.load(f)
        return []

    def _save(self):
        with open(self.path, "w") as f:
            json.dump(self.tasks, f, indent=2)

    def _next_id(self):
        return max([t["id"] for t in self.tasks], default=0) + 1

    def add_task(self, title, desc, tags):
        self.tasks.append({
            "id": self._next_id(),
            "title": title,
            "desc": desc,
            "tags": tags,
            "done": False
        })
        self._save()

    def get_tasks(self, tag="", done=False):
        return [t for t in self.tasks if (tag in t["tags"] if tag else True) and (t["done"] == done)]

    def complete_task(self, id):
        for t in self.tasks:
            if t["id"] == id:
                t["done"] = True
                self._save()
                return True
        return False
