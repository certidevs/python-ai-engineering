from buzon.red import pedir

print(pedir("/inestable/56266")["estado"])
print(pedir("/ocupada/56266")["estado"])
