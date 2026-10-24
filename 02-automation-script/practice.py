import os

name = os.listdir("/Users/alexandria/Desktop")

for STR in name:
    if STR.strip().startswith("Screenshot") and STR.strip().endswith(".png") and (("AM." in STR or "PM." in STR)):

        print (STR)

import os

name = os.listdir("/Users/alexandria/Desktop/test-desktop")

for STR in name:
    if STR.strip().startswith("Screenshot") and STR.strip().endswith(".png") and (STR.strip().__contains__("AM.") or STR.strip().__contains__("PM.")):

        print (name)
