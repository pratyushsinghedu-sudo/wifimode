# WiFi Mode Switcher

A simple Python command-line utility for Kali Linux that provides an interactive interface for managing the operating mode of supported wireless interfaces.

Instead of remembering multiple terminal commands, the tool offers an easy-to-use menu and command-line options to manage compatible wireless interfaces.

---

## Features

- Interactive menu interface
- Automatic wireless interface detection
- Display current interface mode
- Switch between supported interface modes
- Command-line support
- Automatic privilege handling
- Input validation
- Error handling
- Installation script included

---

## Requirements

- Kali Linux (or Debian-based Linux)
- Python 3
- `iw`
- `iproute2`
- `sudo`

The included installer automatically installs any required system packages.

---

## Installation

Clone the repository:

```bash
git clone https://github.com/pratyushsinghedu-sudo/wifimode.git
```

Go to the project directory:

```bash
cd wifimode
```

Make the installer executable:

```bash
chmod +x install.sh
```

Run the installer:

```bash
sudo ./install.sh
```

After installation, launch the application:

```bash
wifimode
```

---

## Usage

### Interactive Mode

```bash
wifimode
```

The application will:

- Detect available wireless interfaces
- Display available interfaces
- Allow interface selection
- Allow mode selection
- Apply the requested configuration

---

### List Available Interfaces

```bash
wifimode --list
```

---

### Show Current Interface Mode

```bash
wifimode --status wlan0
```

---

### Command-Line Mode

```bash
wifimode wlan0 monitor
```

or

```bash
wifimode wlan0 managed
```

---

## Project Structure

```
wifimode/
├── wifimode.py
├── install.sh
├── README.md
├── LICENSE
└── .gitignore
```

---

## Uninstall

Remove the application using:

```bash
sudo rm -rf /opt/wifimode \
/usr/local/bin/wifimode \
/usr/share/applications/wifimode.desktop
```

---

## License

This project is licensed under the MIT License.

---

## Disclaimer

This project is intended for educational purposes and for administration of wireless interfaces on systems you own or are explicitly authorized to manage. Users are responsible for complying with all applicable laws, regulations, and organizational policies.

---

## Author

**Pratyush Singh**

GitHub: https://github.com/pratyushsinghedu-sudo