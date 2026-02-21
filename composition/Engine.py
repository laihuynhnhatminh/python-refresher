class Engine:
    def __init__(self, name: str):
        self.name = name

    def start(self):
        print(f"{self.name} engine started.")

    def stop(self):
        print(f"{self.name} engine stopped.")