import subprocess

result = subprocess.run(
        [
            "osascript",
            "-e",
            'tell application "Safari" to get URL of every tab of every window'
        ],
        
        capture_output=True,
        text=True
)

result.stdout = result.stdout.split(",")

for URL in result.stdout:

    if (URL.startswith(" https://www.google.com/?")) == "True":
            print ("A Google Homepage is already open")

    if (URL.startswith(" https://www.google.com/?")) == "False":
        subprocess.run("open", "-u", "https://www.google.com")



result = subprocess.run(
        [
            "osascript",
            "-e",
            'tell application "Safari" to get URL of every tab of every window'
        ],
        
        capture_output=True,
        text=True
)
if "youtube.com" in result.stdout:
    print ("youtube is already open")
if not "youtube.com" in result.stdout:   
    subprocess.run(["open", "-u", "https://www.youtube.com"])


subprocess.run(["open", "-u", "https://www.google.com"])

    if (URL.startswith(" https://www.google.com/?")) not in result.stdout:
        subprocess.run("open", "-u", "https://www.google.com")
