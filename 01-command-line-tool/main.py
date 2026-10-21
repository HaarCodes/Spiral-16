import subprocess

command = input("What would you like to do? ")
if command == "Launch 000": 

    result = subprocess.run(["pgrep", "-x", "GitHub Desktop"], capture_output=True)
    if result.returncode == 0:
        print ("GitHub Desktop is already running")
    if result.returncode == 1:
        subprocess.run(["open", "-a", "GitHub Desktop"])

    result = subprocess.run(
    [
        "osascript",
        "-e",
        'tell application "System Events" to (name of processes) contains "Code"'
    ],
    capture_output=True,
    text=True
)
    if result.stdout.strip() == "true":
        print("VS Code is already running")
    if result.stdout.strip() == "false":
        subprocess.run(["open", "-a", "Visual Studio Code"])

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
        print ("Youtube is already open")
    if not "youtube.com" in result.stdout:   
        subprocess.run(["open", "-u", "https://www.youtube.com"])


    result.stdout = result.stdout.split(",")

    google_home_found = False # I still don't understand the reasoning behind this part, how does this let code know we are just looking at google type pages?

    for URL in result.stdout:

        if URL.strip().startswith("https://www.google.com/?") or URL.strip().startswith("https://www.google.com") and not URL.strip().startswith("https://www.google.com/search"):
            google_home_found = True

    if google_home_found:
        print("A Google homepage is already open")

    else:
        subprocess.run(["open", "-u", "https://www.google.com"])

