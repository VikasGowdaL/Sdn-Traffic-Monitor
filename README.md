# SDN Traffic Monitoring and Statistics Collector

## Problem Statement
Build an SDN controller module using POX that collects and displays 
traffic statistics from OpenFlow switches. The system retrieves flow 
statistics, displays packet/byte counts, performs periodic monitoring 
every 10 seconds, and generates simple reports.

## Topology
- 1 OpenFlow Switch (s1)
- 4 Hosts: h1 (10.0.0.1), h2 (10.0.0.2), h3 (10.0.0.3), h4 (10.0.0.4)
- Controller: POX (port 6633)

## Setup/Execution Steps

### Prerequisites
- Ubuntu 20.04/22.04
- Mininet installed: sudo apt install mininet -y
- POX cloned: git clone https://github.com/noxrepo/pox

### Run
1. Copy traffic_monitor.py to pox/ext/
2. Terminal 1 - Start controller:
   cd pox && python3 pox.py log.level --DEBUG traffic_monitor
3. Terminal 2 - Start topology:
   sudo python3 topology.py
4. In Mininet CLI, run: pingall, iperf h1 h2

## Expected Output
- All hosts ping each other (0% packet loss)
- POX prints traffic report every 10s showing packet/byte counts per flow
- Flow tables visible via: sudo ovs-ofctl dump-flows s1
- Traffic report file at: /tmp/traffic_report.txt

## Test Scenarios
1. Normal forwarding: pingall -> 0% loss
2. Throughput: iperf h1 h2 -> shows Gbits/sec

## Proof of Execution
Screenshots included showing:
- Controller startup and flow installation logs
- pingall with 0% packet loss
- iperf throughput results
- Flow table dump with packet/byte counts
- Traffic report file

## References
- https://mininet.org/overview/
- https://noxrepo.github.io/pox-doc/html/
- https://github.com/noxrepo/pox
