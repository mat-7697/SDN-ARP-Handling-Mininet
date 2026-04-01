# ARP Handling in SDN Networks

## Objective

To implement ARP request and reply handling using SDN controller (POX).

## Tools Used

* Mininet
* POX Controller
* OpenFlow

## Features

* ARP interception
* IP-MAC mapping
* ARP reply generation
* Reduced broadcast traffic

## Setup Steps

1. Start POX controller:
   ./pox.py forwarding.l2_learning misc.arp_handler

2. Run Mininet:
   sudo mn --topo single,3 --controller remote

3. Test:
   h1 ping h2

## Results

* Successful communication between hosts
* ARP handled by controller

## Screenshots

### Ping Test

![Ping](screenshots/ping.png)

### ARP Logs

![ARP](screenshots/arp_logs.png)

### Flow Table

![Flow](screenshots/flow_table.png)

### Iperf Result

![Iperf](screenshots/iperf.png)

