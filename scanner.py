import socket
import ipaddress
import psutil
import json
from datetime import datetime
from pathlib import Path


def collect_network_information():
    """Collect network interface information."""

    hostname = socket.gethostname()

    scan_data = {
        "scan_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "hostname": hostname,
        "interfaces": []
    }

    interfaces = psutil.net_if_addrs()
    interface_stats = psutil.net_if_stats()

    for interface_name, addresses in interfaces.items():

        stats = interface_stats.get(interface_name)

        if stats:
            status = "UP" if stats.isup else "DOWN"
        else:
            status = "UNKNOWN"

        for address in addresses:

            if address.family == socket.AF_INET:

                ip = address.address
                netmask = address.netmask

                try:
                    network = ipaddress.IPv4Network(
                        f"{ip}/{netmask}",
                        strict=False
                    )

                    interface_data = {
                        "interface": interface_name,
                        "status": status,
                        "ip_address": ip,
                        "netmask": netmask,
                        "cidr_prefix": f"/{network.prefixlen}",
                        "network_address": str(network.network_address),
                        "broadcast_address": str(network.broadcast_address),
                        "total_addresses": network.num_addresses,
                        "private_ip": ipaddress.ip_address(ip).is_private
                    }

                    scan_data["interfaces"].append(interface_data)

                except ValueError:
                    print(
                        f"Could not process interface: {interface_name}"
                    )

    return scan_data


def display_results(scan_data):
    """Display scan results in the terminal."""

    print("=" * 70)
    print("       NETWORK SECURITY - ASSET DISCOVERY TOOL")
    print("=" * 70)

    print(f"\nScan Time: {scan_data['scan_time']}")
    print(f"Hostname: {scan_data['hostname']}")

    print("\nNETWORK INTERFACES")
    print("-" * 70)

    for interface in scan_data["interfaces"]:

        print(f"\nInterface: {interface['interface']}")
        print(f"  Status:            {interface['status']}")
        print(f"  IPv4 Address:      {interface['ip_address']}")
        print(f"  Netmask:           {interface['netmask']}")
        print(f"  CIDR Prefix:       {interface['cidr_prefix']}")
        print(f"  Network Address:   {interface['network_address']}")
        print(f"  Broadcast Address: {interface['broadcast_address']}")
        print(f"  Total Addresses:   {interface['total_addresses']}")
        print(f"  Private IP:        {interface['private_ip']}")

    print("\n" + "=" * 70)
    print("Network discovery completed successfully.")
    print("=" * 70)


def save_report(scan_data):
    """Save scan results as a JSON report."""

    report_folder = Path("reports")
    report_folder.mkdir(exist_ok=True)

    report_file = report_folder / "network_scan_report.json"

    with open(report_file, "w") as file:
        json.dump(scan_data, file, indent=4)

    print(f"\nReport saved successfully: {report_file}")


if __name__ == "__main__":

    scan_data = collect_network_information()

    display_results(scan_data)

    save_report(scan_data)