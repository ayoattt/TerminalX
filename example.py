import os
import time
import terminalx as tx

tx.print_divider("TERMINALX 1.0.0", width=60, color="cyan")
tx.print("Complete Feature Showcase", color="white", dim=True)

time.sleep(1)

tx.print_divider("1. BASIC COLORS", color="yellow")

tx.print("Red text", color="red")
tx.print("Green text", color="green")
tx.print("Blue text", color="blue")
tx.print("Yellow text", color="yellow")
tx.print("Magenta text", color="magenta")
tx.print("Cyan text", color="cyan")

time.sleep(1)

tx.print_divider("2. CUSTOM COLORS", color="yellow")

tx.print("HEX color", color="#FF5733")
tx.print("RGB color", color=(100, 200, 255))
tx.print("Custom background", color="white", background="#663399")

time.sleep(1)

tx.print_divider("3. TEXT STYLES", color="yellow")

tx.print("Bold text", bold=True)
tx.print("Italic text", italic=True)
tx.print("Underlined text", underline=True)
tx.print("Dim text", dim=True)
tx.print("Blinking text", blink=True)
tx.print("Reversed text", reverse=True)
tx.print("Hidden text", hidden=True)
tx.print("Strikethrough text", strikethrough=True)

time.sleep(1)

tx.print_divider("4. GRADIENTS", color="yellow")

tx.print(tx.gradient_text("This is a gradient!", "#FF0000", "#0000FF"))
tx.print(tx.rainbow("Rainbow-colored text!"))
tx.print(tx.gradient("TerminalX Gradient", "#00FFFF", "#FF00FF"))

time.sleep(1)

tx.print_divider("5. COLOR UTILITIES", color="yellow")

tx.print(f"HEX to RGB: {tx.hex_to_rgb('#FF5733')}")
tx.print(f"RGB to HEX: {tx.rgb_to_hex((255, 87, 51))}")
tx.print(f"Color blend: {tx.color_blend('#FF0000', '#0000FF', 0.5)}")

time.sleep(1)

tx.print_divider("6. ASCII BANNERS", color="yellow")

tx.print(tx.banner("TerminalX", font="standard", color="cyan"))

tx.print("Available fonts:")
tx.print(", ".join(tx.available_fonts()[:20]))

time.sleep(1)

tx.print_divider("7. PANELS", color="yellow")

tx.panel(
    "Welcome to TerminalX!\nThis is a bordered panel.\nYou can customize its appearance.",
    title="Example Panel",
    width=50,
    padding=1
)

time.sleep(1)

tx.print_divider("8. MENUS", color="yellow")

choice = tx.menu(
    "Choose a feature",
    ["Colors", "Gradients", "Panels", "Animations"],
    color="cyan"
)

tx.print(f"You selected option {choice}!", color="green")

time.sleep(1)

tx.print_divider("9. PROGRESS BAR", color="yellow")

for i in range(101):
    tx.progress(i, 100, label="Loading", color="green")
    time.sleep(0.02)

print()

time.sleep(1)

tx.print_divider("10. SPINNER", color="yellow")

with tx.spinner("Processing something", color="cyan"):
    time.sleep(3)

tx.print("Processing complete!", color="green")

time.sleep(1)

tx.print_divider("11. TYPEWRITER ANIMATION", color="yellow")

tx.typewrite(
    "TerminalX makes your terminal more interesting!",
    color="magenta"
)

time.sleep(1)

tx.print_divider("12. LIVE TEXT UPDATES", color="yellow")

for i in range(6):
    tx.live(f"Updating information... {i + 1}/6", color="yellow")
    time.sleep(0.5)

print()

time.sleep(1)

tx.print_divider("13. TABLES", color="yellow")

headers = ["Name", "Language", "Version", "Status"]

rows = [
    ["TerminalX", "Python", "0.9.0", "Active"],
    ["Colors", "Python", "0.1.0", "Complete"],
    ["Gradients", "Python", "0.4.0", "Complete"],
    ["Tables", "Python", "0.6.0", "Complete"],
    ["Notifications", "Python", "0.6.0", "Complete"],
    ["Dividers", "Python", "0.6.0", "Complete"],
    ["Prompts", "Python", "0.7.0", "Complete"],
    ["Logging", "Python", "0.8.0", "Complete"],
    ["Dashboard", "Python", "0.9.0", "New"]
]

tx.print("\nRounded Table", color="yellow", bold=True)
tx.print_table(headers, rows, border="rounded", color="cyan")

tx.print("\nSquare Table", color="yellow", bold=True)
tx.print_table(headers, rows, border="square")

tx.print("\nDouble Table", color="yellow", bold=True)
tx.print_table(headers, rows, border="double", header_color="magenta")

tx.print("\nMinimal Table", color="yellow", bold=True)
tx.print_table(headers, rows, border="minimal")

tx.print("\nCentered Table", color="yellow", bold=True)
tx.print_table(headers, rows, align="center")

tx.print("\nRight-Aligned Table", color="yellow", bold=True)
tx.print_table(headers, rows, align="right")

tx.print("\nCustom Alignment", color="yellow", bold=True)
tx.print_table(
    headers,
    rows,
    align=["left", "center", "right", "center"],
    border="rounded"
)

time.sleep(1)

tx.print_divider("14. NOTIFICATIONS", color="yellow")

tx.notify("Your file was saved successfully!", notification_type="success")
tx.notify("Your storage is almost full!", notification_type="warning")
tx.notify("Unable to connect to the server!", notification_type="error")
tx.notify("A new update is available.", notification_type="info")

time.sleep(1)

tx.print("\nCUSTOM NOTIFICATION TITLES", color="yellow", bold=True)

tx.success("Backup completed!", title="BACKUP")
tx.notification_warning("Low memory detected!", title="MEMORY")

tx.notify(
    "Welcome to TerminalX!",
    notification_type="info",
    title="WELCOME"
)

time.sleep(1)

tx.print("\nCUSTOM NOTIFICATION COLORS", color="yellow", bold=True)

tx.notify(
    "This notification uses a custom color!",
    notification_type="info",
    color="#FF00FF"
)

time.sleep(1)

tx.print_divider("15. DIVIDERS", color="yellow")

tx.print("Default divider:")
tx.print_divider()

tx.print("\nCustom character:")
tx.print_divider(char="=", color="green")

tx.print("\nLeft-aligned title:")
tx.print_divider("LEFT", align="left", color="cyan")

tx.print("\nCentered title:")
tx.print_divider("CENTER", align="center", color="magenta")

tx.print("\nRight-aligned title:")
tx.print_divider("RIGHT", align="right", color="yellow")

tx.print("\nCustom width:")
tx.print_divider("WIDE DIVIDER", width=80, color="blue")

time.sleep(1)

tx.print_divider("16. INTERACTIVE PROMPTS", color="yellow")

tx.print("\nTEXT INPUT", color="cyan", bold=True)

name = tx.prompt(
    "What is your name?",
    required=True,
    color="cyan"
)

tx.notify(f"Hello, {name}!", notification_type="success")

tx.print("\nDEFAULT VALUES", color="cyan", bold=True)

language = tx.prompt(
    "Favorite programming language",
    default="Python",
    color="cyan"
)

tx.print(f"Your favorite language is {language}.", color="green")

tx.print("\nCONFIRMATIONS", color="cyan", bold=True)

continue_program = tx.confirm(
    "Would you like to continue?",
    default=True,
    color="cyan"
)

if continue_program:
    tx.notify("You chose to continue!", notification_type="success")
else:
    tx.notify("You chose not to continue.", notification_type="warning")

tx.print("\nSELECTION MENU", color="cyan", bold=True)

feature = tx.select(
    "Choose your favorite TerminalX feature:",
    [
        "Colors",
        "Gradients",
        "Panels",
        "Animations",
        "Tables",
        "Notifications",
        "Dividers",
        "Interactive Prompts",
        "Logging",
        "Dashboard"
    ],
    color="cyan"
)

tx.print(f"You selected: {feature}!", color="green")

time.sleep(1)

tx.print_divider("17. LOGGING SYSTEM", color="yellow")

tx.print("\nLOG LEVELS", color="cyan", bold=True)

tx.debug("This is a debugging message.")
tx.info("The application has started.")
tx.warning("This is a warning.")
tx.error("An error has occurred.")
tx.critical("A critical problem has occurred.")

time.sleep(1)

tx.print("\nCUSTOM LOG LEVELS", color="cyan", bold=True)

tx.log("Custom INFO message.", level="INFO")
tx.log("Custom WARNING message.", level="WARNING")

time.sleep(1)

tx.print("\nLOG LEVEL FILTERING", color="cyan", bold=True)

tx.set_level("WARNING")

tx.debug("You should not see this.")
tx.info("You should not see this either.")
tx.warning("You should see this.")
tx.error("You should see this too.")

tx.set_level("DEBUG")

time.sleep(1)

tx.print("\nFILE LOGGING", color="cyan", bold=True)

log_path = "terminalx_showcase.log"

tx.set_log_file(log_path)

tx.info("TerminalX showcase logging started.")
tx.warning("This is a recorded warning.")
tx.error("This is a recorded error.")

tx.print(
    f"Log file saved to: {os.path.abspath(log_path)}",
    color="green"
)

time.sleep(1)

tx.print("\nDISABLE AND ENABLE LOGGING", color="cyan", bold=True)

tx.disable_logging()
tx.info("You should not see this message.")

tx.enable_logging()
tx.info("Logging has been enabled again.")

time.sleep(1)

tx.print_divider("18. DASHBOARD", color="yellow")

start_time = time.time()

def get_uptime():
    elapsed = int(time.time() - start_time)
    minutes, seconds = divmod(elapsed, 60)
    hours, minutes = divmod(minutes, 60)

    return f"Uptime: {hours:02}:{minutes:02}:{seconds:02}"


dashboard = tx.Dashboard(
    title="TERMINALX CONTROL CENTER",
    refresh_rate=1,
    color="cyan",
    border_color="blue",
    width=60
)

dashboard.add_panel(
    "SYSTEM STATUS",
    lambda: f"Status: Online\nVersion: 0.9.0\n{get_uptime()}"
)

dashboard.add_panel(
    "STATISTICS",
    "Users: 128\nRequests: 4,291\nErrors: 3"
)

dashboard.add_panel(
    "RECENT ACTIVITY",
    "Application started\nBackup completed\nUser connected"
)

dashboard.add_panel(
    "DASHBOARD STATUS",
    "Live updates enabled\nRefresh rate: 1 second",
    color="green"
)

tx.print("Starting the live dashboard...", color="green")
time.sleep(2)

dashboard.run()

tx.print_divider("SHOWCASE COMPLETE", width=60, color="green")
tx.print("Thanks for trying TerminalX 0.9.0!", color="cyan")