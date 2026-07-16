#!/usr/bin/env python3

import argparse
import os
import re
import shutil
import subprocess
import sys


INTERFACE_RE = re.compile(r"^[a-zA-Z0-9_.:-]+$")


def run(command, check=True):
    """Run a command safely and return its output."""
    return subprocess.run(
        command,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=check,
    )


def require_root():
    """Re-run the script with sudo if it is not running as root."""
    if os.geteuid() == 0:
        return

    print("Root privileges are required. Requesting sudo...")
    os.execvp("sudo", ["sudo", sys.executable, *sys.argv])


def validate_interface(interface):
    if not interface or not INTERFACE_RE.fullmatch(interface):
        raise ValueError("Invalid interface name.")


def list_interfaces():
    """Return available wireless interfaces using iw."""
    if not shutil.which("iw"):
        raise RuntimeError("'iw' is not installed. Install it with: sudo apt install iw")

    result = run(["iw", "dev"], check=False)

    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or "Unable to detect interfaces.")

    interfaces = []

    for line in result.stdout.splitlines():
        line = line.strip()
        if line.startswith("Interface "):
            interfaces.append(line.split(" ", 1)[1])

    return interfaces


def interface_exists(interface):
    return interface in list_interfaces()


def get_mode(interface):
    validate_interface(interface)

    result = run(["iw", "dev", interface, "info"], check=False)

    if result.returncode != 0:
        error = result.stderr.strip() or f"Unable to inspect {interface}."
        raise RuntimeError(error)

    for line in result.stdout.splitlines():
        line = line.strip()
        if line.startswith("type "):
            return line.split(" ", 1)[1].lower()

    return "unknown"


def show_status(interface):
    if not interface_exists(interface):
        raise RuntimeError(f"Interface '{interface}' does not exist.")

    mode = get_mode(interface)
    print(f"{interface}: {mode}")


def switch_mode(interface, target_mode):
    validate_interface(interface)

    if target_mode not in ("monitor", "managed"):
        raise ValueError("Mode must be 'monitor' or 'managed'.")

    if not interface_exists(interface):
        raise RuntimeError(f"Interface '{interface}' does not exist.")

    current_mode = get_mode(interface)
    print(f"Current mode: {current_mode}")

    if current_mode == target_mode:
        print(f"{interface} is already in {target_mode} mode.")
        return

    print(f"Bringing {interface} down...")
    result = run(["ip", "link", "set", interface, "down"], check=False)

    if result.returncode != 0:
        raise RuntimeError(
            result.stderr.strip() or f"Could not bring {interface} down."
        )

    print("✓ Interface brought down")

    print(f"Changing mode to {target_mode}...")
    result = run(
        ["iw", "dev", interface, "set", "type", target_mode],
        check=False,
    )

    if result.returncode != 0:
        # Try to restore the interface if mode switching failed.
        run(["ip", "link", "set", interface, "up"], check=False)

        raise RuntimeError(
            result.stderr.strip()
            or "Driver rejected the requested mode change."
        )

    print("✓ Mode changed")

    print(f"Bringing {interface} up...")
    result = run(["ip", "link", "set", interface, "up"], check=False)

    if result.returncode != 0:
        raise RuntimeError(
            result.stderr.strip() or f"Could not bring {interface} up."
        )

    print("✓ Interface brought up")

    final_mode = get_mode(interface)
    print(f"Current mode: {final_mode}")

    if final_mode != target_mode:
        raise RuntimeError(
            f"Mode change verification failed. Expected {target_mode}, "
            f"got {final_mode}."
        )

    print(f"✓ Successfully switched {interface} to {target_mode} mode.")


def interactive_mode():
    interfaces = list_interfaces()

    if not interfaces:
        raise RuntimeError("No wireless interfaces were found.")

    print("\nAvailable Interfaces:")
    for index, interface in enumerate(interfaces, start=1):
        print(f"{index}. {interface}")

    while True:
        selection = input("\nSelect interface: ").strip()

        if selection in interfaces:
            interface = selection
            break

        if selection.isdigit():
            index = int(selection) - 1
            if 0 <= index < len(interfaces):
                interface = interfaces[index]
                break

        print("Invalid selection. Enter an interface name or number.")

    print("\nChoose mode:")
    print("1. Monitor")
    print("2. Managed")

    while True:
        mode_selection = input("\nSelection: ").strip().lower()

        if mode_selection in ("1", "monitor", "m"):
            mode = "monitor"
            break

        if mode_selection in ("2", "managed", "mng"):
            mode = "managed"
            break

        print("Invalid selection. Choose Monitor or Managed.")

    print(f"\nSwitching {interface} to {mode} mode...")
    switch_mode(interface, mode)


def build_parser():
    parser = argparse.ArgumentParser(
        description="Switch a wireless interface between Managed and Monitor mode."
    )

    parser.add_argument(
        "interface",
        nargs="?",
        help="Wireless interface, for example wlan0",
    )

    parser.add_argument(
        "mode",
        nargs="?",
        choices=["monitor", "managed"],
        help="Target mode",
    )

    parser.add_argument(
        "--list",
        action="store_true",
        help="List available wireless interfaces",
    )

    parser.add_argument(
        "--status",
        metavar="INTERFACE",
        help="Show the current mode of an interface",
    )

    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()

    try:
        if args.list:
            interfaces = list_interfaces()

            if not interfaces:
                print("No wireless interfaces found.")
            else:
                for interface in interfaces:
                    print(interface)

            return 0

        if args.status:
            show_status(args.status)
            return 0

        if args.interface or args.mode:
            if not args.interface or not args.mode:
                parser.error("Both INTERFACE and MODE are required together.")

            require_root()
            switch_mode(args.interface, args.mode)
            return 0

        require_root()
        interactive_mode()
        return 0

    except KeyboardInterrupt:
        print("\nCancelled.")
        return 130

    except (ValueError, RuntimeError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())