from Car import Vehicle
from Engine import Engine

engine = Engine("V8")
SUV = Vehicle("SUV", engine)

print(SUV.get_name())
print(SUV.engine.start())