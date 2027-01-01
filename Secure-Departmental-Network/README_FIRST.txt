SECURE DEPARTMENTAL NETWORK - ONE-DAY STARTER PACKAGE

PROJECT APPROACH
1) Cisco Packet Tracer is the network simulator.
2) Python analyzes measurements recorded during Packet Tracer experiments.
3) Python does NOT automatically read Packet Tracer's internal simulation events.
   Enter observations from your actual tests into Python/measurements.csv.
4) Do not present demo data as experimental results.

TOPOLOGY
- Router: Cisco 2911, G0/0
- Switch: Cisco 2960, G0/1 uplink
- One Server-PT
- Six PCs
- VLAN 10 Administration: 192.168.10.0/24
- VLAN 20 Faculty:         192.168.20.0/24
- VLAN 30 Students:        192.168.30.0/24
- VLAN 40 Servers:         192.168.40.0/24

DEVICE ADDRESSES
Router gateways:
VLAN10 192.168.10.1
VLAN20 192.168.20.1
VLAN30 192.168.30.1
VLAN40 192.168.40.1

PCs:
Admin1 192.168.10.11 /24 GW 192.168.10.1
Admin2 192.168.10.12 /24 GW 192.168.10.1
Faculty1 192.168.20.21 /24 GW 192.168.20.1
Faculty2 192.168.20.22 /24 GW 192.168.20.1
Student1 192.168.30.31 /24 GW 192.168.30.1
Student2 192.168.30.32 /24 GW 192.168.30.1
Server 192.168.40.10 /24 GW 192.168.40.1

SWITCH PORTS
Fa0/1-2 Admin; Fa0/3-4 Faculty; Fa0/5-6 Students; Fa0/7 Server; G0/1 trunk to router.
Use copper straight-through cables.

PACKET TRACER SERVICE SETUP
On Server-PT > Desktop > IP Configuration: set server IP/mask/gateway above.
On Server-PT > Services:
- HTTP: On (HTTPS may be available; enable it if offered)
- FTP: On; create a test account with a password.
Note: Packet Tracer's built-in FTP and HTTP are not encrypted. SSH is encrypted.
Do not describe ordinary FTP as secure; demonstrate its access control separately.

PYTHON
Install Python 3 and matplotlib:
    python -m pip install matplotlib
Run from the Python folder:
    python main.py
Enter actual observations in measurements.csv first.
Output is written to Python/output/summary.csv and chart PNG files.

METRIC DEFINITIONS
Secure communication success rate (%) =
  successful secure attempts / total secure attempts * 100
Use only secure tests (e.g., SSH and HTTPS if enabled).

File transfer completion time (s) =
  elapsed time for the file-transfer test. Record the observed duration.

Average response time (ms) =
  arithmetic mean of measured request/response times.

Packet delivery ratio (%) =
  packets received / packets sent * 100

Communication overhead (%) =
  (total transmitted bytes - useful payload bytes) / useful payload bytes * 100
Ensure total bytes >= payload bytes and payload bytes > 0.

TRAFFIC CONDITIONS
Run repeated tests under low, medium and high load. Keep test method, file size,
number of attempts and observation window documented. Record actual results only.
