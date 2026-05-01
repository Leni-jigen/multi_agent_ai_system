class Memory:
    def __init__(self):
        self.storage = []

    def add(self, item):
        self.storage.append(item)

    def query(self, keyword):
        return [x for x in self.storage if keyword in str(x)]
