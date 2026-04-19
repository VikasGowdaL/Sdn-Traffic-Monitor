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
- 1. Controller Startup
     <img width="1920" height="1080" alt="2" src="https://github.com/user-attachments/assets/5aa65e1a-0800-4834-852b-1f9c2dfaf809" />

- 2. Topology Running
     <img width="1920" height="1080" alt="3" src="https://github.com/user-attachments/assets/36b760c3-03cb-42ec-8b63-4760a4aabae4" />

- 3. Pingall
     <img width="1920" height="1080" alt="4" src="https://github.com/user-attachments/assets/cfa3dc4e-eaae-48ba-b3bd-e38f38fd6d78" />

- 4. Ping h1 to h2
     <img width="1920" height="1080" alt="5" src="https://github.com/user-attachments/assets/cb7eee83-a47b-4534-911b-f92d0661a1b4" />

- 5. Iperf Throughput
     <img width="1920" height="1080" alt="6" src="https://github.com/user-attachments/assets/cc3d3d39-4651-461f-bd31-7323f5628f03" />

- 6. Flow Table
     <img width="1920" height="1080" alt="7" src="https://github.com/user-attachments/assets/0747efae-6418-494d-9ea6-3594509f53b8" />

- 7. POX Flow Logs
     <img width="1920" height="1080" alt="8" src="https://github.com/user-attachments/assets/ddc78605-d0ec-44e8-a008-36a450f245e3" />

- 8. Traffic Report
     <img width="1920" height="1080" alt="9" src="https://github.com/user-attachments/assets/4e3b7841-4704-4125-a9aa-0be120744bec" />

## References
- https://mininet.org/overview/
- https://noxrepo.github.io/pox-doc/html/
- https://github.com/noxrepo/pox
