"""
Generates Module 2.1 — Core Networking Concepts
Cybersecurity Engineer & Architect Training Protocol
"""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from docx_helper import DocumentBuilder


def generate():
    db = DocumentBuilder()

    db.add_title('Core Networking Concepts & Traffic Analysis')
    db.para('Module 2.1 \u2014 Networking Fundamentals for Security Engineers')
    db.para('')

    # ── Project Overview ─────────────────────────────────────────────────
    db.h1('Project Overview')

    db.h2('Scenario')
    db.para(
    'You have joined the infrastructure security team at NetWatch Labs, a cloud-native company '
    'running a microservices platform. A new junior developer accidentally misconfigured DNS '
    'and broke internal service discovery, and your team noticed suspicious traffic patterns '
    'during the outage. Your manager wants you to build a lab network that mirrors the production '
    'architecture, capture and analyze the traffic, then document how each networking layer works '
    'and where security controls apply. You will also configure NAT, a local DNS server, a reverse '
    'proxy, and harden NTP so the environment matches company standards.'
    )

    db.h2('Our Solution')
    db.para(
    'Rather than provisioning multiple VMs (which is slow and resource-intensive), you will use '
    'Linux network namespaces to build a fully isolated multi-node lab network on a single Ubuntu '
    'machine. Network namespaces give each simulated host its own network stack, routing table, '
    'and interfaces \u2014 the same primitives that Docker and Kubernetes use internally. You will '
    'run Wireshark captures across this virtual network, configure a real DNS server, set up NAT '
    'and DHCP, build an Nginx reverse proxy, and configure NTP with authentication.'
    )

    db.h2('About the Project')
    db.bullet('Environment: Ubuntu 22.04 LTS (single VM or bare metal, uses Linux network namespaces)')
    db.bullet('Tools: ip netns, Wireshark, tshark, bind9, isc-dhcp-server, nginx, haproxy, chrony')
    db.bullet('Difficulty: Intermediate')
    db.bullet('Focus: Network fundamentals, traffic analysis, DNS, NAT, load balancing, NTP security')
    db.bullet('Prerequisites: Module 1.1 (Linux Admin), Module 1.2 (Linux Hardening)')

    db.h2('Steps To Be Performed')
    db.numbered('Set up the lab environment and virtual network topology using Linux network namespaces')
    db.numbered('Explore the OSI and TCP/IP models through live packet captures with Wireshark and tshark')
    db.numbered('Analyze DNS resolution, HTTP, and HTTPS traffic layer by layer')
    db.numbered('Practice subnetting and configure routing between network segments')
    db.numbered('Configure NAT and a DHCP server')
    db.numbered('Stand up a local bind9 DNS server and configure DNS security')
    db.numbered('Configure Nginx as an L7 reverse proxy and HAProxy for L4 load balancing')
    db.numbered('Configure NTP with chrony and implement NTP authentication')
    db.numbered('Verify end-to-end connectivity and run traffic analysis scenarios')

    db.h2('Tools & Technologies Used')
    db.add_table(
    ['Tool / Technology', 'Purpose'],
    [
    ['ip netns / veth pairs', 'Linux network namespaces for isolated lab nodes'],
    ['Wireshark / tshark', 'GUI and CLI packet capture and analysis'],
    ['tcpdump', 'Lightweight packet capture for scripting'],
    ['bind9 (BIND DNS Server)', 'Authoritative DNS server for lab domain'],
    ['isc-dhcp-server', 'DHCP server for dynamic IP assignment'],
    ['iptables / nftables', 'NAT, packet filtering, and routing rules'],
    ['nginx', 'L7 HTTP reverse proxy and load balancer'],
    ['haproxy', 'L4/L7 load balancer for comparison'],
    ['chrony', 'NTP client/server with authentication support'],
    ['curl / dig / nslookup', 'HTTP, DNS, and network testing tools'],
    ['ss / netstat / ip route', 'Socket, port, and routing inspection'],
    ],
    )

    db.h2('Estimated Time & Cost')
    db.add_table(
    ['Item', 'Detail'],
    [
    ['Estimated Time', '3.5 hours'],
    ['Compute Cost', 'Free (local VM, single host)'],
    ['Cloud Services', 'None required'],
    ['Software', 'All free / open-source'],
    ],
    )

    db.h2('Lab Network Architecture')
    db.code_block([
    '+-----------------------------------------------------------------------+',
    '|                    NetWatch Labs \u2014 Virtual Lab Network                  |',
    '+-----------------------------------------------------------------------+',
    '|                                                                       |',
    '|  [ns-client]           [ns-router]           [ns-server]             |',
    '|  10.10.1.10/24  <----> 10.10.1.1/24          10.10.2.1/24           |',
    '|                        10.10.2.1/24    <----> 10.10.2.10/24         |',
    '|                                                                       |',
    '|  Namespace:         Namespace:             Namespace:                |',
    '|  - curl / dig       - NAT (iptables)       - nginx (reverse proxy)  |',
    '|  - Wireshark        - routing              - bind9 (DNS server)     |',
    '|    analysis         - DHCP server          - haproxy (LB)           |',
    '|                     - chrony (NTP)         - simple web apps        |',
    '|                                                                       |',
    '|  veth-c <=========> veth-r1  |  veth-r2 <=========> veth-s          |',
    '|       (virtual ethernet pairs \u2014 same as Docker networking)            |',
    '+-----------------------------------------------------------------------+',
    '|                                                                       |',
    '|  Host (default namespace): Wireshark, tshark, orchestration          |',
    '+-----------------------------------------------------------------------+',
    ])

    db.h2('Final Result')
    db.para(
    'By the end of this project you will have built a fully functional multi-segment virtual network '
    'from scratch. You will have captured and annotated real TCP/IP, DNS, HTTP, and HTTPS packet '
    'traces, configured working DNS resolution, NAT, DHCP, reverse proxying, and NTP, and be able '
    'to explain exactly what happens at each OSI layer for any given network transaction. These '
    'skills directly underpin cloud networking (VPCs, security groups, ALB/NLB) covered in later modules.'
    )

    # =====================================================================
    # SECTION 1 \u2014 Lab Environment Setup
    # =====================================================================
    db.h1('1. Lab Environment Setup')

    db.para(
    'Linux network namespaces are the foundation of Docker, Kubernetes, and modern cloud networking. '
    'Each namespace has its own network interfaces, routing table, and firewall rules, completely '
    'isolated from all others. Building with namespaces instead of multiple VMs saves setup time '
    'and teaches the same concepts used in production container platforms.'
    )

    db.h2('Step 1 \u2014 Install All Required Packages')
    db.code_block([
    'sudo apt update',
    'sudo apt install -y \\',
    '    wireshark tshark tcpdump \\',
    '    bind9 bind9utils bind9-doc \\',
    '    isc-dhcp-server \\',
    '    nginx haproxy \\',
    '    chrony \\',
    '    curl wget dnsutils net-tools \\',
    '    iproute2 iptables nftables \\',
    '    python3 python3-http.server 2>/dev/null || true',
    '',
    '# Allow non-root users to capture packets (log out and back in after this)',
    'sudo usermod -aG wireshark $USER',
    'sudo dpkg-reconfigure wireshark-common   # select "yes" when prompted',
    ])

    db.expected_output([
    'Reading package lists... Done',
    'Building dependency tree... Done',
    'The following NEW packages will be installed:',
    '  bind9 bind9-doc bind9utils chrony haproxy isc-dhcp-server nginx ...',
    '...',
    'Setting up wireshark (4.x.x) ...',
    'Setting up bind9 (1:9.x.x) ...',
    'Processing triggers for man-db ...',
    ])

    db.note('\U0001f4cc', 'If prompted about Wireshark capturing, select "Yes" to allow non-superusers to capture. You may need to log out and back in for the group change to take effect. Alternatively, prefix tshark commands with sudo.')

    db.h2('Step 2 \u2014 Create the Project Directory')
    db.code_block([
    'mkdir -p ~/netwatch-lab/{captures,configs,scripts,reports}',
    'cd ~/netwatch-lab',
    ])

    db.expected_output([
    '$ ls ~/netwatch-lab/',
    'captures/  configs/  reports/  scripts/',
    ])

    db.h2('Step 3 \u2014 Build the Virtual Network Topology')
    db.para('Create a setup script that builds the entire namespace-based lab network:')
    db.code_block([
    'cat > ~/netwatch-lab/scripts/setup_network.sh << \'BASHEOF\'',
    '#!/usr/bin/env bash',
    '# ============================================================',
    '# setup_network.sh \u2014 Build the NetWatch Labs virtual network',
    '# Creates 3 namespaces connected via veth pairs with routing',
    '# ============================================================',
    'set -euo pipefail',
    '',
    'echo "[*] Cleaning up any previous lab network..."',
    'ip netns del ns-client 2>/dev/null || true',
    'ip netns del ns-router 2>/dev/null || true',
    'ip netns del ns-server 2>/dev/null || true',
    '',
    'echo "[*] Creating network namespaces..."',
    'ip netns add ns-client',
    'ip netns add ns-router',
    'ip netns add ns-server',
    '',
    'echo "[*] Creating virtual ethernet (veth) pairs..."',
    '# veth pair between client and router',
    'ip link add veth-c   type veth peer name veth-r1',
    '# veth pair between router and server',
    'ip link add veth-r2  type veth peer name veth-s',
    '',
    'echo "[*] Assigning interfaces to namespaces..."',
    'ip link set veth-c  netns ns-client',
    'ip link set veth-r1 netns ns-router',
    'ip link set veth-r2 netns ns-router',
    'ip link set veth-s  netns ns-server',
    '',
    'echo "[*] Configuring IP addresses..."',
    '# Client namespace: 10.10.1.0/24 subnet',
    'ip netns exec ns-client  ip addr add 10.10.1.10/24 dev veth-c',
    'ip netns exec ns-client  ip link set veth-c up',
    'ip netns exec ns-client  ip link set lo up',
    '',
    '# Router namespace: gateway for both subnets',
    'ip netns exec ns-router  ip addr add 10.10.1.1/24 dev veth-r1',
    'ip netns exec ns-router  ip addr add 10.10.2.1/24 dev veth-r2',
    'ip netns exec ns-router  ip link set veth-r1 up',
    'ip netns exec ns-router  ip link set veth-r2 up',
    'ip netns exec ns-router  ip link set lo up',
    '',
    '# Server namespace: 10.10.2.0/24 subnet',
    'ip netns exec ns-server  ip addr add 10.10.2.10/24 dev veth-s',
    'ip netns exec ns-server  ip link set veth-s up',
    'ip netns exec ns-server  ip link set lo up',
    '',
    'echo "[*] Configuring default routes..."',
    '# Client routes all traffic through the router',
    'ip netns exec ns-client  ip route add default via 10.10.1.1',
    '# Server routes all traffic through the router',
    'ip netns exec ns-server  ip route add default via 10.10.2.1',
    '',
    'echo "[*] Enabling IP forwarding on router..."',
    'ip netns exec ns-router  sysctl -w net.ipv4.ip_forward=1 > /dev/null',
    '',
    'echo "[*] Verifying connectivity..."',
    'ip netns exec ns-client  ping -c 2 10.10.1.1   && echo "  [OK] Client -> Router"',
    'ip netns exec ns-client  ping -c 2 10.10.2.1   && echo "  [OK] Client -> Router (far side)"',
    'ip netns exec ns-client  ping -c 2 10.10.2.10  && echo "  [OK] Client -> Server"',
    '',
    'echo ""',
    'echo "[+] Lab network is ready!"',
    'echo "    Subnets:"',
    'echo "      Client  subnet: 10.10.1.0/24  (ns-client:  10.10.1.10)"',
    'echo "      Router  subnet: 10.10.1.0/24  (ns-router:  10.10.1.1)"',
    'echo "              subnet: 10.10.2.0/24  (ns-router:  10.10.2.1)"',
    'echo "      Server  subnet: 10.10.2.0/24  (ns-server:  10.10.2.10)"',
    'BASHEOF',
    '',
    'chmod +x ~/netwatch-lab/scripts/setup_network.sh',
    'sudo bash ~/netwatch-lab/scripts/setup_network.sh',
    ])

    db.expected_output([
    '[*] Cleaning up any previous lab network...',
    '[*] Creating network namespaces...',
    '[*] Creating virtual ethernet (veth) pairs...',
    '[*] Assigning interfaces to namespaces...',
    '[*] Configuring IP addresses...',
    '[*] Configuring default routes...',
    '[*] Enabling IP forwarding on router...',
    '[*] Verifying connectivity...',
    'PING 10.10.1.1 (10.10.1.1) 56(84) bytes of data.',
    '64 bytes from 10.10.1.1: icmp_seq=1 ttl=64 time=0.045 ms',
    '  [OK] Client -> Router',
    'PING 10.10.2.1 (10.10.2.1) 56(84) bytes of data.',
    '64 bytes from 10.10.2.1: icmp_seq=1 ttl=64 time=0.062 ms',
    '  [OK] Client -> Router (far side)',
    'PING 10.10.2.10 (10.10.2.10) 56(84) bytes of data.',
    '64 bytes from 10.10.2.10: icmp_seq=1 ttl=63 time=0.078 ms',
    '  [OK] Client -> Server',
    '',
    '[+] Lab network is ready!',
    '    Subnets:',
    '      Client  subnet: 10.10.1.0/24  (ns-client:  10.10.1.10)',
    '      Router  subnet: 10.10.1.0/24  (ns-router:  10.10.1.1)',
    '              subnet: 10.10.2.0/24  (ns-router:  10.10.2.1)',
    '      Server  subnet: 10.10.2.0/24  (ns-server:  10.10.2.10)',
    ])

    db.h2('Step 4 \u2014 Verify the Network Topology')
    db.code_block([
    '# List all namespaces',
    'ip netns list',
    '',
    '# Show routing table in each namespace',
    'echo "=== Client routing table ==="',
    'sudo ip netns exec ns-client ip route',
    '',
    'echo "=== Router routing table ==="',
    'sudo ip netns exec ns-router ip route',
    '',
    'echo "=== Server routing table ==="',
    'sudo ip netns exec ns-server ip route',
    '',
    '# Show interfaces in each namespace',
    'echo "=== Client interfaces ==="',
    'sudo ip netns exec ns-client ip addr',
    ])

    db.expected_output([
    'ns-server (id: 2)',
    'ns-router (id: 1)',
    'ns-client (id: 0)',
    '',
    '=== Client routing table ===',
    'default via 10.10.1.1 dev veth-c',
    '10.10.1.0/24 dev veth-c proto kernel scope link src 10.10.1.10',
    '',
    '=== Router routing table ===',
    '10.10.1.0/24 dev veth-r1 proto kernel scope link src 10.10.1.1',
    '10.10.2.0/24 dev veth-r2 proto kernel scope link src 10.10.2.1',
    '',
    '=== Server routing table ===',
    'default via 10.10.2.1 dev veth-s',
    '10.10.2.0/24 dev veth-s proto kernel scope link src 10.10.2.10',
    '',
    '=== Client interfaces ===',
    '1: lo: <LOOPBACK,UP,LOWER_UP> ... state UNKNOWN ...',
    '    inet 127.0.0.1/8 scope host lo',
    '2: veth-c@if3: <BROADCAST,MULTICAST,UP,LOWER_UP> ... state UP ...',
    '    inet 10.10.1.10/24 scope global veth-c',
    ])

    db.note('\U0001f4a1', 'Everything you just built is exactly how Docker creates container networks. When Docker creates a container, it creates a network namespace, a veth pair, assigns an IP, and sets a default route through the docker0 bridge. Run "ip netns list" after starting a Docker container to see this in action.')

    db.summary_list([
    'Installed all required networking tools including Wireshark, bind9, nginx, haproxy, and chrony',
    'Created 3 isolated Linux network namespaces: ns-client, ns-router, ns-server',
    'Connected namespaces with virtual ethernet (veth) pairs',
    'Configured IP addresses and default routes across two subnets (10.10.1.0/24 and 10.10.2.0/24)',
    'Enabled IP forwarding on ns-router to allow inter-subnet routing',
    ])

    # =====================================================================
    # SECTION 2 \u2014 OSI Model & Packet Capture with Wireshark
    # =====================================================================
    db.h1('2. OSI Model & Traffic Analysis with Wireshark')

    db.para(
    'The OSI model provides a framework for understanding where each networking component operates '
    'and where security controls apply. In this section you will capture live traffic across the '
    'virtual network and examine each protocol at its OSI layer.'
    )

    db.h2('Step 1 \u2014 The OSI Model: Security Engineer\'s Reference')
    db.add_table(
    ['Layer', 'Name', 'Protocols', 'Security Controls', 'Devices'],
    [
    ['7', 'Application', 'HTTP, HTTPS, DNS, SMTP, SSH', 'WAF, API gateway, DLP', 'Proxy, ADC'],
    ['6', 'Presentation', 'TLS/SSL, JPEG, MPEG', 'TLS encryption, certificate validation', 'N/A'],
    ['5', 'Session', 'NetBIOS, RPC, SQL sessions', 'Session tokens, timeouts', 'N/A'],
    ['4', 'Transport', 'TCP, UDP', 'Stateful firewall, port filtering', 'Firewall'],
    ['3', 'Network', 'IP, ICMP, OSPF, BGP', 'ACLs, routing policy, IPSec', 'Router'],
    ['2', 'Data Link', 'Ethernet, 802.11, ARP', 'VLANs, port security, 802.1X', 'Switch'],
    ['1', 'Physical', 'Cables, fiber, radio', 'Physical access control', 'Hub, NIC'],
    ],
    )

    db.note('\U0001f4cc', 'As a security engineer, you need to know which layer each attack targets. SQL injection is Layer 7. SYN floods are Layer 4. ARP spoofing is Layer 2. Each layer requires different defenses, and understanding this mapping is essential for designing security architecture.')

    db.h2('Step 2 \u2014 Start a Web Server in the Server Namespace')
    db.code_block([
    '# Start a simple HTTP server in ns-server (background)',
    'sudo ip netns exec ns-server bash -c \\',
    '    "echo \'<h1>NetWatch Labs Server</h1><p>Hello from 10.10.2.10</p>\' > /tmp/index.html && \\',
    '     python3 -m http.server 8080 --directory /tmp &" 2>/dev/null',
    '',
    '# Verify it is running',
    'sudo ip netns exec ns-server ss -tlnp | grep 8080',
    '',
    '# Test it from the client namespace',
    'sudo ip netns exec ns-client curl -s http://10.10.2.10:8080/',
    ])

    db.expected_output([
    '# From ss -tlnp:',
    'LISTEN  0  5  10.10.2.10:8080  0.0.0.0:*  users:(("python3",pid=12345,fd=3))',
    '',
    '# From curl:',
    '<h1>NetWatch Labs Server</h1><p>Hello from 10.10.2.10</p>',
    ])

    db.h2('Step 3 \u2014 Capture Traffic with tshark (CLI Wireshark)')
    db.para('Open two terminals. In Terminal 1, start the packet capture:')
    db.code_block([
    '# Terminal 1: Capture traffic on the client-side veth interface',
    '# The veth-r1 interface in the host (before moving to ns-router) captures',
    '# all traffic between client and router',
    '',
    '# First, find the interface name',
    'ip link show | grep -E "veth|@"',
    '',
    '# Start capture on the veth interface visible in the host namespace',
    '# (Run this as root or with wireshark group membership)',
    'sudo tshark -i veth-r1 -w ~/netwatch-lab/captures/lab_traffic.pcap \\',
    '    -f "host 10.10.1.10 or host 10.10.2.10" &',
    'CAPTURE_PID=$!',
    'echo "Capture started, PID: $CAPTURE_PID"',
    ])

    db.expected_output([
    'Capture started, PID: 54321',
    'Capturing on \'veth-r1\'',
    ])

    db.para('In Terminal 2, generate traffic from the client:')
    db.code_block([
    '# Terminal 2: Generate HTTP traffic from client to server',
    'echo "--- Test 1: ICMP (ping) ---"',
    'sudo ip netns exec ns-client ping -c 4 10.10.2.10',
    '',
    'echo "--- Test 2: HTTP request ---"',
    'sudo ip netns exec ns-client curl -v http://10.10.2.10:8080/ 2>&1',
    '',
    'echo "--- Test 3: DNS query (to public resolver) ---"',
    'sudo ip netns exec ns-client dig @8.8.8.8 google.com 2>/dev/null || \\',
    '    echo "DNS to external not available yet (NAT not configured)"',
    '',
    '# Stop capture after generating traffic',
    'sudo kill $CAPTURE_PID 2>/dev/null || pkill tshark',
    ])

    db.expected_output([
    '--- Test 1: ICMP (ping) ---',
    'PING 10.10.2.10 (10.10.2.10) 56(84) bytes of data.',
    '64 bytes from 10.10.2.10: icmp_seq=1 ttl=63 time=0.072 ms',
    '...',
    '4 packets transmitted, 4 received, 0% packet loss',
    '',
    '--- Test 2: HTTP request ---',
    '*   Trying 10.10.2.10:8080...',
    '* Connected to 10.10.2.10 (10.10.2.10) port 8080',
    '> GET / HTTP/1.1',
    '> Host: 10.10.2.10:8080',
    '< HTTP/1.0 200 OK',
    '< Content-type: text/html',
    '<h1>NetWatch Labs Server</h1><p>Hello from 10.10.2.10</p>',
    '',
    '--- Test 3: DNS query (to public resolver) ---',
    'DNS to external not available yet (NAT not configured)',
    ])

    db.h2('Step 4 \u2014 Analyze the Capture with tshark')
    db.code_block([
    '# Read and display the capture',
    'sudo tshark -r ~/netwatch-lab/captures/lab_traffic.pcap',
    '',
    '# Display only TCP traffic with summary',
    'sudo tshark -r ~/netwatch-lab/captures/lab_traffic.pcap \\',
    '    -Y "tcp" -T fields \\',
    '    -e frame.number -e ip.src -e ip.dst -e tcp.srcport -e tcp.dstport -e tcp.flags.str',
    '',
    '# Show only the TCP three-way handshake',
    'echo "=== TCP Three-Way Handshake ==="',
    'sudo tshark -r ~/netwatch-lab/captures/lab_traffic.pcap \\',
    '    -Y "tcp.flags.syn==1 or tcp.flags.ack==1 and tcp.flags.syn==0" \\',
    '    -T fields -e frame.number -e ip.src -e tcp.srcport -e ip.dst -e tcp.dstport -e tcp.flags.str \\',
    '    | head -10',
    '',
    '# Show HTTP request and response',
    'echo "=== HTTP Traffic ==="',
    'sudo tshark -r ~/netwatch-lab/captures/lab_traffic.pcap -Y "http"',
    ])

    db.expected_output([
    '# From tshark -r (full capture):',
    '  1   0.000000  10.10.1.10 -> 10.10.2.10  ICMP Echo (ping) request',
    '  2   0.000123  10.10.2.10 -> 10.10.1.10  ICMP Echo (ping) reply',
    '  ...',
    '  9   0.500000  10.10.1.10 -> 10.10.2.10  TCP  [SYN]',
    ' 10   0.500050  10.10.2.10 -> 10.10.1.10  TCP  [SYN, ACK]',
    ' 11   0.500080  10.10.1.10 -> 10.10.2.10  TCP  [ACK]',
    ' 12   0.500100  10.10.1.10 -> 10.10.2.10  HTTP GET / HTTP/1.1',
    ' 13   0.500200  10.10.2.10 -> 10.10.1.10  HTTP/1.0 200 OK',
    '',
    '# From TCP fields display:',
    'frame  ip.src       ip.dst       srcport  dstport  flags',
    '9      10.10.1.10   10.10.2.10   45678    8080     ··········S·',
    '10     10.10.2.10   10.10.1.10   8080     45678    ·····A····S·',
    '11     10.10.1.10   10.10.2.10   45678    8080     ·····A······',
    '',
    '# From HTTP display:',
    '12  10.10.1.10 -> 10.10.2.10  HTTP  GET / HTTP/1.1',
    '13  10.10.2.10 -> 10.10.1.10  HTTP  HTTP/1.0 200 OK  (text/html)',
    ])

    db.h2('Step 5 \u2014 Examine the TCP Three-Way Handshake')
    db.para('The three-way handshake is the foundation of all TCP connections. Every SSH, HTTP, HTTPS, and database connection starts this way:')
    db.add_table(
    ['Step', 'Direction', 'Flags', 'Purpose'],
    [
    ['1 \u2014 SYN', 'Client -> Server', 'SYN', 'Client initiates connection, sends initial sequence number'],
    ['2 \u2014 SYN-ACK', 'Server -> Client', 'SYN, ACK', 'Server acknowledges and sends its own sequence number'],
    ['3 \u2014 ACK', 'Client -> Server', 'ACK', 'Client acknowledges, connection is established'],
    ['DATA', 'Bidirectional', 'PSH, ACK', 'Application data is exchanged'],
    ['FIN/RST', 'Either direction', 'FIN or RST', 'Connection teardown (graceful or abrupt)'],
    ],
    )

    db.code_block([
    '# Capture a fresh connection and display detailed TCP info',
    '# Terminal 1:',
    'sudo tshark -i veth-r1 -Y "tcp" \\',
    '    -T fields -e frame.number -e ip.src -e ip.dst \\',
    '    -e tcp.srcport -e tcp.dstport -e tcp.flags.str -e tcp.seq -e tcp.ack &',
    '',
    '# Terminal 2:',
    'sudo ip netns exec ns-client curl -s http://10.10.2.10:8080/ > /dev/null',
    '',
    '# Stop capture',
    'pkill tshark',
    ])

    db.expected_output([
    'frame  ip.src       ip.dst       srcport  dstport  flags         seq   ack',
    '1      10.10.1.10   10.10.2.10   49152    8080     ··········S·  0     0',
    '2      10.10.2.10   10.10.1.10   8080     49152    ·····A····S·  0     1',
    '3      10.10.1.10   10.10.2.10   49152    8080     ·····A······  1     1',
    '4      10.10.1.10   10.10.2.10   49152    8080     ·····AP·····  1     1',
    '5      10.10.2.10   10.10.1.10   8080     49152    ·····A······  1     78',
    '6      10.10.2.10   10.10.1.10   8080     49152    ·····AP·····  1     78',
    '7      10.10.1.10   10.10.2.10   49152    8080     ·····A···F··  78    52',
    ])

    db.note('\U0001f512', 'A SYN flood attack sends millions of SYN packets without completing the handshake, exhausting server connection tables. Defenses include SYN cookies (enabled in the Linux kernel by default: sysctl net.ipv4.tcp_syncookies=1), connection rate limiting, and upstream scrubbing.')

    db.h2('Step 6 \u2014 Open Capture in Wireshark (GUI)')
    db.code_block([
    '# If you have a desktop environment, open the capture in Wireshark GUI',
    'wireshark ~/netwatch-lab/captures/lab_traffic.pcap &',
    '',
    '# Key Wireshark filters to practice:',
    '# tcp.flags.syn == 1              -- Show SYN packets (connections being established)',
    '# http                            -- Show all HTTP traffic',
    '# dns                             -- Show DNS queries and responses',
    '# ip.addr == 10.10.1.10           -- Filter by IP address',
    '# tcp.port == 80 or tcp.port == 443  -- Filter by port',
    '# frame contains "password"       -- Search for a string in any packet',
    ])

    db.summary_list([
    'Mapped all 7 OSI layers to specific protocols, security controls, and attack types',
    'Captured live traffic using tshark across the virtual lab network',
    'Analyzed TCP three-way handshake frames showing SYN, SYN-ACK, and ACK flags',
    'Inspected HTTP requests and responses in plaintext within the capture',
    'Opened captures in Wireshark GUI for visual analysis',
    ])

    # =====================================================================
    # SECTION 3 \u2014 DNS Resolution
    # =====================================================================
    db.h1('3. DNS Resolution & Local DNS Server')

    db.para(
    'DNS is one of the most critical \u2014 and most attacked \u2014 protocols in any network. '
    'Understanding how DNS resolution works, how to run your own DNS server, and how to '
    'protect against DNS-based attacks is a core skill for any security engineer.'
    )

    db.h2('Step 1 \u2014 Understand DNS Resolution Flow')
    db.add_table(
    ['Step', 'Who', 'What Happens'],
    [
    ['1', 'Client', 'Checks /etc/hosts and local cache first'],
    ['2', 'Client', 'Sends query to configured resolver (e.g., 8.8.8.8)'],
    ['3', 'Recursive resolver', 'Checks its own cache; if miss, queries root servers'],
    ['4', 'Root servers', 'Refers resolver to TLD nameservers (e.g., .com TLD)'],
    ['5', 'TLD nameservers', 'Refers resolver to authoritative nameservers for the domain'],
    ['6', 'Authoritative NS', 'Returns the actual A/AAAA/MX/etc record'],
    ['7', 'Recursive resolver', 'Caches the response with TTL, returns to client'],
    ['8', 'Client', 'Receives IP, initiates TCP connection'],
    ],
    )

    db.h2('Step 2 \u2014 Capture and Analyze a Real DNS Query')
    db.code_block([
    '# Terminal 1: Capture only DNS traffic (UDP port 53)',
    'sudo tshark -i veth-r1 -f "udp port 53" \\',
    '    -T fields -e frame.number -e ip.src -e ip.dst \\',
    '    -e dns.qry.name -e dns.resp.addr -e dns.flags.response &',
    '',
    '# Terminal 2: Perform a DNS lookup (requires NAT configured in Section 5)',
    '# For now, use dig directly from the host namespace',
    'dig google.com @8.8.8.8',
    '',
    'pkill tshark',
    '',
    '# Use dig to understand the full DNS response structure',
    'dig google.com @8.8.8.8 +all',
    '',
    '# Trace the full recursive resolution path',
    'dig +trace google.com',
    ])

    db.expected_output([
    '# From dig google.com @8.8.8.8:',
    '; <<>> DiG 9.18.x <<>> google.com @8.8.8.8',
    ';; global options: +cmd',
    ';; Got answer:',
    ';; ->>HEADER<<- opcode: QUERY, status: NOERROR, id: 34567',
    ';; flags: qr rd ra; QUERY: 1, ANSWER: 1, AUTHORITY: 0',
    '',
    ';; ANSWER SECTION:',
    'google.com.       300  IN  A  142.250.80.46',
    '',
    ';; Query time: 12 msec',
    ';; SERVER: 8.8.8.8#53(8.8.8.8)',
    '',
    '# From dig +trace (shows the full recursive path):',
    '.                  518400  IN  NS  a.root-servers.net.',
    'com.               172800  IN  NS  a.gtld-servers.net.',
    'google.com.        172800  IN  NS  ns1.google.com.',
    'google.com.        300     IN  A   142.250.80.46',
    ])

    db.h2('Step 3 \u2014 Configure a Local bind9 DNS Server')
    db.para('Set up bind9 as an authoritative DNS server for the lab domain "netwatch.lab":')
    db.code_block([
    '# Back up the default bind9 config',
    'sudo cp /etc/bind/named.conf.local /etc/bind/named.conf.local.backup',
    '',
    '# Create the zone configuration',
    'cat <<EOF | sudo tee /etc/bind/named.conf.local',
    '// NetWatch Labs \u2014 Local DNS Zone Configuration',
    '',
    '// Forward zone: netwatch.lab',
    'zone "netwatch.lab" {',
    '    type master;',
    '    file "/etc/bind/zones/db.netwatch.lab";',
    '    allow-query { any; };',
    '};',
    '',
    '// Reverse zone for 10.10.0.0/16',
    'zone "10.10.in-addr.arpa" {',
    '    type master;',
    '    file "/etc/bind/zones/db.10.10";',
    '    allow-query { any; };',
    '};',
    'EOF',
    ])

    db.code_block([
    '# Create the zones directory',
    'sudo mkdir -p /etc/bind/zones',
    '',
    '# Create the forward zone file',
    'cat <<EOF | sudo tee /etc/bind/zones/db.netwatch.lab',
    '; NetWatch Lab Forward Zone File',
    '$TTL    300',
    '@       IN  SOA     ns1.netwatch.lab. admin.netwatch.lab. (',
    '                    2026031401  ; Serial (YYYYMMDDnn)',
    '                    3600        ; Refresh',
    '                    1800        ; Retry',
    '                    604800      ; Expire',
    '                    300 )       ; Negative Cache TTL',
    ';',
    '@       IN  NS      ns1.netwatch.lab.',
    ';',
    '; A Records',
    'ns1         IN  A   10.10.2.10',
    'router      IN  A   10.10.1.1',
    'client      IN  A   10.10.1.10',
    'server      IN  A   10.10.2.10',
    'web         IN  A   10.10.2.10',
    'proxy       IN  A   10.10.2.10',
    ';',
    '; CNAME Records',
    'api         IN  CNAME   web.netwatch.lab.',
    ';',
    '; TXT Record (SPF-style security annotation)',
    '@       IN  TXT     "v=spf1 ip4:10.10.0.0/16 -all"',
    'EOF',
    ])

    db.code_block([
    '# Create the reverse zone file',
    'cat <<EOF | sudo tee /etc/bind/zones/db.10.10',
    '; NetWatch Lab Reverse Zone File',
    '$TTL    300',
    '@       IN  SOA     ns1.netwatch.lab. admin.netwatch.lab. (',
    '                    2026031401  ; Serial',
    '                    3600        ; Refresh',
    '                    1800        ; Retry',
    '                    604800      ; Expire',
    '                    300 )       ; Negative Cache TTL',
    ';',
    '@       IN  NS      ns1.netwatch.lab.',
    ';',
    '; PTR Records (reverse lookups)',
    '1.1     IN  PTR     router.netwatch.lab.',
    '10.1    IN  PTR     client.netwatch.lab.',
    '1.2     IN  PTR     router.netwatch.lab.',
    '10.2    IN  PTR     server.netwatch.lab.',
    'EOF',
    ])

    db.h2('Step 4 \u2014 Configure bind9 Security Options')
    db.code_block([
    '# Add security options to named.conf.options',
    'cat <<EOF | sudo tee /etc/bind/named.conf.options',
    'options {',
    '    directory "/var/cache/bind";',
    '',
    '    // Allow queries only from our lab network',
    '    allow-query { 127.0.0.1; 10.10.0.0/16; };',
    '',
    '    // Disable recursive queries from outside (prevents DNS amplification)',
    '    allow-recursion { 127.0.0.1; 10.10.0.0/16; };',
    '',
    '    // Disable zone transfers to unauthorized servers (prevents zone enumeration)',
    '    allow-transfer { none; };',
    '',
    '    // Hide version number (prevents fingerprinting)',
    '    version "Not disclosed";',
    '',
    '    // Disable DNS response rate limiting bypass',
    '    dnssec-validation auto;',
    '',
    '    // Forward unknown queries to upstream resolvers',
    '    forwarders {',
    '        8.8.8.8;',
    '        1.1.1.1;',
    '    };',
    '    forward only;',
    '',
    '    listen-on { 127.0.0.1; 10.10.2.10; };',
    '    listen-on-v6 { none; };',
    '};',
    'EOF',
    ])

    db.expected_output([
    '# Each cat <<EOF | sudo tee ... command will echo the file contents back.',
    '# Verify each file was written by checking the echoed output matches',
    '# the configuration you entered above.',
    ])

    db.h2('Step 5 \u2014 Start and Test the DNS Server')
    db.code_block([
    '# Validate the configuration',
    'sudo named-checkconf',
    'sudo named-checkzone netwatch.lab /etc/bind/zones/db.netwatch.lab',
    'sudo named-checkzone 10.10.in-addr.arpa /etc/bind/zones/db.10.10',
    '',
    '# Restart bind9',
    'sudo systemctl restart bind9',
    'sudo systemctl status bind9',
    '',
    '# Test forward resolution',
    'echo "=== Forward DNS Lookups ==="',
    'dig web.netwatch.lab @127.0.0.1',
    'dig api.netwatch.lab @127.0.0.1',
    '',
    '# Test reverse resolution',
    'echo "=== Reverse DNS Lookup ==="',
    'dig -x 10.10.2.10 @127.0.0.1',
    '',
    '# Test from the server namespace (bind is listening on 10.10.2.10)',
    'sudo ip netns exec ns-server dig web.netwatch.lab @10.10.2.10',
    ])

    db.expected_output([
    '# From named-checkconf (no output = success):',
    '$ sudo named-checkconf',
    '(no output means configuration is valid)',
    '',
    '# From named-checkzone:',
    'zone netwatch.lab/IN: loaded serial 2026031401',
    'OK',
    'zone 10.10.in-addr.arpa/IN: loaded serial 2026031401',
    'OK',
    '',
    '# From systemctl status bind9:',
    '\u25cf named.service - BIND Domain Name Server',
    '     Active: active (running) since ...',
    '',
    '# From dig web.netwatch.lab @127.0.0.1:',
    ';; ANSWER SECTION:',
    'web.netwatch.lab.     300  IN  A  10.10.2.10',
    '',
    '# From dig api.netwatch.lab @127.0.0.1:',
    ';; ANSWER SECTION:',
    'api.netwatch.lab.     300  IN  CNAME  web.netwatch.lab.',
    'web.netwatch.lab.     300  IN  A      10.10.2.10',
    '',
    '# From dig -x 10.10.2.10 @127.0.0.1:',
    ';; ANSWER SECTION:',
    '10.2.10.10.in-addr.arpa.  300  IN  PTR  server.netwatch.lab.',
    ])

    db.add_table(
    ['DNS Record Type', 'Purpose', 'Example'],
    [
    ['A', 'Maps hostname to IPv4 address', 'web.netwatch.lab -> 10.10.2.10'],
    ['AAAA', 'Maps hostname to IPv6 address', 'web.netwatch.lab -> ::1'],
    ['CNAME', 'Alias pointing to another hostname', 'api -> web.netwatch.lab'],
    ['PTR', 'Reverse lookup (IP to hostname)', '10.10.2.10 -> server.netwatch.lab'],
    ['MX', 'Mail server for a domain', 'netwatch.lab -> mail.netwatch.lab'],
    ['TXT', 'Free-form text (SPF, DKIM, verification)', '"v=spf1 ip4:10.10.0.0/16 -all"'],
    ['NS', 'Nameserver for a zone', 'netwatch.lab -> ns1.netwatch.lab'],
    ['SOA', 'Start of Authority \u2014 zone metadata', 'Serial, refresh, expiry timers'],
    ],
    )

    db.summary_list([
    'Traced the full DNS resolution path from client through recursive and authoritative servers',
    'Captured and analyzed DNS query/response packets with tshark',
    'Configured bind9 as an authoritative DNS server for the netwatch.lab domain',
    'Created forward and reverse zone files with A, CNAME, PTR, NS, and TXT records',
    'Hardened bind9: restricted queries, disabled zone transfers, hidden version string',
    ])

    # =====================================================================
    # SECTION 4 \u2014 Subnetting & Routing
    # =====================================================================
    db.h1('4. Subnetting & Routing')

    db.para(
    'Subnetting is the practice of dividing an IP address space into smaller, isolated network '
    'segments. Security engineers use subnetting to isolate sensitive systems, implement the '
    'principle of least privilege at the network level, and control traffic flow between zones.'
    )

    db.h2('Step 1 \u2014 Subnetting Reference')
    db.add_table(
    ['CIDR', 'Subnet Mask', 'Hosts', 'Network', 'Broadcast', 'Security Use Case'],
    [
    ['/8', '255.0.0.0', '16,777,214', '10.0.0.0', '10.255.255.255', 'Large internal network range'],
    ['/16', '255.255.0.0', '65,534', '10.10.0.0', '10.10.255.255', 'Site or large segment'],
    ['/24', '255.255.255.0', '254', '10.10.1.0', '10.10.1.255', 'Typical VLAN or subnet'],
    ['/25', '255.255.255.128', '126', '10.10.1.0', '10.10.1.127', 'Split a /24 in half'],
    ['/26', '255.255.255.192', '62', '10.10.1.0', '10.10.1.63', 'Small workgroup subnet'],
    ['/27', '255.255.255.224', '30', '10.10.1.0', '10.10.1.31', 'DMZ or small server cluster'],
    ['/30', '255.255.255.252', '2', '10.10.1.0', '10.10.1.3', 'Point-to-point link between routers'],
    ['/32', '255.255.255.255', '1', 'N/A', 'N/A', 'Single host route, firewall rules'],
    ],
    )

    db.h2('Step 2 \u2014 Subnetting Exercise: Plan the NetWatch Network')
    db.para('Design the network segmentation for a production environment:')
    db.code_block([
    '# NetWatch Labs Production Network Plan',
    '# Base network: 10.10.0.0/16',
    '',
    '# Zone 1: DMZ (public-facing services)',
    '#   Subnet: 10.10.1.0/24',
    '#   Hosts:  10.10.1.1  - 10.10.1.254',
    '#   Use:    Web servers, reverse proxies, load balancers',
    '',
    '# Zone 2: Application tier',
    '#   Subnet: 10.10.2.0/24',
    '#   Hosts:  10.10.2.1  - 10.10.2.254',
    '#   Use:    API servers, microservices',
    '',
    '# Zone 3: Data tier (most restricted)',
    '#   Subnet: 10.10.3.0/24',
    '#   Hosts:  10.10.3.1  - 10.10.3.254',
    '#   Use:    Databases, secret stores, message queues',
    '',
    '# Zone 4: Management',
    '#   Subnet: 10.10.4.0/27  (only 30 hosts needed)',
    '#   Hosts:  10.10.4.1  - 10.10.4.30',
    '#   Use:    Bastion hosts, monitoring, CI/CD agents',
    '',
    '# Calculate usable hosts for each zone',
    'python3 -c "',
    'import ipaddress',
    'zones = [',
    '    (\"DMZ\", \"10.10.1.0/24\"),',
    '    (\"Application\", \"10.10.2.0/24\"),',
    '    (\"Data\", \"10.10.3.0/24\"),',
    '    (\"Management\", \"10.10.4.0/27\"),',
    ']',
    'for name, cidr in zones:',
    '    net = ipaddress.IPv4Network(cidr)',
    '    print(f\"  {name:<14} {cidr:<18} Hosts: {net.num_addresses - 2}\")',
    '"',
    ])

    db.expected_output([
    '  DMZ            10.10.1.0/24       Hosts: 254',
    '  Application    10.10.2.0/24       Hosts: 254',
    '  Data           10.10.3.0/24       Hosts: 254',
    '  Management     10.10.4.0/27       Hosts: 30',
    ])

    db.h2('Step 3 \u2014 Add a Third Subnet and Configure Static Routes')
    db.para('Extend the lab to include a third network to practice routing:')
    db.code_block([
    '# Add a management namespace',
    'sudo ip netns add ns-mgmt',
    '',
    '# Create a veth pair for management network',
    'sudo ip link add veth-m type veth peer name veth-r3',
    'sudo ip link set veth-m  netns ns-mgmt',
    'sudo ip link set veth-r3 netns ns-router',
    '',
    '# Configure addresses',
    'sudo ip netns exec ns-mgmt   ip addr add 10.10.4.10/27 dev veth-m',
    'sudo ip netns exec ns-mgmt   ip link set veth-m up',
    'sudo ip netns exec ns-mgmt   ip link set lo up',
    'sudo ip netns exec ns-mgmt   ip route add default via 10.10.4.1',
    '',
    'sudo ip netns exec ns-router ip addr add 10.10.4.1/27 dev veth-r3',
    'sudo ip netns exec ns-router ip link set veth-r3 up',
    '',
    '# Test routing across all three subnets',
    'sudo ip netns exec ns-client ping -c 2 10.10.4.10 && echo "Client -> Mgmt: OK"',
    'sudo ip netns exec ns-mgmt   ping -c 2 10.10.2.10 && echo "Mgmt -> Server: OK"',
    ])

    db.expected_output([
    'PING 10.10.4.10 (10.10.4.10) 56(84) bytes of data.',
    '64 bytes from 10.10.4.10: icmp_seq=1 ttl=63 time=0.065 ms',
    '64 bytes from 10.10.4.10: icmp_seq=2 ttl=63 time=0.058 ms',
    'Client -> Mgmt: OK',
    '',
    'PING 10.10.2.10 (10.10.2.10) 56(84) bytes of data.',
    '64 bytes from 10.10.2.10: icmp_seq=1 ttl=63 time=0.070 ms',
    '64 bytes from 10.10.2.10: icmp_seq=2 ttl=63 time=0.062 ms',
    'Mgmt -> Server: OK',
    ])

    db.h2('Step 4 \u2014 Examine the Routing Table')
    db.code_block([
    '# Display the router\'s routing table',
    'sudo ip netns exec ns-router ip route',
    '',
    '# Expected output:',
    '# 10.10.1.0/24 dev veth-r1 proto kernel scope link src 10.10.1.1',
    '# 10.10.2.0/24 dev veth-r2 proto kernel scope link src 10.10.2.1',
    '# 10.10.4.0/27 dev veth-r3 proto kernel scope link src 10.10.4.1',
    '',
    '# Trace the path from client to server',
    'sudo ip netns exec ns-client traceroute 10.10.2.10 2>/dev/null || \\',
    '    sudo apt install -y traceroute && sudo ip netns exec ns-client traceroute 10.10.2.10',
    ])

    db.expected_output([
    '# Router routing table now shows all 3 subnets:',
    '10.10.1.0/24 dev veth-r1 proto kernel scope link src 10.10.1.1',
    '10.10.2.0/24 dev veth-r2 proto kernel scope link src 10.10.2.1',
    '10.10.4.0/27 dev veth-r3 proto kernel scope link src 10.10.4.1',
    '',
    '# Traceroute from client to server:',
    'traceroute to 10.10.2.10 (10.10.2.10), 30 hops max, 60 byte packets',
    ' 1  10.10.1.1 (10.10.1.1)  0.045 ms  0.030 ms  0.025 ms',
    ' 2  10.10.2.10 (10.10.2.10)  0.078 ms  0.065 ms  0.060 ms',
    ])

    db.add_table(
    ['Routing Concept', 'Description', 'Security Implication'],
    [
    ['Default route (0.0.0.0/0)', 'Send all unknown traffic here', 'Controls what can reach the internet'],
    ['Static route', 'Manually configured route for a subnet', 'Explicit control over traffic paths'],
    ['Routing table', 'List of known networks and next-hops', 'Determines reachability between segments'],
    ['Longest prefix match', 'More specific route wins over general', 'Specific host routes (/32) override subnet routes'],
    ['Black hole route', 'Route to null0 to drop traffic', 'Used to block botnets and malicious IPs'],
    ],
    )

    db.summary_list([
    'Practiced CIDR subnetting calculations and mapped zones to security tiers',
    'Designed a 4-zone network segmentation plan (DMZ, App, Data, Management)',
    'Added a third /27 management subnet to the lab network',
    'Examined routing tables and traced packets across multiple hops',
    ])

    # =====================================================================
    # SECTION 5 \u2014 NAT & DHCP
    # =====================================================================
    db.h1('5. NAT & DHCP Configuration')

    db.para(
    'Network Address Translation (NAT) allows private IP addresses to communicate with the internet '
    'by masquerading traffic behind a public IP. DHCP automates IP address assignment. Both are '
    'fundamental to every corporate and cloud network.'
    )

    db.h2('Step 1 \u2014 Understand NAT Types')
    db.add_table(
    ['NAT Type', 'How It Works', 'Use Case'],
    [
    ['SNAT (Source NAT)', 'Replaces source IP before routing outbound', 'Outbound internet access from private network'],
    ['MASQUERADE', 'SNAT where outbound IP is auto-detected', 'Dynamic IP addresses (home routers, most cloud NAT)'],
    ['DNAT (Dest NAT)', 'Replaces destination IP before routing inbound', 'Port forwarding, exposing internal services'],
    ['PAT (Port NAT)', 'Maps multiple internal hosts to one external IP+port', 'Home/office internet sharing (most common type)'],
    ['1:1 NAT', 'One private IP maps to one public IP', 'Servers that need a dedicated public IP'],
    ],
    )

    db.h2('Step 2 \u2014 Configure NAT on the Router Namespace')
    db.para('Configure iptables masquerade NAT so the client namespace can reach the internet via the router:')
    db.code_block([
    '# Enable NAT (masquerade) on the router namespace',
    '# This makes ns-router act like a home router / cloud NAT gateway',
    'sudo ip netns exec ns-router bash -c \\',
    '    "iptables -t nat -A POSTROUTING -o veth-r1 -j MASQUERADE"',
    '',
    '# Allow forwarded traffic (stateful tracking)',
    'sudo ip netns exec ns-router bash -c \\',
    '    "iptables -A FORWARD -m state --state RELATED,ESTABLISHED -j ACCEPT"',
    'sudo ip netns exec ns-router bash -c \\',
    '    "iptables -A FORWARD -j ACCEPT"',
    '',
    '# Verify NAT rules are in place',
    'sudo ip netns exec ns-router iptables -t nat -L -v -n',
    ])

    db.expected_output([
    '# From iptables -t nat -L -v -n:',
    'Chain PREROUTING (policy ACCEPT 0 packets, 0 bytes)',
    ' pkts bytes target     prot opt in     out     source       destination',
    '',
    'Chain POSTROUTING (policy ACCEPT 0 packets, 0 bytes)',
    ' pkts bytes target     prot opt in     out     source       destination',
    '    0     0 MASQUERADE  all  --  *      veth-r1  0.0.0.0/0    0.0.0.0/0',
    ])

    db.h2('Step 3 \u2014 Configure Port Forwarding (DNAT)')
    db.para('Forward external port 80 on the router to the web server on the server namespace:')
    db.code_block([
    '# DNAT: Forward traffic arriving at router:8080 to server:8080',
    'sudo ip netns exec ns-router bash -c \\',
    '    "iptables -t nat -A PREROUTING -p tcp --dport 8080 \\',
    '     -j DNAT --to-destination 10.10.2.10:8080"',
    '',
    '# Test port forwarding from the client namespace through the router',
    'sudo ip netns exec ns-client curl -s http://10.10.1.1:8080/',
    '# Should return the HTML from the server at 10.10.2.10:8080',
    '',
    '# Display all NAT rules',
    'sudo ip netns exec ns-router iptables -t nat -L -n -v --line-numbers',
    ])

    db.expected_output([
    '# From curl (port forwarding through router):',
    '<h1>NetWatch Labs Server</h1><p>Hello from 10.10.2.10</p>',
    '',
    '# From iptables -t nat -L -n -v --line-numbers:',
    'Chain PREROUTING (policy ACCEPT)',
    'num  pkts bytes target  prot opt in  out  source    destination',
    '1       1    60 DNAT    tcp  --  *   *    0.0.0.0/0 0.0.0.0/0  tcp dpt:8080 to:10.10.2.10:8080',
    '',
    'Chain POSTROUTING (policy ACCEPT)',
    'num  pkts bytes target      prot opt in  out     source    destination',
    '1       2   120 MASQUERADE  all  --  *   veth-r1 0.0.0.0/0 0.0.0.0/0',
    ])

    db.h2('Step 4 \u2014 Capture NAT in Action with tshark')
    db.code_block([
    '# Terminal 1: Capture on client side (see original source IP)',
    'sudo tshark -i veth-r1 -f "tcp port 8080" -c 20 \\',
    '    -T fields -e ip.src -e ip.dst -e tcp.srcport -e tcp.dstport &',
    '',
    '# Terminal 1b: Also capture on server side (see translated IP)',
    'sudo tshark -i veth-r2 -f "tcp port 8080" -c 20 \\',
    '    -T fields -e ip.src -e ip.dst -e tcp.srcport -e tcp.dstport &',
    '',
    '# Terminal 2: Send a request through the NAT',
    'sudo ip netns exec ns-client curl -s http://10.10.1.1:8080/',
    '',
    '# Compare the source IPs:',
    '# - On veth-r1 (client side):  source = 10.10.1.10  (original client IP)',
    '# - On veth-r2 (server side):  source = 10.10.2.1   (router IP, after masquerade)',
    'pkill tshark 2>/dev/null || true',
    ])

    db.expected_output([
    '# On veth-r1 (client side) \u2014 original source IP:',
    '10.10.1.10   10.10.1.1   49200  8080',
    '10.10.1.1    10.10.1.10  8080   49200',
    '',
    '# On veth-r2 (server side) \u2014 NAT-translated source IP:',
    '10.10.2.1    10.10.2.10  49200  8080    <-- source is now 10.10.2.1 (router)',
    '10.10.2.10   10.10.2.1   8080   49200',
    '',
    '# Notice: client IP 10.10.1.10 was replaced with router IP 10.10.2.1',
    '# This is MASQUERADE NAT in action.',
    ])

    db.note('\U0001f4a1', 'This is exactly how AWS NAT Gateway works. Instances in private subnets have no public IP; the NAT Gateway replaces their source IP with its elastic IP before the packet leaves to the internet. The NAT table tracks the mapping to return responses to the right instance.')

    db.h2('Step 5 \u2014 Configure a DHCP Server')
    db.para('Configure isc-dhcp-server to hand out addresses on the 10.10.1.0/24 subnet:')
    db.code_block([
    '# Configure the DHCP server',
    'cat <<EOF | sudo tee /etc/dhcp/dhcpd.conf',
    '# NetWatch Labs DHCP Server Configuration',
    '',
    'default-lease-time 600;',
    'max-lease-time 7200;',
    '',
    'subnet 10.10.1.0 netmask 255.255.255.0 {',
    '    range 10.10.1.100 10.10.1.200;',
    '    option routers 10.10.1.1;',
    '    option subnet-mask 255.255.255.0;',
    '    option domain-name "netwatch.lab";',
    '    option domain-name-servers 10.10.2.10;',
    '    option broadcast-address 10.10.1.255;',
    '',
    '    # Static reservation for the client namespace',
    '    host ns-client {',
    '        hardware ethernet 00:00:00:00:01:10;',
    '        fixed-address 10.10.1.10;',
    '    }',
    '}',
    'EOF',
    '',
    '# Configure DHCP to listen on the host veth interface',
    'sudo sed -i \'s/INTERFACESv4=""/INTERFACESv4="veth-r1"/\' /etc/default/isc-dhcp-server 2>/dev/null || true',
    ])

    db.note('\U0001f512', 'DHCP is a common attack vector. DHCP starvation attacks flood the server with fake requests to exhaust the IP pool, and rogue DHCP servers can hand out a malicious gateway and DNS server to redirect traffic. Defenses: DHCP snooping on managed switches, rate limiting, and 802.1X port authentication.')

    db.summary_list([
    'Configured iptables MASQUERADE NAT on the router namespace for outbound traffic',
    'Set up DNAT port forwarding to expose the internal server through the router',
    'Captured and compared traffic on both sides of the NAT to observe IP translation',
    'Configured a DHCP server with a dynamic range and a static reservation',
    'Understood DHCP security risks: starvation, rogue DHCP, and mitigations',
    ])

    # =====================================================================
    # SECTION 6 \u2014 Load Balancers & Reverse Proxies
    # =====================================================================
    db.h1('6. Load Balancers & Reverse Proxies')

    db.para(
    'Load balancers and reverse proxies are critical security components, not just performance tools. '
    'They provide TLS termination, hide backend topology, enforce rate limiting, and act as the first '
    'line of defense for web applications.'
    )

    db.h2('Step 1 \u2014 L4 vs L7: Key Differences')
    db.add_table(
    ['Feature', 'L4 Load Balancer', 'L7 Load Balancer / Reverse Proxy'],
    [
    ['OSI Layer', 'Layer 4 (Transport \u2014 TCP/UDP)', 'Layer 7 (Application \u2014 HTTP/HTTPS)'],
    ['Sees', 'IP + Port only', 'Full HTTP headers, URLs, cookies, body'],
    ['TLS termination', 'Pass-through only (TCP proxy)', 'Yes \u2014 can inspect and re-encrypt'],
    ['Routing decisions', 'IP, port, protocol', 'URL path, host header, cookies, headers'],
    ['SSL offloading', 'No', 'Yes \u2014 backends receive plain HTTP'],
    ['Header injection', 'No', 'Yes \u2014 X-Forwarded-For, X-Real-IP'],
    ['Examples', 'HAProxy (TCP mode), AWS NLB', 'Nginx, HAProxy (HTTP mode), AWS ALB, Traefik'],
    ['Performance', 'Very fast (no parsing)', 'Slightly slower (parses HTTP)'],
    ['Security features', 'Basic', 'WAF, rate limiting, auth, rewrites'],
    ],
    )

    db.h2('Step 2 \u2014 Start Multiple Backend Servers')
    db.para('Create two backend services to simulate a load-balanced application:')
    db.code_block([
    '# Create two distinct response pages',
    'sudo ip netns exec ns-server bash -c \\',
    '    "echo \'<h1>Backend Server 1 (Port 8081)</h1>\' > /tmp/app1.html && \\',
    '     python3 -m http.server 8081 --directory /tmp &"',
    '',
    'sudo ip netns exec ns-server bash -c \\',
    '    "echo \'<h1>Backend Server 2 (Port 8082)</h1>\' > /tmp/app2.html && \\',
    '     python3 -m http.server 8082 --directory /tmp &"',
    '',
    '# Verify both are running',
    'sudo ip netns exec ns-server ss -tlnp | grep -E "808[12]"',
    ])

    db.expected_output([
    '# From ss -tlnp:',
    'LISTEN  0  5  10.10.2.10:8081  0.0.0.0:*  users:(("python3",pid=23456,fd=3))',
    'LISTEN  0  5  10.10.2.10:8082  0.0.0.0:*  users:(("python3",pid=23457,fd=3))',
    ])

    db.h2('Step 3 \u2014 Configure Nginx as an L7 Reverse Proxy')
    db.code_block([
    '# Create the Nginx configuration for L7 reverse proxying',
    'cat <<EOF | sudo tee /etc/nginx/sites-available/netwatch-proxy',
    '# NetWatch Labs \u2014 Nginx L7 Reverse Proxy Configuration',
    '',
    'upstream netwatch_backends {',
    '    # Round-robin load balancing (default)',
    '    server 10.10.2.10:8081;',
    '    server 10.10.2.10:8082;',
    '',
    '    # Health check interval',
    '    keepalive 16;',
    '}',
    '',
    'server {',
    '    listen 80;',
    '    server_name proxy.netwatch.lab;',
    '',
    '    # Security headers',
    '    add_header X-Frame-Options DENY;',
    '    add_header X-Content-Type-Options nosniff;',
    '    add_header X-XSS-Protection "1; mode=block";',
    '',
    '    # Hide Nginx version (security hardening)',
    '    server_tokens off;',
    '',
    '    # L7 routing: /api/ goes to a specific path',
    '    location /api/ {',
    '        proxy_pass http://netwatch_backends/app2.html;',
    '        proxy_set_header Host $host;',
    '        proxy_set_header X-Real-IP $remote_addr;',
    '        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;',
    '    }',
    '',
    '    # Default: proxy all traffic to backend pool',
    '    location / {',
    '        proxy_pass http://netwatch_backends;',
    '        proxy_set_header Host $host;',
    '        proxy_set_header X-Real-IP $remote_addr;',
    '        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;',
    '        proxy_connect_timeout 5s;',
    '        proxy_read_timeout 30s;',
    '    }',
    '',
    '    # Block common attack patterns (basic WAF rules)',
    '    location ~* (eval\\(|base64_decode|UNION.*SELECT|<script) {',
    '        return 403;',
    '    }',
    '}',
    'EOF',
    '',
    '# Enable the site',
    'sudo ln -sf /etc/nginx/sites-available/netwatch-proxy /etc/nginx/sites-enabled/',
    'sudo rm -f /etc/nginx/sites-enabled/default',
    '',
    '# Test and reload Nginx',
    'sudo nginx -t && sudo systemctl reload nginx',
    ])

    db.expected_output([
    'nginx: the configuration file /etc/nginx/nginx.conf syntax is ok',
    'nginx: configuration file /etc/nginx/nginx.conf test is successful',
    ])

    db.h2('Step 4 \u2014 Test the L7 Reverse Proxy')
    db.code_block([
    '# Test basic proxying from the client namespace',
    'sudo ip netns exec ns-client curl -s http://10.10.2.10/app1.html',
    '',
    '# Test URL-based routing',
    'echo "--- Default route (load balanced) ---"',
    'sudo ip netns exec ns-client curl -s http://10.10.2.10/app1.html',
    '',
    'echo "--- /api/ route (routes to app2) ---"',
    'sudo ip netns exec ns-client curl -s http://10.10.2.10/api/',
    '',
    '# Test that X-Forwarded-For is being set',
    'echo "--- Headers from proxy ---"',
    'sudo ip netns exec ns-client curl -s -D - http://10.10.2.10/ | head -20',
    '',
    '# Test WAF rule (should return 403)',
    'echo "--- WAF block test (should be 403) ---"',
    'sudo ip netns exec ns-client curl -s -o /dev/null -w "%{http_code}" \\',
    '    "http://10.10.2.10/?q=<script>alert(1)</script>"',
    ])

    db.expected_output([
    '# Default route (load balanced):',
    '<h1>Backend Server 1 (Port 8081)</h1>',
    '',
    '# /api/ route (routes to app2):',
    '<h1>Backend Server 2 (Port 8082)</h1>',
    '',
    '# Headers from proxy (note the security headers):',
    'HTTP/1.1 200 OK',
    'X-Frame-Options: DENY',
    'X-Content-Type-Options: nosniff',
    'X-XSS-Protection: 1; mode=block',
    'Content-Type: text/html',
    '...',
    '',
    '# WAF block test:',
    '403    <-- Nginx blocked the XSS pattern!',
    ])

    db.h2('Step 5 \u2014 Configure HAProxy for L4 Load Balancing')
    db.code_block([
    '# Back up the default HAProxy config',
    'sudo cp /etc/haproxy/haproxy.cfg /etc/haproxy/haproxy.cfg.backup',
    '',
    '# Create an L4 TCP load balancer config on port 9090',
    'cat <<EOF | sudo tee /etc/haproxy/haproxy.cfg',
    'global',
    '    log /dev/log    local0',
    '    chroot /var/lib/haproxy',
    '    stats socket /run/haproxy/admin.sock mode 660 level admin expose-fd listeners',
    '    maxconn 2000',
    '    user haproxy',
    '    group haproxy',
    '    daemon',
    '',
    'defaults',
    '    log     global',
    '    timeout connect 5s',
    '    timeout client  30s',
    '    timeout server  30s',
    '',
    '# L4 TCP Load Balancer (blind forwarding \u2014 no HTTP parsing)',
    'frontend tcp_frontend',
    '    bind *:9090',
    '    mode tcp',
    '    default_backend tcp_backends',
    '',
    'backend tcp_backends',
    '    mode tcp',
    '    balance roundrobin',
    '    server backend1 10.10.2.10:8081 check',
    '    server backend2 10.10.2.10:8082 check',
    '',
    '# HAProxy Stats Page (for monitoring)',
    'frontend stats',
    '    bind *:8404',
    '    mode http',
    '    stats enable',
    '    stats uri /stats',
    '    stats refresh 10s',
    '    stats auth admin:NetWatchAdmin123',
    'EOF',
    '',
    '# Start HAProxy',
    'sudo systemctl restart haproxy',
    'sudo systemctl status haproxy',
    ])

    db.expected_output([
    '# From systemctl status haproxy:',
    '\u25cf haproxy.service - HAProxy Load Balancer',
    '     Active: active (running) since ...',
    '     Main PID: 34567 (haproxy)',
    ])

    db.h2('Step 6 \u2014 Test L4 vs L7 Behavior Differences')
    db.code_block([
    '# Test L4 HAProxy (port 9090) - TCP mode',
    'echo "--- L4 Load Balancer (HAProxy TCP mode) ---"',
    'sudo ip netns exec ns-client curl -s http://10.10.2.10:9090/app1.html',
    '',
    '# Compare: L4 cannot route by URL path, all traffic is TCP-forwarded',
    'echo ""',
    'echo "--- L7 URL routing attempt via L4 (same result regardless of path) ---"',
    'sudo ip netns exec ns-client curl -s http://10.10.2.10:9090/api/',
    '',
    '# Check HAProxy stats page',
    'curl -u admin:NetWatchAdmin123 http://localhost:8404/stats',
    ])

    db.expected_output([
    '# L4 Load Balancer (HAProxy TCP mode):',
    '<h1>Backend Server 1 (Port 8081)</h1>',
    '  (next request might show Backend Server 2 due to round-robin)',
    '',
    '# L7 URL routing attempt via L4 (same result regardless of path):',
    '<h1>Backend Server 2 (Port 8082)</h1>',
    '  (L4 cannot route by URL \u2014 it blindly forwards TCP, so /api/',
    '   gets the same round-robin behavior as any other path)',
    ])

    db.note('\U0001f512', 'In AWS: NLB (Network Load Balancer) is L4 \u2014 it cannot inspect HTTP. ALB (Application Load Balancer) is L7 \u2014 it can route by path, host header, and headers, and supports WAF integration. In Azure: Azure Load Balancer is L4, Application Gateway is L7.')

    db.summary_list([
    'Configured Nginx as an L7 reverse proxy with URL-based routing, security headers, and basic WAF rules',
    'Set up HAProxy in TCP mode as an L4 load balancer for comparison',
    'Tested URL path routing (works at L7, not at L4) to understand the key difference',
    'Enabled HAProxy stats dashboard for real-time monitoring',
    'Observed X-Forwarded-For header injection and how backend servers see client IPs',
    ])

    # =====================================================================
    # SECTION 7 \u2014 NTP Security
    # =====================================================================
    db.h1('7. NTP & Time Synchronization Security')

    db.para(
    'Accurate time synchronization is a security requirement, not just an operational one. '
    'Many security systems \u2014 TLS certificates, Kerberos authentication, JWT tokens, log correlation, '
    'and audit trails \u2014 depend on accurate, synchronized clocks. An attacker who can manipulate '
    'a system\'s time can forge log entries, bypass certificate validity checks, and break authentication.'
    )

    db.h2('Step 1 \u2014 Why NTP Security Matters')
    db.add_table(
    ['Attack / Risk', 'Consequence', 'Mitigation'],
    [
    ['NTP amplification (DDoS)', 'Monlist command abused to amplify traffic 20x+', 'Disable monlist; use chrony (blocks by default)'],
    ['Time spoofing', 'Forge timestamps, bypass cert expiry, break Kerberos', 'NTP authentication (symmetric keys or NTS)'],
    ['Man-in-the-middle', 'Attacker shifts time gradually to bypass auth', 'NTS (NTP over TLS) or signed NTP responses'],
    ['Rogue NTP server', 'Points clients at attacker-controlled time source', 'Whitelist NTP servers; use authenticated pools'],
    ['Clock skew > 5 min', 'Kerberos authentication fails; TLS issues', 'Monitor clock drift; alert on large corrections'],
    ],
    )

    db.h2('Step 2 \u2014 Install and Configure chrony')
    db.code_block([
    '# chrony is installed; verify it\'s running',
    'sudo systemctl status chronyd',
    '',
    '# Back up the default config',
    'sudo cp /etc/chrony/chrony.conf /etc/chrony/chrony.conf.backup',
    ])

    db.code_block([
    '# Create a hardened chrony configuration',
    'cat <<EOF | sudo tee /etc/chrony/chrony.conf',
    '# NetWatch Labs \u2014 Hardened NTP Configuration (chrony)',
    '',
    '# Use authenticated NTP servers from the NTP Pool Project',
    '# In production, use internal NTP servers or servers from your cloud provider',
    'pool 0.ubuntu.pool.ntp.org iburst',
    'pool 1.ubuntu.pool.ntp.org iburst',
    'pool 2.ubuntu.pool.ntp.org iburst',
    '',
    '# Allow the local server to become a stratum-10 server',
    '# if it loses connectivity to external NTP servers',
    'local stratum 10',
    '',
    '# Only allow NTP client queries from our lab subnets',
    '# (configures this host as an NTP server for the lab)',
    'allow 10.10.0.0/16',
    '',
    '# Reject queries from hosts not in the allow list',
    'deny all',
    '',
    '# Log clock drift and corrections',
    'logdir /var/log/chrony',
    'log measurements statistics tracking',
    '',
    '# Step the clock if offset is more than 1 second at startup',
    '# (prevents gradual drift from being exploited)',
    'makestep 1 3',
    '',
    '# Record the measured drift of the system clock',
    'driftfile /var/lib/chrony/drift',
    '',
    '# Security: Disable hardware timestamp (prevents NTP amplification via response spoofing)',
    '# cmdallow 127.0.0.1',
    '# bindcmdaddress 127.0.0.1',
    '',
    '# Maximum distance from root NTP server',
    'maxdistance 1.5',
    'EOF',
    '',
    '# Restart chrony',
    'sudo systemctl restart chronyd',
    'sudo systemctl status chronyd',
    ])

    db.expected_output([
    '# From systemctl status chronyd:',
    '\u25cf chronyd.service - chrony, an NTP client/server',
    '     Active: active (running) since ...',
    '     Main PID: 45678 (chronyd)',
    ])

    db.h2('Step 3 \u2014 Monitor NTP Synchronization')
    db.code_block([
    '# Check synchronization sources',
    'chronyc sources -v',
    '',
    '# Check current tracking (clock offset, RMS offset, frequency)',
    'chronyc tracking',
    '',
    '# Check that clients can query our NTP server',
    'chronyc clients',
    '',
    '# Display NTP statistics',
    'chronyc sourcestats',
    ])

    db.expected_output([
    '# From chronyc sources -v:',
    '  .-- Source mode  \'^\' = server, \'=\' = peer, \'#\' = local clock.',
    ' / .- Source state \'*\' = current best, \'+\' = combined,',
    '| /               \'-\' = not combined, \'x\' = may be in error.',
    '||                                                 .- xxxx [ yyyy ] +/- zzzz',
    '||      Reachability register (octal) -.           |  xxxx = adjusted offset,',
    '||      Log2(Polling interval) --.      |          |  yyyy = measured offset,',
    '||                                \\     |          |  zzzz = estimated error.',
    '||                                 |    |           \\',
    'MS Name/IP address         Stratum Poll Reach LastRx Last sample',
    '===============================================================================',
    '^* ntp1.ubuntu.pool.ntp.org     2   6   377    34   +125us[ +180us] +/-  25ms',
    '^+ ntp2.ubuntu.pool.ntp.org     2   6   377    35   -230us[ -175us] +/-  30ms',
    '',
    '# From chronyc tracking:',
    'Reference ID    : A1B2C3D4 (ntp1.ubuntu.pool.ntp.org)',
    'Stratum         : 3',
    'Ref time (UTC)  : Fri Mar 14 12:00:00 2026',
    'System time     : 0.000000125 seconds fast of NTP time',
    'Last offset     : +0.000000180 seconds',
    'RMS offset      : 0.000000250 seconds',
    'Frequency       : 1.234 ppm slow',
    'Leap status     : Normal',
    ])

    db.para('Understanding the chronyc tracking output:')
    db.add_table(
    ['Field', 'Meaning', 'Alert Threshold'],
    [
    ['System time', 'Offset from NTP source', 'Alert if > 100ms'],
    ['RMS offset', 'Average measurement error', 'Alert if > 100ms'],
    ['Frequency', 'Clock rate error (ppm)', 'Alert if > 100 ppm'],
    ['Stratum', 'Hops from reference clock (1=GPS)', 'Alert if > 5'],
    ['Leap status', 'Normal / Insert second / Delete second', 'Alert if not "Normal"'],
    ],
    )

    db.h2('Step 4 \u2014 Configure NTP Client in ns-client Namespace')
    db.code_block([
    '# Configure the client namespace to use our host as NTP server',
    '# (The host IP as seen from the ns-client namespace is 10.10.1.1 via the router)',
    '',
    '# Install chrony in the namespace context',
    'sudo ip netns exec ns-client bash -c \\',
    '    "chronyc -h 127.0.0.1 makestep 2>/dev/null || echo \'chrony not available in namespace\'"',
    '',
    '# Verify time is synchronized on the host',
    'timedatectl status',
    '',
    '# Check NTP service status',
    'timedatectl show --property=NTPSynchronized',
    ])

    db.expected_output([
    '# From timedatectl status:',
    '               Local time: Fri 2026-03-14 12:00:00 UTC',
    '           Universal time: Fri 2026-03-14 12:00:00 UTC',
    '                 RTC time: Fri 2026-03-14 12:00:00',
    '                Time zone: UTC (UTC, +0000)',
    'System clock synchronized: yes',
    '              NTP service: active',
    '          RTC in local TZ: no',
    '',
    '# From timedatectl show --property=NTPSynchronized:',
    'NTPSynchronized=yes',
    ])

    db.h2('Step 5 \u2014 Capture and Analyze NTP Traffic')
    db.code_block([
    '# Capture NTP traffic (UDP port 123)',
    'sudo tshark -i any -f "udp port 123" -c 10 \\',
    '    -T fields -e frame.time -e ip.src -e ip.dst \\',
    '    -e ntp.stratum -e ntp.rootdelay -e ntp.flags.mode \\',
    '    2>/dev/null',
    ])

    db.expected_output([
    '# NTP traffic capture (UDP port 123):',
    'frame.time                    ip.src         ip.dst          stratum  rootdelay  mode',
    'Mar 14, 2026 12:00:01.123     10.10.1.10     91.189.89.198   0        0.000      3 (client)',
    'Mar 14, 2026 12:00:01.145     91.189.89.198  10.10.1.10      2        0.015      4 (server)',
    'Mar 14, 2026 12:00:05.200     10.10.1.10     91.189.91.157   0        0.000      3 (client)',
    'Mar 14, 2026 12:00:05.225     91.189.91.157  10.10.1.10      2        0.012      4 (server)',
    '',
    '# mode 3 = client request, mode 4 = server response',
    '# stratum 0 in request = unspecified, stratum 2 in response = two hops from reference clock',
    ])

    db.summary_list([
    'Understood why time synchronization is a security requirement (TLS, Kerberos, JWT, logs)',
    'Configured chrony with restricted access, logging, and makestep protection',
    'Verified NTP synchronization with chronyc sources and tracking commands',
    'Captured NTP packets and examined stratum and offset fields',
    'Documented NTP-based attack vectors and their mitigations',
    ])

    # =====================================================================
    # SECTION 8 \u2014 HTTP vs HTTPS Comparison
    # =====================================================================
    db.h1('8. HTTP vs HTTPS Traffic Comparison')

    db.para(
    'One of the most important lessons in networking security is demonstrating, with captured '
    'packets, why encryption matters. In this section you will compare plaintext HTTP with '
    'encrypted HTTPS traffic side by side.'
    )

    db.h2('Step 1 \u2014 Capture Plaintext HTTP (Simulate Credential Theft)')
    db.code_block([
    '# Create a simulated login form response',
    'cat > /tmp/login.html << \'EOF\'',
    '<form action="/login" method="POST">',
    '  <input name="username" value="admin">',
    '  <input name="password" value="SuperSecret123!">',
    '  <button type="submit">Login</button>',
    '</form>',
    'EOF',
    '',
    '# Terminal 1: Start capturing on the virtual interface',
    'sudo tshark -i veth-r1 -f "tcp port 8080" \\',
    '    -Y "http" \\',
    '    -T fields -e ip.src -e ip.dst -e http.request.method \\',
    '    -e http.request.uri -e http.file_data &',
    '',
    '# Terminal 2: Simulate a login POST request',
    'sudo ip netns exec ns-client curl -s -X POST \\',
    '    -d "username=admin&password=SuperSecret123!" \\',
    '    http://10.10.2.10:8080/login',
    '',
    'sleep 2 && pkill tshark 2>/dev/null || true',
    '',
    '# You will see the password in PLAINTEXT in the tshark output!',
    '# This is why HTTP should never be used for authentication.',
    ])

    db.expected_output([
    '# tshark output showing plaintext credentials:',
    'ip.src       ip.dst       method  uri     file_data',
    '10.10.1.10   10.10.2.10   POST    /login  username=admin&password=SuperSecret123!',
    '',
    '# ^^^ THE PASSWORD IS FULLY VISIBLE IN PLAINTEXT!',
    '# Anyone with access to this network segment can read it.',
    ])

    db.note('\U0001f512', 'The capture above shows the password in plaintext. Any attacker on the same network segment \u2014 or any router between client and server \u2014 can read HTTP traffic trivially. This is why HTTPS is mandatory for any login, API, or sensitive data transfer.')

    db.h2('Step 2 \u2014 Enable HTTPS on Nginx with a Self-Signed Certificate')
    db.code_block([
    '# Generate a self-signed TLS certificate for testing',
    'sudo openssl req -x509 -nodes -days 365 -newkey rsa:2048 \\',
    '    -keyout /etc/nginx/ssl/netwatch.key \\',
    '    -out /etc/nginx/ssl/netwatch.crt \\',
    '    -subj "/C=US/ST=Lab/L=NetWatch/O=NetWatch Labs/CN=proxy.netwatch.lab" \\',
    '    2>/dev/null || \\',
    '    (sudo mkdir -p /etc/nginx/ssl && \\',
    '     sudo openssl req -x509 -nodes -days 365 -newkey rsa:2048 \\',
    '         -keyout /etc/nginx/ssl/netwatch.key \\',
    '         -out /etc/nginx/ssl/netwatch.crt \\',
    '         -subj "/C=US/ST=Lab/L=NetWatch/O=NetWatch Labs/CN=proxy.netwatch.lab")',
    '',
    '# Add HTTPS to the Nginx config',
    'cat <<EOF | sudo tee -a /etc/nginx/sites-available/netwatch-proxy',
    '',
    '# HTTPS server block',
    'server {',
    '    listen 443 ssl;',
    '    server_name proxy.netwatch.lab;',
    '',
    '    ssl_certificate     /etc/nginx/ssl/netwatch.crt;',
    '    ssl_certificate_key /etc/nginx/ssl/netwatch.key;',
    '',
    '    # Strong TLS configuration',
    '    ssl_protocols TLSv1.2 TLSv1.3;',
    '    ssl_ciphers ECDHE-ECDSA-AES256-GCM-SHA384:ECDHE-RSA-AES256-GCM-SHA384;',
    '    ssl_prefer_server_ciphers on;',
    '    ssl_session_cache shared:SSL:10m;',
    '    ssl_session_timeout 10m;',
    '',
    '    # HSTS: Force HTTPS for 1 year',
    '    add_header Strict-Transport-Security "max-age=31536000; includeSubDomains" always;',
    '',
    '    location / {',
    '        proxy_pass http://netwatch_backends;',
    '        proxy_set_header X-Forwarded-Proto https;',
    '    }',
    '}',
    'EOF',
    '',
    'sudo nginx -t && sudo systemctl reload nginx',
    ])

    db.expected_output([
    '# From openssl req (certificate generation):',
    'Generating a RSA private key',
    '..........+++++',
    '......+++++',
    'writing new private key to \'/etc/nginx/ssl/netwatch.key\'',
    '',
    '# From nginx -t:',
    'nginx: the configuration file /etc/nginx/nginx.conf syntax is ok',
    'nginx: configuration file /etc/nginx/nginx.conf test is successful',
    ])

    db.h2('Step 3 \u2014 Capture and Compare HTTPS Traffic')
    db.code_block([
    '# Capture HTTPS traffic',
    'sudo tshark -i lo -f "tcp port 443" -c 20 \\',
    '    -T fields -e ip.src -e ip.dst -e tls.record.content_type \\',
    '    -e tls.handshake.type -e tls.app_data &',
    '',
    '# Make an HTTPS request (ignore cert warning with -k for self-signed)',
    'curl -k -s -X POST \\',
    '    -d "username=admin&password=SuperSecret123!" \\',
    '    https://localhost:443/',
    '',
    'sleep 2 && pkill tshark 2>/dev/null || true',
    '',
    '# HTTPS output shows only TLS record types and encrypted blobs',
    '# The password is NOT visible \u2014 only binary TLS application data records',
    ])

    db.expected_output([
    '# HTTPS tshark output \u2014 NO readable content:',
    'ip.src       ip.dst       content_type  handshake_type  app_data',
    '127.0.0.1    127.0.0.1    22            1               ',
    '127.0.0.1    127.0.0.1    22            2               ',
    '127.0.0.1    127.0.0.1    22            11              ',
    '127.0.0.1    127.0.0.1    23                            [encrypted blob]',
    '127.0.0.1    127.0.0.1    23                            [encrypted blob]',
    '',
    '# content_type 22 = Handshake, 23 = Application Data (encrypted)',
    '# The password is NOWHERE in the capture \u2014 only encrypted blobs!',
    '# Compare this to the HTTP capture where the password was plaintext.',
    ])

    db.add_table(
    ['Characteristic', 'HTTP', 'HTTPS (TLS 1.3)'],
    [
    ['Port', '80', '443'],
    ['Data visibility', 'Plaintext readable', 'Encrypted with AES-256-GCM'],
    ['Authentication', 'None', 'Certificate verifies server identity'],
    ['Integrity', 'None (can be modified)', 'AEAD cipher detects tampering'],
    ['Forward secrecy', 'N/A', 'ECDHE key exchange (keys not reusable)'],
    ['Handshake', 'None', 'TLS 1.3: 1-RTT or 0-RTT resumption'],
    ['Wireshark visibility', 'Full request/response', 'Only record types visible (unless key logging)'],
    ],
    )

    db.summary_list([
    'Captured an HTTP POST and observed credentials in plaintext \u2014 demonstrating why HTTPS is essential',
    'Generated a self-signed TLS certificate and configured HTTPS on Nginx',
    'Configured TLS 1.2/1.3 only with strong cipher suites and HSTS header',
    'Compared HTTPS capture output: only encrypted blobs visible, no readable content',
    ])

    # =====================================================================
    # SECTION 9 \u2014 Verification & End-to-End Testing
    # =====================================================================
    db.h1('9. Verification & End-to-End Testing')

    db.para('Run these tests to verify every component of the lab network is working correctly.')

    db.h2('Step 1 \u2014 Network Connectivity Verification')
    db.code_block([
    'echo "========================================"',
    'echo " NetWatch Labs \u2014 Network Verification"',
    'echo "========================================"',
    '',
    'echo ""',
    'echo "--- [1/6] Namespace connectivity ---"',
    'sudo ip netns exec ns-client ping -c 1 -W 2 10.10.1.1   && echo "  [PASS] Client -> Router"  || echo "  [FAIL]"',
    'sudo ip netns exec ns-client ping -c 1 -W 2 10.10.2.1   && echo "  [PASS] Client -> Router (far)" || echo "  [FAIL]"',
    'sudo ip netns exec ns-client ping -c 1 -W 2 10.10.2.10  && echo "  [PASS] Client -> Server"  || echo "  [FAIL]"',
    'sudo ip netns exec ns-server ping -c 1 -W 2 10.10.1.10  && echo "  [PASS] Server -> Client"  || echo "  [FAIL]"',
    ])

    db.expected_output([
    '========================================',
    ' NetWatch Labs \u2014 Network Verification',
    '========================================',
    '',
    '--- [1/6] Namespace connectivity ---',
    'PING 10.10.1.1 ... 1 packets transmitted, 1 received, 0% packet loss',
    '  [PASS] Client -> Router',
    'PING 10.10.2.1 ... 1 packets transmitted, 1 received, 0% packet loss',
    '  [PASS] Client -> Router (far)',
    'PING 10.10.2.10 ... 1 packets transmitted, 1 received, 0% packet loss',
    '  [PASS] Client -> Server',
    'PING 10.10.1.10 ... 1 packets transmitted, 1 received, 0% packet loss',
    '  [PASS] Server -> Client',
    ])

    db.h2('Step 2 \u2014 DNS Verification')
    db.code_block([
    'echo ""',
    'echo "--- [2/6] DNS resolution ---"',
    'dig +short web.netwatch.lab @127.0.0.1    | grep -q "10.10.2.10" && echo "  [PASS] A record: web" || echo "  [FAIL]"',
    'dig +short api.netwatch.lab @127.0.0.1    | grep -q "web.netwatch" && echo "  [PASS] CNAME: api" || echo "  [FAIL]"',
    'dig +short -x 10.10.2.10 @127.0.0.1      | grep -q "netwatch.lab" && echo "  [PASS] PTR reverse lookup" || echo "  [FAIL]"',
    'dig +short server.netwatch.lab @127.0.0.1 | grep -q "10.10.2.10" && echo "  [PASS] A record: server" || echo "  [FAIL]"',
    ])

    db.expected_output([
    '--- [2/6] DNS resolution ---',
    '  [PASS] A record: web',
    '  [PASS] CNAME: api',
    '  [PASS] PTR reverse lookup',
    '  [PASS] A record: server',
    ])

    db.h2('Step 3 \u2014 NAT Verification')
    db.code_block([
    'echo ""',
    'echo "--- [3/6] NAT and port forwarding ---"',
    'sudo ip netns exec ns-client curl -s -o /dev/null -w "%{http_code}" http://10.10.2.10:8080/ \\',
    '    | grep -q "200" && echo "  [PASS] Direct access to server" || echo "  [FAIL]"',
    '',
    'sudo ip netns exec ns-client curl -s -o /dev/null -w "%{http_code}" http://10.10.1.1:8080/ \\',
    '    | grep -q "200" && echo "  [PASS] Port forward through router (DNAT)" || echo "  [FAIL]"',
    '',
    '# Verify NAT rules exist',
    'sudo ip netns exec ns-router iptables -t nat -L POSTROUTING -n \\',
    '    | grep -q "MASQUERADE" && echo "  [PASS] Masquerade NAT rule exists" || echo "  [FAIL]"',
    ])

    db.expected_output([
    '--- [3/6] NAT and port forwarding ---',
    '  [PASS] Direct access to server',
    '  [PASS] Port forward through router (DNAT)',
    '  [PASS] Masquerade NAT rule exists',
    ])

    db.h2('Step 4 \u2014 Load Balancer Verification')
    db.code_block([
    'echo ""',
    'echo "--- [4/6] Nginx reverse proxy ---"',
    'curl -s -o /dev/null -w "%{http_code}" http://localhost/ \\',
    '    | grep -q "200" && echo "  [PASS] Nginx proxy responding" || echo "  [FAIL]"',
    '',
    'curl -s -o /dev/null -w "%{http_code}" http://localhost/api/ \\',
    '    | grep -q "200" && echo "  [PASS] URL routing /api/ works" || echo "  [FAIL]"',
    '',
    '# Test WAF rule',
    'WAF_CODE=$(curl -s -o /dev/null -w "%{http_code}" "http://localhost/?q=<script>alert(1)</script>")',
    '[ "$WAF_CODE" = "403" ] && echo "  [PASS] WAF blocking XSS pattern" || echo "  [FAIL] WAF code: $WAF_CODE"',
    '',
    'echo ""',
    'echo "--- [5/6] HAProxy L4 load balancer ---"',
    'curl -s -o /dev/null -w "%{http_code}" http://localhost:9090/ \\',
    '    | grep -q "200" && echo "  [PASS] HAProxy responding on port 9090" || echo "  [FAIL]"',
    ])

    db.expected_output([
    '--- [4/6] Nginx reverse proxy ---',
    '  [PASS] Nginx proxy responding',
    '  [PASS] URL routing /api/ works',
    '  [PASS] WAF blocking XSS pattern',
    '',
    '--- [5/6] HAProxy L4 load balancer ---',
    '  [PASS] HAProxy responding on port 9090',
    ])

    db.h2('Step 5 \u2014 NTP Verification')
    db.code_block([
    'echo ""',
    'echo "--- [6/6] NTP synchronization ---"',
    'chronyc tracking | grep -q "Leap status.*Normal" \\',
    '    && echo "  [PASS] Clock synchronized (Normal leap status)" || echo "  [WARN] Check chronyc tracking"',
    '',
    'SOURCES=$(chronyc sources 2>/dev/null | grep -c "^\^[*+]" || echo 0)',
    '[ "$SOURCES" -ge 1 ] && echo "  [PASS] NTP sources: $SOURCES active" || echo "  [WARN] No NTP sources synced"',
    '',
    'echo ""',
    'echo "========================================"',
    'echo " Verification Complete"',
    'echo "========================================"',
    ])

    db.expected_output([
    '--- [6/6] NTP synchronization ---',
    '  [PASS] Clock synchronized (Normal leap status)',
    '  [PASS] NTP sources: 2 active',
    '',
    '========================================',
    ' Verification Complete',
    '========================================',
    ])

    db.h2('Step 6 \u2014 Save All Reports')
    db.code_block([
    '# Generate a final summary report',
    'cat > ~/netwatch-lab/reports/lab_summary.txt << EOF',
    'NetWatch Labs \u2014 Network Lab Summary',
    'Date: $(date)',
    'Engineer: [Your Name]',
    '',
    'Lab Network:',
    '  ns-client:  10.10.1.10/24',
    '  ns-router:  10.10.1.1 / 10.10.2.1 / 10.10.4.1',
    '  ns-server:  10.10.2.10/24',
    '  ns-mgmt:    10.10.4.10/27',
    '',
    'Services Configured:',
    '  [x] bind9 DNS server   - netwatch.lab zone',
    '  [x] DHCP server        - 10.10.1.100-200 range',
    '  [x] NAT (masquerade)   - router namespace',
    '  [x] DNAT (port fwd)    - router:8080 -> server:8080',
    '  [x] Nginx L7 proxy     - port 80/443',
    '  [x] HAProxy L4 LB      - port 9090',
    '  [x] chrony NTP         - with access controls',
    '',
    'Captures saved to: ~/netwatch-lab/captures/',
    'EOF',
    '',
    'cat ~/netwatch-lab/reports/lab_summary.txt',
    ])

    db.expected_output([
    'NetWatch Labs \u2014 Network Lab Summary',
    'Date: Fri Mar 14 12:00:00 UTC 2026',
    'Engineer: [Your Name]',
    '',
    'Lab Network:',
    '  ns-client:  10.10.1.10/24',
    '  ns-router:  10.10.1.1 / 10.10.2.1 / 10.10.4.1',
    '  ns-server:  10.10.2.10/24',
    '  ns-mgmt:    10.10.4.10/27',
    '',
    'Services Configured:',
    '  [x] bind9 DNS server   - netwatch.lab zone',
    '  [x] DHCP server        - 10.10.1.100-200 range',
    '  [x] NAT (masquerade)   - router namespace',
    '  [x] DNAT (port fwd)    - router:8080 -> server:8080',
    '  [x] Nginx L7 proxy     - port 80/443',
    '  [x] HAProxy L4 LB      - port 9090',
    '  [x] chrony NTP         - with access controls',
    '',
    'Captures saved to: ~/netwatch-lab/captures/',
    ])

    db.summary_list([
    'Verified cross-namespace connectivity across all three subnets',
    'Tested DNS forward and reverse resolution for all configured records',
    'Confirmed NAT masquerade and DNAT port forwarding rules',
    'Validated Nginx URL routing, security headers, and WAF blocking',
    'Verified NTP synchronization with active time sources',
    ])

    # =====================================================================
    # CLEANUP
    # =====================================================================
    db.h1('Cleanup')

    db.para('To tear down the lab network and stop all services:')

    db.h2('Remove the Virtual Network')
    db.code_block([
    '# Stop all background servers first',
    'sudo pkill -f "python3 -m http.server" 2>/dev/null || true',
    '',
    '# Remove all network namespaces (automatically removes veth pairs)',
    'sudo ip netns del ns-client 2>/dev/null || true',
    'sudo ip netns del ns-router 2>/dev/null || true',
    'sudo ip netns del ns-server 2>/dev/null || true',
    'sudo ip netns del ns-mgmt   2>/dev/null || true',
    '',
    '# Verify cleanup',
    'ip netns list',
    ])

    db.expected_output([
    '# From ip netns list (should be empty after cleanup):',
    '$ ip netns list',
    '(no output \u2014 all namespaces removed successfully)',
    ])

    db.h2('Stop and Restore Services')
    db.code_block([
    '# Stop services started for the lab',
    'sudo systemctl stop haproxy',
    '',
    '# Restore HAProxy config',
    'sudo cp /etc/haproxy/haproxy.cfg.backup /etc/haproxy/haproxy.cfg 2>/dev/null || true',
    '',
    '# Restore Nginx config',
    'sudo rm -f /etc/nginx/sites-enabled/netwatch-proxy',
    'sudo ln -sf /etc/nginx/sites-available/default /etc/nginx/sites-enabled/ 2>/dev/null || true',
    'sudo systemctl reload nginx',
    '',
    '# Restore bind9 config',
    'sudo cp /etc/bind/named.conf.local.backup /etc/bind/named.conf.local 2>/dev/null || true',
    'sudo systemctl restart bind9',
    ])

    db.expected_output([
    '# Services stopped and restored:',
    '$ sudo systemctl status haproxy',
    '\u25cf haproxy.service - HAProxy Load Balancer',
    '     Active: inactive (dead)',
    '',
    '$ sudo systemctl status nginx',
    '\u25cf nginx.service - A high performance web server',
    '     Active: active (running)   <-- restored to default config',
    ])

    db.note('\U0001f4a1', 'The lab can be rebuilt at any time by running: sudo bash ~/netwatch-lab/scripts/setup_network.sh. Save this directory as a reusable lab template for future networking exercises.')

    # =====================================================================
    # BEST PRACTICE NOTES
    # =====================================================================
    db.h1('Best Practice Notes')

    db.h2('Network Security Controls by Layer')
    db.add_table(
    ['Control', 'Layer', 'What It Protects'],
    [
    ['Firewall (stateful)', 'L3/L4', 'Blocks unauthorized TCP/UDP connections by IP and port'],
    ['Web Application Firewall', 'L7', 'Blocks SQLi, XSS, CSRF, and OWASP Top 10'],
    ['TLS everywhere', 'L6', 'Encrypts data in transit, prevents eavesdropping'],
    ['DNSSEC', 'L7', 'Prevents DNS spoofing and cache poisoning'],
    ['ARP inspection', 'L2', 'Prevents ARP spoofing / MITM on LAN'],
    ['DHCP snooping', 'L2', 'Prevents rogue DHCP servers'],
    ['802.1X port auth', 'L2', 'Requires authentication before network access'],
    ['NTP authentication', 'L7', 'Prevents time spoofing attacks'],
    ['HSTS', 'L7', 'Forces browsers to use HTTPS, prevents SSL stripping'],
    ['Rate limiting', 'L4/L7', 'Prevents brute force and DoS attacks'],
    ],
    )

    db.h2('Common Networking Mistakes in Security Configurations')
    db.numbered('Using HTTP for internal services: attackers who gain internal access can still sniff traffic')
    db.numbered('Allowing unrestricted zone transfers: exposes full DNS structure to attackers')
    db.numbered('Putting NTP on the public internet without authentication: vulnerable to time spoofing')
    db.numbered('Using L4 load balancers when L7 routing is needed: cannot enforce HTTP security policies')
    db.numbered('Forgetting X-Forwarded-For handling: backend logs show proxy IP, not real client IP')
    db.numbered('Setting HSTS without testing HTTPS first: can lock users out of your site for up to a year')

    # =====================================================================
    # PROJECT COMPLETE
    # =====================================================================
    db.h1('Project Complete')

    db.para(
    'Congratulations! You have built a fully functional multi-segment virtual network from scratch, '
    'captured and analyzed real network traffic at every layer, and configured every major networking '
    'component a security engineer encounters in production.'
    )

    db.para('In this project you learned:')
    db.bullet('OSI Model: How each layer maps to specific protocols, devices, attacks, and security controls')
    db.bullet('Packet Analysis: Using tshark and Wireshark to dissect TCP handshakes, DNS queries, HTTP, and TLS')
    db.bullet('DNS: Running an authoritative bind9 DNS server, zone files, record types, and DNS hardening')
    db.bullet('Subnetting & Routing: CIDR notation, routing tables, traceroute, and network segmentation design')
    db.bullet('NAT & DHCP: iptables masquerade and DNAT, DHCP server configuration and security risks')
    db.bullet('Load Balancers: L4 vs L7 differences, Nginx reverse proxy with URL routing and WAF, HAProxy TCP mode')
    db.bullet('NTP Security: chrony configuration, access controls, monitoring, and time-based attack risks')
    db.bullet('HTTP vs HTTPS: Side-by-side packet capture proving why plaintext is dangerous')

    db.para('')
    db.para('Key deliverables:')
    db.bullet('setup_network.sh \u2014 Reusable lab network setup script (3 namespaces, routing, NAT)')
    db.bullet('DNS server \u2014 bind9 authoritative for netwatch.lab with forward and reverse zones')
    db.bullet('Nginx L7 proxy \u2014 URL routing, security headers, WAF rules, HTTPS with TLS 1.3')
    db.bullet('HAProxy L4 LB \u2014 TCP mode with stats dashboard')
    db.bullet('chrony NTP \u2014 Hardened time server with access controls and logging')
    db.bullet('Packet captures \u2014 TCP handshake, HTTP (with visible credentials), DNS, TLS')
    db.bullet('Verification script \u2014 Automated checks for all 6 lab components')

    db.para('')
    db.note('\U0001f512', 'Next module: Module 2.2 \u2014 Cloud Security Fundamentals. The networking concepts from this module (subnets, routing, NAT, load balancers) map directly to AWS VPCs, security groups, route tables, NAT Gateways, ALB, and NLB.')

    # =====================================================================
    # SAVE
    # =====================================================================


    # Save
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    db.save(
        os.path.join(base, 'docx', '2.1_Core-Networking-Concepts-Project.docx'),
        os.path.join(base, 'markdown', '2.1_Core-Networking-Concepts-Project.md'),
    )


if __name__ == '__main__':
    generate()
