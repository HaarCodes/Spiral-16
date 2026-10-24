import os

from send2trash import send2trash

name = os.listdir("/Users/alexandria/Desktop")

total = 0

for STR in name:

    if STR.strip().startswith("Screenshot") and STR.strip().endswith(".png") and (("AM." in STR or "PM." in STR)) and ("at" in STR[22:24]):

        send2trash("/Users/alexandria/Desktop" + "/" + STR)

        total = total + 1

print("Cleared", total, "screenshots")