import os

name = os.listdir("/Users/alexandria/Desktop")

for STR in name:
    if STR.strip().startswith("Screenshot"):
        print (STR)

