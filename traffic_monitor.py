"""
Traffic Monitoring and Statistics Collector
SDN Controller using POX
Collects and displays flow statistics (packet/byte counts)
with periodic monitoring and simple reports.
"""

from pox.core import core
from pox.lib.util import dpidToStr
import pox.openflow.libopenflow_01 as of
from pox.lib.recoco import Timer
import time

log = core.getLogger()

# Store stats per switch
stats_store = {}
report_data = []

class TrafficMonitor(object):

    def __init__(self, connection):
        self.connection = connection
        self.dpid = connection.dpid
        self.mac_to_port = {}
        stats_store[self.dpid] = {}

        # Listen to events
        connection.addListeners(self)

        # Install a default flow: send all unmatched packets to controller
        self._install_default_flow()

        log.info("TrafficMonitor active on switch %s", dpidToStr(self.dpid))

    def _install_default_flow(self):
        """Send all packets to controller by default (learning switch base)"""
        msg = of.ofp_flow_mod()
        msg.priority = 1
        msg.actions.append(of.ofp_action_output(port=of.OFPP_CONTROLLER))
        self.connection.send(msg)

    def _learn_and_forward(self, event):
        """Learn MAC addresses and install forwarding rules"""
        packet = event.parsed
        inport = event.port

        # Learn the source MAC
        self.mac_to_port[packet.src] = inport

        if packet.dst in self.mac_to_port:
            outport = self.mac_to_port[packet.dst]

            # Install a flow rule for this src->dst pair
            msg = of.ofp_flow_mod()
            msg.match = of.ofp_match.from_packet(packet, inport)
            msg.priority = 10
            msg.idle_timeout = 30
            msg.hard_timeout = 60
            msg.actions.append(of.ofp_action_output(port=outport))
            self.connection.send(msg)

            log.info("[FLOW INSTALLED] %s -> %s via port %d", 
                     packet.src, packet.dst, outport)

            # Forward this packet
            msg2 = of.ofp_packet_out()
            msg2.data = event.ofp
            msg2.actions.append(of.ofp_action_output(port=outport))
            self.connection.send(msg2)
        else:
            # Flood if destination unknown
            msg = of.ofp_packet_out()
            msg.data = event.ofp
            msg.actions.append(of.ofp_action_output(port=of.OFPP_FLOOD))
            self.connection.send(msg)

    def _request_stats(self):
        """Request flow statistics from the switch"""
        self.connection.send(of.ofp_stats_request(body=of.ofp_flow_stats_request()))

    def _handle_PacketIn(self, event):
        self._learn_and_forward(event)

    def _handle_FlowStatsReply(self, event):
        """Handle flow stats and display packet/byte counts"""
        timestamp = time.strftime("%H:%M:%S")
        print("\n" + "="*60)
        print(f"[{timestamp}] TRAFFIC REPORT — Switch {dpidToStr(self.dpid)}")
        print("="*60)

        total_packets = 0
        total_bytes = 0

        if not event.stats:
            print("  No active flows.")
        else:
            for i, flow in enumerate(event.stats):
                src = flow.match.dl_src
                dst = flow.match.dl_dst
                pkts = flow.packet_count
                byt = flow.byte_count
                total_packets += pkts
                total_bytes += byt

                print(f"  Flow {i+1}: {src} -> {dst}")
                print(f"    Packets : {pkts}")
                print(f"    Bytes   : {byt}")
                print(f"    Duration: {flow.duration_sec}s")
                print()

        print(f"  TOTAL Packets : {total_packets}")
        print(f"  TOTAL Bytes   : {total_bytes}")
        print("="*60)

        # Save for report
        report_data.append({
            "time": timestamp,
            "switch": dpidToStr(self.dpid),
            "total_packets": total_packets,
            "total_bytes": total_bytes
        })

        # Save report to file
        with open("/tmp/traffic_report.txt", "a") as f:
            f.write(f"[{timestamp}] Switch {dpidToStr(self.dpid)} | "
                    f"Packets: {total_packets} | Bytes: {total_bytes}\n")


class TrafficMonitorLauncher(object):

    def __init__(self):
        core.openflow.addListeners(self)
        # Poll stats every 10 seconds
        Timer(10, self._poll_stats, recurring=True)
        log.info("Traffic Monitor Controller started. Polling every 10s.")

    def _handle_ConnectionUp(self, event):
        log.info("Switch connected: %s", dpidToStr(event.dpid))
        TrafficMonitor(event.connection)

    def _poll_stats(self):
        """Request stats from all connected switches"""
        for con in core.openflow.connections:
            con.send(of.ofp_stats_request(body=of.ofp_flow_stats_request()))


def launch():
    core.registerNew(TrafficMonitorLauncher)
    log.info("Traffic Monitor Module Loaded.")
