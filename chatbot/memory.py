class Memory:
    def __init__(self):
        self.chat = []

    def add(self,u,b):
        self.chat.append((u,b))

    def context(self):
        return "\n".join([f"{u} → {b}" for u,b in self.chat[-5:]])

memory = Memory()