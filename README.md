# TerminalX

**A Python library for creating beautiful, interactive, and colorful terminal applications.**

TerminalX makes terminal development more enjoyable by providing colorful text, gradients, ASCII banners, panels, menus, animations, tables, notifications, interactive prompts, logging, and live dashboards.

---

## Features

TerminalX 1.0.0 includes:

- **Colors:** Named colors, HEX colors, RGB colors, and text styles.
- **Gradients:** Gradient text, rainbow text, and color blending.
- **ASCII Banners:** Create large text banners using different fonts.
- **Panels:** Display content inside customizable terminal boxes.
- **Menus:** Create interactive numbered menus.
- **Progress Bars:** Display progress with customizable colors and labels.
- **Animations:** Spinners, typewriter effects, and live text updates.
- **Tables:** Display organized data using customizable borders and alignment.
- **Notifications:** Show success, warning, error, and information messages.
- **Dividers:** Separate terminal sections with customizable dividers.
- **Interactive Prompts:** Collect text input, confirmations, and selections.
- **Logging:** Add colored log messages and save logs to files.
- **Dashboards:** Create live-updating terminal dashboards with multiple panels.

---

## Installation

Make sure Python is installed.

TerminalX currently uses `pyfiglet` for its ASCII banner functionality.

```bash
pip install pyfiglet
```

Place the `terminalx` package inside your project, then import it:

```python
import terminalx as tx
```

---

## 1. Colors

TerminalX supports named colors, HEX colors, RGB colors, and background colors.

### Basic colors

```python
tx.print("Hello, world!", color="red")
tx.print("Hello, world!", color="green")
tx.print("Hello, world!", color="cyan")
```

### Custom HEX and RGB colors

```python
tx.print("Custom HEX color", color="#FF00FF")
tx.print("Custom RGB color", color=(255, 100, 50))
```

### Background colors

```python
tx.print(
    "Colored background",
    color="white",
    background="blue"
)
```

### Text styles

TerminalX supports:

- Bold
- Dim
- Italic
- Underline
- Blink
- Reverse
- Hidden
- Strikethrough

```python
tx.print("Bold text", bold=True)
tx.print("Italic text", italic=True)
tx.print("Underlined text", underline=True)
tx.print("Styled text", bold=True, italic=True, color="cyan")
```

---

## 2. Gradients

Create colorful gradients between different colors.

### Gradient text

```python
tx.gradient_text(
    "Welcome to TerminalX!",
    ["red", "purple", "blue"]
)
```

### Rainbow text

```python
tx.rainbow("Rainbow-colored text!")
```

### Gradient

```python
tx.gradient(
    "Beautiful gradient text",
    ["#FF0000", "#0000FF"]
)
```

### Color utilities

TerminalX also provides utilities for working with colors.

```python
rgb = tx.hex_to_rgb("#FF00FF")

hex_color = tx.rgb_to_hex((255, 0, 255))

blended = tx.color_blend(
    "#FF0000",
    "#0000FF",
    0.5
)
```

---

## 3. ASCII Banners

Create large ASCII text banners using different fonts.

```python
tx.print_banner("TerminalX", color="cyan")
```

You can also generate a banner without printing it:

```python
result = tx.banner(
    "TerminalX",
    font="slant",
    color="magenta"
)

print(result)
```

### Available fonts

```python
fonts = tx.available_fonts()

print(fonts)
```

You can choose from the fonts available through PyFiglet.

---

## 4. Panels

Display content inside customizable terminal panels.

```python
tx.panel(
    "Welcome to TerminalX!\nA Python terminal library.",
    title="WELCOME",
    width=50,
    padding=1
)
```

Panels support customization such as:

- Titles
- Width
- Padding
- Text alignment
- Horizontal positioning
- Vertical positioning
- Borders and colors

---

## 5. Interactive Menus

Create numbered menus and let users select an option.

```python
choice = tx.menu(
    "Choose a feature",
    ["Colors", "Gradients", "Panels", "Animations"],
    color="cyan"
)

print("You selected:", choice)
```

---

## 6. Progress Bars

Display progress directly in the terminal.

```python
import time

for i in range(101):
    tx.progress(
        i,
        total=100,
        label="Loading",
        color="green"
    )

    time.sleep(0.03)
```

Progress bars support customizable:

- Current progress
- Total amount
- Width
- Label
- Color
- Percentage display

---

## 7. Animations

TerminalX includes several animation utilities.

### Spinner

```python
import time

with tx.spinner("Loading...", color="cyan"):
    time.sleep(3)
```

### Typewriter effect

```python
tx.typewrite(
    "Welcome to TerminalX!",
    color="magenta"
)
```

### Live text updates

```python
tx.live("Starting...", color="yellow")
tx.live("Loading...", color="cyan")
tx.live("Complete!", color="green")
```

---

## 8. Tables

Create organized tables with customizable borders and alignment.

```python
headers = ["Name", "Version", "Status"]

rows = [
    ["TerminalX", "0.9.0", "Complete"],
    ["Colors", "0.1.0", "Complete"],
    ["Dashboard", "0.9.0", "Complete"]
]

tx.print_table(
    headers,
    rows,
    border="rounded",
    align="center",
    color="cyan",
    header_color="green"
)
```

### Generate a table as a string

```python
result = tx.table(
    headers,
    rows,
    border="double"
)

print(result)
```

Available border styles:

- `rounded`
- `square`
- `double`
- `minimal`

Tables also support customizable column alignment and padding.

---

## 9. Notifications

Display notification messages with different types.

### Notification types

```python
tx.notify("Operation completed!", notification_type="success")
tx.notify("Storage is almost full!", notification_type="warning")
tx.notify("Something went wrong!", notification_type="error")
tx.notify("A new update is available.", notification_type="info")
```

### Custom notification titles

```python
tx.success(
    "Backup completed!",
    title="BACKUP"
)

tx.notification_warning(
    "Low memory detected!",
    title="MEMORY"
)
```

### Custom notification colors

```python
tx.notify(
    "Custom notification color!",
    notification_type="info",
    color="#FF00FF"
)
```

---

## 10. Dividers

Separate sections of your terminal output using customizable dividers.

```python
tx.print_divider(
    "SECTION TITLE",
    width=60,
    color="cyan"
)
```

### Generate a divider as a string

```python
result = tx.divider(
    "WELCOME",
    width=50,
    char="=",
    color="green"
)

print(result)
```

Dividers support custom titles, widths, characters, colors, and title alignment.

---

## 11. Interactive Prompts

Collect information from users directly through the terminal.

### Text input

```python
name = tx.prompt(
    "What is your name?",
    color="cyan"
)

print("Hello,", name)
```

### Default values and required input

```python
username = tx.prompt(
    "Enter your username:",
    default="Guest",
    required=True
)
```

### Confirmation

```python
confirmed = tx.confirm(
    "Do you want to continue?",
    default=True
)

if confirmed:
    print("Continuing...")
else:
    print("Cancelled.")
```

### Selection

```python
choice = tx.select(
    "Choose your favorite color:",
    ["Red", "Green", "Blue"],
    color="cyan"
)

print("Selected:", choice)
```

---

## 12. Logging

TerminalX includes a logging system with multiple severity levels.

### Logging messages

```python
tx.debug("Debug message")
tx.info("Application started")
tx.warning("Something might be wrong")
tx.error("An error occurred")
tx.critical("Critical failure")
```

### General logging

```python
tx.log("Custom log message", level="INFO")
```

### Change the logging level

```python
tx.set_level("DEBUG")
```

### Save logs to a file

```python
tx.set_log_file("application.log")
```

You can also disable and re-enable logging:

```python
tx.disable_logging()

tx.enable_logging()
```

---

## 13. Live Dashboards

Create live-updating dashboards with multiple panels.

### Create a dashboard

```python
dashboard = tx.Dashboard(
    title="MY DASHBOARD",
    refresh_rate=1,
    color="cyan",
    border_color="blue",
    width=60
)
```

### Add panels

```python
dashboard.add_panel(
    "SYSTEM STATUS",
    "Status: Online\nVersion: 0.9.0"
)

dashboard.add_panel(
    "STATISTICS",
    "Users: 128\nRequests: 4,291"
)

dashboard.add_panel(
    "ACTIVITY",
    "Application started\nUser connected",
    color="green"
)
```

### Update panel content

```python
dashboard.update_panel(
    "SYSTEM STATUS",
    "Status: Online\nEverything is running!"
)
```

### Dynamic panel content

You can provide a function instead of a string. TerminalX will call it whenever the dashboard renders.

```python
import time

start_time = time.time()

def get_uptime():
    elapsed = int(time.time() - start_time)
    minutes, seconds = divmod(elapsed, 60)
    hours, minutes = divmod(minutes, 60)

    return f"Uptime: {hours:02}:{minutes:02}:{seconds:02}"

dashboard.add_panel(
    "UPTIME",
    get_uptime
)
```

### Remove panels

```python
dashboard.remove_panel("ACTIVITY")
```

### Clear all panels

```python
dashboard.clear_panels()
```

### Render the dashboard

```python
dashboard.render()
```

### Run the live dashboard

```python
dashboard.run()
```

The dashboard continuously refreshes according to its configured refresh rate.

Press `Ctrl+C` to stop it.

---

## Project Structure

```text
TerminalX/
│
├── terminalx/
│   ├── __init__.py
│   ├── colors.py
│   ├── gradients.py
│   ├── fonts.py
│   ├── panels.py
│   ├── menus.py
│   ├── progress.py
│   ├── animations.py
│   ├── tables.py
│   ├── notifications.py
│   ├── dividers.py
│   ├── prompts.py
│   ├── logger.py
│   └── dashboard.py
│
├── example.py
└── README.md
```

---

## Version

**Current version: 1.0.0**

TerminalX is currently in development. Features and APIs may change as the project evolves.

---

## Contributing

Suggestions, bug reports, and feature ideas are welcome!

If you find a problem or have an idea for a new feature, feel free to share it.

---

**Made with Python. Built for the terminal.**

# TerminalX
