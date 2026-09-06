# Network Security Asset Discovery Tool

A Python-based network security tool designed to discover and analyze network interfaces on a local computer.

## Features

* Detects the system hostname
* Discovers available network interfaces
* Detects IPv4 addresses
* Displays interface status (UP/DOWN)
* Detects subnet masks
* Calculates CIDR prefixes
* Calculates network addresses
* Calculates broadcast addresses
* Identifies private IP addresses
* Generates a structured JSON scan report

## Technologies Used

* Python
* Socket
* ipaddress
* psutil
* JSON

## Project Structure

```text
01-network-scanner/
│
├── scanner.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── reports/
    └── network_scan_report.json
```

## Installation

Clone the repository:

```bash
git clone <repository-url>
```

Navigate to the project directory:

```bash
cd 01-network-scanner
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```bash
.\venv\Scripts\Activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the scanner:

```bash
python scanner.py
```

The tool displays network interface information and generates a JSON report inside the `reports` directory.

## Example Information Collected

* Interface name
* Interface status
* IPv4 address
* Netmask
* CIDR prefix
* Network address
* Broadcast address
* Total addresses
* Private IP status

## Disclaimer

This project is designed for educational purposes and for analyzing the network configuration of systems you own or are authorized to test.

## Author

Nurki Ali

Computer Science Student | Aspiring Network Security Professional
