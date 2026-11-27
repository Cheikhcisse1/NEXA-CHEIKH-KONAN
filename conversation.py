"""Historique borné : les derniers échanges uniquement."""
from collections import deque
class Conversation:
    def __init__(self, max_messages: int = 10): self.messages = deque(maxlen=max_messages)
    def add(self, role: str, content: str): self.messages.append({"role": role, "content": content[:3000]})
    def get(self): return list(self.messages)
    def clear(self): self.messages.clear()
