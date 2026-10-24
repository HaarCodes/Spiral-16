import os

name = os.listdir("/Users/alexandria/Desktop")

for STR in name:
    if STR.strip().startswith("Screenshot") and STR.strip().endswith(".png") and (("AM." in STR or "PM." in STR)) and ("at" in STR[22:24]):

    

        print (STR)

