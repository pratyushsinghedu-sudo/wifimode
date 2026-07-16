# WiFi Mode Switcher

A simple Python command-line utility for Kali Linux that simplifies switching a wireless interface between **Managed** and **Monitor** mode.

Instead of remembering multiple commands, this tool provides both an interactive menu and command-line options to perform the task.

---

## Features

- Interactive interface selection
- Interactive mode selection
- Automatic wireless interface detection
- Display interface status
- Command-line mode support
- Root privilege handling
- Input validation
- Error handling
- Mode change verification

---

## Requirements

- Kali Linux (or another Linux distribution with compatible wireless tools)
- Python 3
- `iw`
- `iproute2`
- `sudo`

---

## Usage

### Interactive Mode

```bash
sudo python3 wifimode.py
```

The tool will:

- Detect available wireless interfaces
- Ask you to choose an interface
- Ask which mode to switch to
- Execute the required steps automatically

---

### List Interfaces

```bash
python3 wifimode.py --list
```

---

### Show Current Mode

```bash
python3 wifimode.py --status wlan0
```

---

### Command Line Mode

```bash
sudo python3 wifimode.py wlan0 monitor
```

or

```bash
sudo python3 wifimode.py wlan0 managed
```

---

## Example

```
Available Interfaces

1. wlan0
2. wlan1

Select interface: 1

Choose mode

1. Monitor
2. Managed

Selection: 1

Current mode: managed

Bringing wlan0 down...
✓ Interface brought down

Changing mode...
✓ Mode changed

Bringing wlan0 up...
✓ Interface brought up

Current mode: monitor

✓ Successfully switched wlan0 to monitor mode.
```

---

## Project Structure

```
wifimode/
│── wifimode.py
│── README.md
│── LICENSE
└── .gitignore
```

---

## License

This project is released under the MIT License.

---

## Disclaimer

This software is intended for educational purposes and for administration of wireless interfaces on systems you own or are explicitly authorized to manage. Users are responsible for complying with all applicable laws, regulations, and organizational policies.

---

## Author

Created by Pratyush Singh