import json
import random
with open("./perguntas.json", "r") as banana:
    marcos = json.load(banana)
for i in  range(0, len(marcos)-1):
    print(marcos[i] ['texto'])