from Engine import Engine

class Vehicle:
    def __init__(self, name: str, engine: Engine):
        self.name = name
        self.engine = engine

    def get_name(self):
        return self.name