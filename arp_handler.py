from pox.core import core
import pox.openflow.libopenflow_01 as of
from pox.lib.packet import ethernet, arp

log = core.getLogger()

arp_table = {}

def _handle_PacketIn(event):
    packet = event.parsed
    arp_pkt = packet.find('arp')

    if arp_pkt:
        src_ip = arp_pkt.protosrc
        src_mac = arp_pkt.hwsrc
        dst_ip = arp_pkt.protodst

        # Learn mapping
        arp_table[src_ip] = src_mac
        log.info("Learned ARP: %s -> %s", src_ip, src_mac)

        # If destination known → reply
        if dst_ip in arp_table:
            dst_mac = arp_table[dst_ip]

            arp_reply = arp()
            arp_reply.opcode = arp.REPLY
            arp_reply.hwsrc = dst_mac
            arp_reply.protosrc = dst_ip
            arp_reply.hwdst = src_mac
            arp_reply.protodst = src_ip

            eth = ethernet()
            eth.type = ethernet.ARP_TYPE
            eth.src = dst_mac
            eth.dst = src_mac
            eth.payload = arp_reply

            msg = of.ofp_packet_out()
            msg.data = eth.pack()
            msg.actions.append(of.ofp_action_output(port=event.port))

            event.connection.send(msg)

def launch():
    core.openflow.addListenerByName("PacketIn", _handle_PacketIn)
    log.info("ARP Handler Loaded")
    