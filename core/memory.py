import numpy as np

class MemoryLayer:
    def __init__(self):
        self.memory_store = []

    def commit(self, content: str, embedding: List[float] = None):
        """Commits a memory with an optional vector embedding."""
        entry = {"content": content, "embedding": embedding}
        self.memory_store.append(entry)
        print(f"🧠 Memory Committed: {content[:30]}...")

    def retrieve(self, query: str) -> List[str]:
        """Simulates semantic retrieval of past memories."""
        return [m["content"] for m in self.memory_store if query.lower() in m["content"].lower()]

if __name__ == "__main__":
    memory = MemoryLayer()
    memory.commit("The focus of 2026 is Cognitive Architectures.")
    print(f"🔍 Retrieved: {memory.retrieve('2026')}")