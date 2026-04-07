"""
Generates Module 2.2 — Network Security Controls
Cybersecurity Engineer & Architect Training Protocol
"""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from docx_helper import DocumentBuilder


def generate():
    db = DocumentBuilder()

    db.add_title('Network Security Controls')
    db.para('Module 2.2 \u2014 Firewalls, TLS, VPNs & Network Segmentation')
    db.para('')

    # ── Project Overview ─────────────────────────────────────────────────

    db.h1('Project Overview')

    db.h2('Scenario')
    db.para(
    'ShieldPoint Security is a cybersecurity consulting firm specializing in '
    'network defense and penetration testing. A recent client engagement '
    'revealed that their own internal lab environment lacked the hardened '
    'network controls they recommend to clients. Your manager has asked you '
    'to rebuild the lab with proper firewall rules, TLS infrastructure, VPN '
    'connectivity, and DMZ segmentation\u2014creating a reference architecture '
    'that mirrors production client environments.'
    )

    db.h2('Our Solution')
    db.para(
    'You will build a multi-zone network lab using Linux network namespaces, '
    'then layer enterprise-grade security controls on top: stateful iptables '
    'firewalls, modern nftables rulesets, a full SSL/TLS PKI with mutual TLS, '
    'WireGuard VPN tunnels, and a three-zone DMZ architecture. Every control '
    'will be tested to verify that allowed traffic flows and blocked traffic '
    'is denied.'
    )

    db.h2('About the Project')
    db.bullet('OS: Ubuntu 22.04 LTS (single VM)')
    db.bullet('Environment: Linux network namespaces (no cloud account required)')
    db.bullet('Difficulty: Intermediate')
    db.bullet('Focus: Network perimeter defense, encryption in transit, segmentation')
    db.bullet('Prerequisites: Module 2.1 (Core Networking Concepts), Module 1.2 (Linux Hardening)')

    db.h2('Steps To Be Performed')
    db.numbered('1. Lab Environment Setup \u2014 Create network namespaces and veth pairs for a 3-zone topology')
    db.numbered('2. Firewall Fundamentals with iptables \u2014 Stateful rules, logging, rate limiting')
    db.numbered('3. Modern Firewalling with nftables \u2014 Tables, chains, sets, and iptables migration')
    db.numbered('4. SSL/TLS Certificate Infrastructure \u2014 Build a private CA and issue certificates')
    db.numbered('5. TLS Termination & Mutual TLS \u2014 Nginx TLS offloading and client certificate auth')
    db.numbered('6. VPN Configuration with WireGuard \u2014 Encrypted site-to-site tunnel')
    db.numbered('7. Network Segmentation & DMZ Architecture \u2014 Zone-based forwarding policies')
    db.numbered('8. Network Security Policies & ACLs \u2014 Policy documents and cloud security group mapping')
    db.numbered('9. Verification & Integration Testing \u2014 End-to-end validation of all controls')

    db.h2('Tools & Technologies Used')
    db.add_table(
    ['Tool / Technology', 'Purpose'],
    [
    ['iptables', 'Traditional Linux packet filtering and NAT'],
    ['nftables (nft)', 'Modern Linux firewall framework replacing iptables'],
    ['OpenSSL', 'Certificate authority, key generation, TLS testing'],
    ['Nginx', 'TLS termination, reverse proxy, mTLS enforcement'],
    ['WireGuard', 'Modern VPN protocol with minimal attack surface'],
    ['tcpdump', 'Packet capture for verifying encryption and filtering'],
    ['ip netns', 'Linux network namespaces for isolated network zones'],
    ['curl / openssl s_client', 'TLS connection testing and certificate verification'],
    ]
    )

    db.h2('Estimated Time & Cost')
    db.add_table(
    ['Item', 'Detail'],
    [
    ['Estimated Time', '3\u20143.5 hours'],
    ['Compute Cost', 'Free (local VM)'],
    ['Cloud Cost', 'None'],
    ['Software', 'All open-source (pre-installed or apt install)'],
    ]
    )

    db.h2('Architectural Diagram')
    db.code_block([
    '             [ EXTERNAL ZONE ]',
    '           ns-external (10.10.1.0/24)',
    '                    |',
    '               veth-e / veth-fw1',
    '                    |',
    '    +-------------------------------+',
    '    |     FIREWALL / ROUTER         |',
    '    |     ns-firewall               |',
    '    |   iptables / nftables         |',
    '    |   WireGuard VPN endpoint      |',
    '    |   TLS termination (Nginx)     |',
    '    +-------------------------------+',
    '           |                |',
    '    veth-fw2/veth-d   veth-fw3/veth-i',
    '           |                |',
    '    [ DMZ ZONE ]     [ INTERNAL ZONE ]',
    '    ns-dmz            ns-internal',
    '    10.10.2.0/24      10.10.3.0/24',
    '    - Web services    - App server',
    '    - Public-facing   - Database',
    ])

    db.h2('Final Result')
    db.para(
    'A fully segmented three-zone network with stateful firewalls (iptables + nftables), '
    'a private PKI issuing TLS and mTLS certificates, an encrypted WireGuard VPN tunnel, '
    'and verified zone isolation\u2014all running on a single Ubuntu VM using network namespaces.'
    )

    # =====================================================================
    # SECTION 1: Lab Environment Setup
    # =====================================================================

    db.h1('1. Lab Environment Setup')
    db.para(
    'We will create four network namespaces to simulate a three-zone architecture '
    'with a central firewall, connected by virtual Ethernet (veth) pairs.'
    )

    db.h2('Step 1 \u2014 Install Required Packages')
    db.code_block([
    'sudo apt update',
    'sudo apt install -y iptables nftables openssl nginx \\',
    '    wireguard-tools tcpdump net-tools iproute2 curl netcat-openbsd',
    ])

    db.h2('Step 2 \u2014 Create Network Namespaces')
    db.code_block([
    '# Create four zones',
    'sudo ip netns add ns-external',
    'sudo ip netns add ns-firewall',
    'sudo ip netns add ns-dmz',
    'sudo ip netns add ns-internal',
    '',
    '# Verify',
    'ip netns list',
    ])

    db.h2('Step 3 \u2014 Create veth Pairs and Assign to Namespaces')
    db.code_block([
    '# External <-> Firewall',
    'sudo ip link add veth-e   type veth peer name veth-fw1',
    'sudo ip link set veth-e   netns ns-external',
    'sudo ip link set veth-fw1 netns ns-firewall',
    '',
    '# Firewall <-> DMZ',
    'sudo ip link add veth-fw2 type veth peer name veth-d',
    'sudo ip link set veth-fw2 netns ns-firewall',
    'sudo ip link set veth-d   netns ns-dmz',
    '',
    '# Firewall <-> Internal',
    'sudo ip link add veth-fw3 type veth peer name veth-i',
    'sudo ip link set veth-fw3 netns ns-firewall',
    'sudo ip link set veth-i   netns ns-internal',
    ])

    db.h2('Step 4 \u2014 Assign IP Addresses')
    db.code_block([
    '# External zone',
    'sudo ip netns exec ns-external  ip addr add 10.10.1.10/24 dev veth-e',
    'sudo ip netns exec ns-external  ip link set veth-e up',
    'sudo ip netns exec ns-external  ip link set lo up',
    '',
    '# Firewall interfaces (multi-homed)',
    'sudo ip netns exec ns-firewall  ip addr add 10.10.1.1/24 dev veth-fw1',
    'sudo ip netns exec ns-firewall  ip addr add 10.10.2.1/24 dev veth-fw2',
    'sudo ip netns exec ns-firewall  ip addr add 10.10.3.1/24 dev veth-fw3',
    'sudo ip netns exec ns-firewall  ip link set veth-fw1 up',
    'sudo ip netns exec ns-firewall  ip link set veth-fw2 up',
    'sudo ip netns exec ns-firewall  ip link set veth-fw3 up',
    'sudo ip netns exec ns-firewall  ip link set lo up',
    '',
    '# DMZ zone',
    'sudo ip netns exec ns-dmz       ip addr add 10.10.2.10/24 dev veth-d',
    'sudo ip netns exec ns-dmz       ip link set veth-d up',
    'sudo ip netns exec ns-dmz       ip link set lo up',
    '',
    '# Internal zone',
    'sudo ip netns exec ns-internal  ip addr add 10.10.3.10/24 dev veth-i',
    'sudo ip netns exec ns-internal  ip link set veth-i up',
    'sudo ip netns exec ns-internal  ip link set lo up',
    ])

    db.h2('Step 5 \u2014 Enable IP Forwarding and Add Routes')
    db.code_block([
    '# Enable forwarding on the firewall namespace',
    'sudo ip netns exec ns-firewall  sysctl -w net.ipv4.ip_forward=1',
    '',
    '# External: route DMZ and Internal through firewall',
    'sudo ip netns exec ns-external  ip route add 10.10.2.0/24 via 10.10.1.1',
    'sudo ip netns exec ns-external  ip route add 10.10.3.0/24 via 10.10.1.1',
    '',
    '# DMZ: default route through firewall',
    'sudo ip netns exec ns-dmz       ip route add default via 10.10.2.1',
    '',
    '# Internal: default route through firewall',
    'sudo ip netns exec ns-internal  ip route add default via 10.10.3.1',
    ])

    db.h2('Step 6 \u2014 Verify Connectivity (Before Firewalls)')
    db.code_block([
    '# Test: External -> Firewall',
    'sudo ip netns exec ns-external  ping -c 2 10.10.1.1',
    '',
    '# Test: External -> DMZ (through firewall)',
    'sudo ip netns exec ns-external  ping -c 2 10.10.2.10',
    '',
    '# Test: External -> Internal (through firewall)',
    'sudo ip netns exec ns-external  ping -c 2 10.10.3.10',
    '',
    '# Test: DMZ -> Internal',
    'sudo ip netns exec ns-dmz       ping -c 2 10.10.3.10',
    ])

    db.note('\U0001f4cc',
    'All pings should succeed at this point because no firewall rules are in '
    'place yet. We will progressively lock down traffic in the following sections.')

    db.summary_list([
    'Created 4 network namespaces simulating External, Firewall, DMZ, and Internal zones',
    'Connected zones with veth pairs through a central firewall namespace',
    'Assigned IP addresses: External (10.10.1.0/24), DMZ (10.10.2.0/24), Internal (10.10.3.0/24)',
    'Enabled IP forwarding on the firewall namespace for inter-zone routing',
    'Verified full connectivity before applying any firewall rules',
    ])

    # =====================================================================
    # SECTION 2: Firewall Fundamentals with iptables
    # =====================================================================

    db.h1('2. Firewall Fundamentals with iptables')
    db.para(
    'iptables is the traditional Linux packet filtering framework. Understanding '
    'it is essential because it remains widely deployed and is the foundation for '
    'understanding nftables, cloud security groups, and container networking '
    '(Docker uses iptables rules internally).'
    )

    db.h2('Key Concepts')
    db.add_table(
    ['Concept', 'Description', 'Security Relevance'],
    [
    ['Chain', 'Ordered list of rules (INPUT, OUTPUT, FORWARD)', 'Controls traffic flow at each processing stage'],
    ['Table', 'Groups of chains (filter, nat, mangle, raw)', 'Separates filtering from address translation'],
    ['Target', 'Action when rule matches (ACCEPT, DROP, REJECT, LOG)', 'Determines whether traffic is allowed or denied'],
    ['Conntrack', 'Connection tracking for stateful filtering', 'Allows return traffic for established connections'],
    ['Policy', 'Default action when no rule matches', 'Should be DROP for security (deny by default)'],
    ]
    )

    db.h2('Step 1 \u2014 Examine Default Chains')
    db.code_block([
    '# View all rules in the filter table (default)',
    'sudo ip netns exec ns-firewall  iptables -L -v -n',
    '',
    '# View NAT table rules',
    'sudo ip netns exec ns-firewall  iptables -t nat -L -v -n',
    '',
    '# Expected: All chains have policy ACCEPT and no rules',
    ])

    db.h2('Step 2 \u2014 Set Default DROP Policies')
    db.para('The first rule of firewall design: deny by default, permit by exception.')
    db.code_block([
    '# Set default policies to DROP on the firewall',
    'sudo ip netns exec ns-firewall  iptables -P INPUT DROP',
    'sudo ip netns exec ns-firewall  iptables -P FORWARD DROP',
    'sudo ip netns exec ns-firewall  iptables -P OUTPUT ACCEPT',
    ])

    db.note('\U0001f512',
    'Setting FORWARD to DROP immediately blocks all inter-zone traffic. Every '
    'allowed flow must now be explicitly permitted. This is the "default deny" '
    'principle required by PCI-DSS, NIST 800-53, and CIS Controls.')

    db.h2('Step 3 \u2014 Allow Loopback and Established Connections')
    db.code_block([
    '# Allow loopback traffic (required for local services)',
    'sudo ip netns exec ns-firewall  iptables -A INPUT -i lo -j ACCEPT',
    '',
    '# Allow established and related connections (stateful filtering)',
    'sudo ip netns exec ns-firewall  iptables -A INPUT   -m conntrack --ctstate ESTABLISHED,RELATED -j ACCEPT',
    'sudo ip netns exec ns-firewall  iptables -A FORWARD -m conntrack --ctstate ESTABLISHED,RELATED -j ACCEPT',
    ])

    db.note('\U0001f4cc',
    'The conntrack module enables stateful inspection. Without it, you would need '
    'separate rules for every request AND response direction\u2014doubling your rule '
    'count and increasing the chance of misconfiguration.')

    db.h2('Step 4 \u2014 Allow ICMP (Ping) for Diagnostics')
    db.code_block([
    '# Allow ping to the firewall itself (rate-limited)',
    'sudo ip netns exec ns-firewall  iptables -A INPUT -p icmp --icmp-type echo-request \\',
    '    -m limit --limit 5/second -j ACCEPT',
    '',
    '# Allow ping through the firewall (for testing)',
    'sudo ip netns exec ns-firewall  iptables -A FORWARD -p icmp --icmp-type echo-request \\',
    '    -m limit --limit 10/second -j ACCEPT',
    'sudo ip netns exec ns-firewall  iptables -A FORWARD -p icmp --icmp-type echo-reply -j ACCEPT',
    ])

    db.h2('Step 5 \u2014 Allow External to DMZ (HTTP/HTTPS Only)')
    db.code_block([
    '# Allow HTTP (80) and HTTPS (443) from External to DMZ',
    'sudo ip netns exec ns-firewall  iptables -A FORWARD \\',
    '    -i veth-fw1 -o veth-fw2 \\',
    '    -p tcp -m multiport --dports 80,443 \\',
    '    -m conntrack --ctstate NEW -j ACCEPT',
    ])
    db.para(
    'This rule allows new connections from the External zone to the DMZ on web '
    'ports only. Return traffic is handled by the ESTABLISHED rule above.'
    )

    db.h2('Step 6 \u2014 Allow DMZ to Internal (Application Port Only)')
    db.code_block([
    '# Allow DMZ to reach Internal on port 5432 (PostgreSQL) only',
    'sudo ip netns exec ns-firewall  iptables -A FORWARD \\',
    '    -i veth-fw2 -o veth-fw3 \\',
    '    -p tcp --dport 5432 \\',
    '    -m conntrack --ctstate NEW -j ACCEPT',
    ])

    db.note('\U0001f512',
    'Notice what is NOT allowed: External cannot reach Internal directly. DMZ '
    'can only reach Internal on the specific database port. This is the principle '
    'of least privilege applied to network flows.')

    db.h2('Step 7 \u2014 Allow DMZ to External (Outbound Updates)')
    db.code_block([
    '# Allow DMZ to reach External for updates and API calls',
    'sudo ip netns exec ns-firewall  iptables -A FORWARD \\',
    '    -i veth-fw2 -o veth-fw1 \\',
    '    -p tcp -m multiport --dports 80,443 \\',
    '    -m conntrack --ctstate NEW -j ACCEPT',
    ])

    db.h2('Step 8 \u2014 Allow Internal to DMZ (Admin SSH)')
    db.code_block([
    '# Allow Internal admins to SSH into DMZ servers',
    'sudo ip netns exec ns-firewall  iptables -A FORWARD \\',
    '    -i veth-fw3 -o veth-fw2 \\',
    '    -p tcp --dport 22 \\',
    '    -m conntrack --ctstate NEW -j ACCEPT',
    '',
    '# Allow Internal to External for updates and DNS',
    'sudo ip netns exec ns-firewall  iptables -A FORWARD \\',
    '    -i veth-fw3 -o veth-fw1 \\',
    '    -p tcp -m multiport --dports 80,443 \\',
    '    -m conntrack --ctstate NEW -j ACCEPT',
    'sudo ip netns exec ns-firewall  iptables -A FORWARD \\',
    '    -i veth-fw3 -o veth-fw1 \\',
    '    -p udp --dport 53 -j ACCEPT',
    ])

    db.h2('Step 9 \u2014 Rate Limiting for SSH')
    db.code_block([
    '# Allow SSH to the firewall itself, rate-limited to prevent brute force',
    'sudo ip netns exec ns-firewall  iptables -A INPUT \\',
    '    -p tcp --dport 22 \\',
    '    -m conntrack --ctstate NEW \\',
    '    -m limit --limit 3/minute --limit-burst 5 -j ACCEPT',
    ])

    db.h2('Step 10 \u2014 Logging Dropped Packets')
    db.code_block([
    '# Log dropped FORWARD packets (place after all ACCEPT rules)',
    'sudo ip netns exec ns-firewall  iptables -A FORWARD \\',
    '    -j LOG --log-prefix "FW-DROP-FORWARD: " --log-level 4',
    '',
    '# Log dropped INPUT packets',
    'sudo ip netns exec ns-firewall  iptables -A INPUT \\',
    '    -j LOG --log-prefix "FW-DROP-INPUT: " --log-level 4',
    ])

    db.note('\U0001f4a1',
    'In production, log analysis is critical for incident detection. These log '
    'entries appear in /var/log/kern.log or journalctl and can be forwarded to a SIEM.')

    db.h2('Step 11 \u2014 Verify the Firewall Rules')
    db.code_block([
    '# Display all rules with line numbers',
    'sudo ip netns exec ns-firewall  iptables -L -v -n --line-numbers',
    '',
    '# Test: External -> DMZ HTTP should work',
    'sudo ip netns exec ns-dmz  python3 -m http.server 80 &',
    'sleep 1',
    'sudo ip netns exec ns-external  curl -s --max-time 3 http://10.10.2.10/',
    '',
    '# Test: External -> Internal should be BLOCKED',
    'sudo ip netns exec ns-external  ping -c 1 -W 2 10.10.3.10',
    '# Expected: No response (blocked by FORWARD DROP)',
    '',
    '# Kill the test web server',
    'sudo ip netns exec ns-dmz  kill %1 2>/dev/null',
    ])

    db.h2('Step 12 \u2014 Save iptables Rules')
    db.code_block([
    '# Save current rules to a file (can be restored with iptables-restore)',
    'sudo ip netns exec ns-firewall  iptables-save > ~/firewall-rules-v4.txt',
    '',
    '# View the saved rules file',
    'cat ~/firewall-rules-v4.txt',
    ])

    db.summary_list([
    'Set default DROP policies on INPUT and FORWARD chains (deny by default)',
    'Enabled stateful filtering with conntrack for established/related connections',
    'Restricted External\u2192DMZ to HTTP/HTTPS, DMZ\u2192Internal to PostgreSQL only',
    'Applied rate limiting on SSH to prevent brute-force attacks',
    'Added logging for dropped packets to support incident detection',
    ])

    # =====================================================================
    # SECTION 3: Modern Firewalling with nftables
    # =====================================================================

    db.h1('3. Modern Firewalling with nftables')
    db.para(
    'nftables is the successor to iptables, providing a unified framework with '
    'better performance, atomic rule replacement, and a cleaner syntax. Most '
    'modern Linux distributions ship with nftables as the default.'
    )

    db.h2('iptables vs nftables Comparison')
    db.add_table(
    ['Feature', 'iptables', 'nftables'],
    [
    ['Syntax', 'Command-line flags (-A, -p, -j)', 'Structured language (add rule ...)'],
    ['Protocol support', 'Separate tools (iptables, ip6tables, arptables)', 'Single tool (nft) for all protocols'],
    ['Atomic updates', 'No \u2014 rules applied one by one', 'Yes \u2014 entire ruleset applied atomically'],
    ['Sets & maps', 'ipset (separate tool)', 'Built-in sets, maps, and concatenations'],
    ['Performance', 'Linear rule evaluation', 'Optimized with sets and verdict maps'],
    ['Rule format', 'Flat list', 'Hierarchical: tables \u2192 chains \u2192 rules'],
    ]
    )

    db.h2('Step 1 \u2014 Flush iptables and Switch to nftables')
    db.code_block([
    '# Flush existing iptables rules (reset to clean state)',
    'sudo ip netns exec ns-firewall  iptables -F',
    'sudo ip netns exec ns-firewall  iptables -X',
    'sudo ip netns exec ns-firewall  iptables -P INPUT ACCEPT',
    'sudo ip netns exec ns-firewall  iptables -P FORWARD ACCEPT',
    '',
    '# Verify nft is available',
    'sudo ip netns exec ns-firewall  nft --version',
    ])

    db.h2('Step 2 \u2014 Create the nftables Ruleset')
    db.para('nftables uses a hierarchical structure: tables contain chains, and chains contain rules.')
    db.code_block([
    '# Create the base table (inet = IPv4 + IPv6)',
    'sudo ip netns exec ns-firewall  nft add table inet firewall',
    '',
    '# Create INPUT chain with default DROP policy',
    'sudo ip netns exec ns-firewall  nft add chain inet firewall input \\',
    '    "{ type filter hook input priority 0; policy drop; }"',
    '',
    '# Create FORWARD chain with default DROP policy',
    'sudo ip netns exec ns-firewall  nft add chain inet firewall forward \\',
    '    "{ type filter hook forward priority 0; policy drop; }"',
    '',
    '# Create OUTPUT chain (default ACCEPT)',
    'sudo ip netns exec ns-firewall  nft add chain inet firewall output \\',
    '    "{ type filter hook output priority 0; policy accept; }"',
    ])

    db.h2('Step 3 \u2014 Add Rules to INPUT Chain')
    db.code_block([
    '# Allow loopback',
    'sudo ip netns exec ns-firewall  nft add rule inet firewall input \\',
    '    iifname "lo" accept',
    '',
    '# Allow established/related connections',
    'sudo ip netns exec ns-firewall  nft add rule inet firewall input \\',
    '    ct state established,related accept',
    '',
    '# Allow ICMP (rate-limited)',
    'sudo ip netns exec ns-firewall  nft add rule inet firewall input \\',
    '    icmp type echo-request limit rate 5/second accept',
    '',
    '# Allow SSH (rate-limited)',
    'sudo ip netns exec ns-firewall  nft add rule inet firewall input \\',
    '    tcp dport 22 ct state new limit rate 3/minute accept',
    '',
    '# Log and drop everything else',
    'sudo ip netns exec ns-firewall  nft add rule inet firewall input \\',
    '    log prefix "NFT-DROP-INPUT: " counter drop',
    ])

    db.h2('Step 4 \u2014 Add Rules to FORWARD Chain')
    db.code_block([
    '# Allow established/related forwarded traffic',
    'sudo ip netns exec ns-firewall  nft add rule inet firewall forward \\',
    '    ct state established,related accept',
    '',
    '# Allow ICMP forwarding (rate-limited)',
    'sudo ip netns exec ns-firewall  nft add rule inet firewall forward \\',
    '    icmp type echo-request limit rate 10/second accept',
    'sudo ip netns exec ns-firewall  nft add rule inet firewall forward \\',
    '    icmp type echo-reply accept',
    '',
    '# Allow External -> DMZ on HTTP/HTTPS',
    'sudo ip netns exec ns-firewall  nft add rule inet firewall forward \\',
    '    iifname "veth-fw1" oifname "veth-fw2" \\',
    '    tcp dport { 80, 443 } ct state new accept',
    '',
    '# Allow DMZ -> Internal on PostgreSQL only',
    'sudo ip netns exec ns-firewall  nft add rule inet firewall forward \\',
    '    iifname "veth-fw2" oifname "veth-fw3" \\',
    '    tcp dport 5432 ct state new accept',
    '',
    '# Allow DMZ -> External on HTTP/HTTPS (updates)',
    'sudo ip netns exec ns-firewall  nft add rule inet firewall forward \\',
    '    iifname "veth-fw2" oifname "veth-fw1" \\',
    '    tcp dport { 80, 443 } ct state new accept',
    '',
    '# Allow Internal -> DMZ on SSH (admin)',
    'sudo ip netns exec ns-firewall  nft add rule inet firewall forward \\',
    '    iifname "veth-fw3" oifname "veth-fw2" \\',
    '    tcp dport 22 ct state new accept',
    '',
    '# Allow Internal -> External on HTTP/HTTPS and DNS',
    'sudo ip netns exec ns-firewall  nft add rule inet firewall forward \\',
    '    iifname "veth-fw3" oifname "veth-fw1" \\',
    '    tcp dport { 80, 443 } ct state new accept',
    'sudo ip netns exec ns-firewall  nft add rule inet firewall forward \\',
    '    iifname "veth-fw3" oifname "veth-fw1" \\',
    '    udp dport 53 accept',
    '',
    '# Log and drop all other forwarded traffic',
    'sudo ip netns exec ns-firewall  nft add rule inet firewall forward \\',
    '    log prefix "NFT-DROP-FORWARD: " counter drop',
    ])

    db.h2('Step 5 \u2014 Using Named Sets for Efficient Rules')
    db.code_block([
    '# Create a named set of allowed DMZ ports',
    'sudo ip netns exec ns-firewall  nft add set inet firewall dmz_ports \\',
    '    "{ type inet_service; elements = { 80, 443, 8080 }; }"',
    '',
    '# Use the set in a rule (replaces the multiport rule above)',
    '# sudo ip netns exec ns-firewall  nft add rule inet firewall forward \\',
    '#     iifname "veth-fw1" oifname "veth-fw2" \\',
    '#     tcp dport @dmz_ports ct state new accept',
    '',
    '# Add a port to the set dynamically (no rule change needed)',
    'sudo ip netns exec ns-firewall  nft add element inet firewall dmz_ports \\',
    '    "{ 8443 }"',
    '',
    '# List the set contents',
    'sudo ip netns exec ns-firewall  nft list set inet firewall dmz_ports',
    ])

    db.note('\U0001f4a1',
    'Named sets are one of nftables\u2019 biggest advantages over iptables. You can '
    'add/remove ports or IPs from a set without modifying any rules\u2014reducing '
    'the risk of rule-editing mistakes in production.')

    db.h2('Step 6 \u2014 View and Export the Full Ruleset')
    db.code_block([
    '# Display the full ruleset',
    'sudo ip netns exec ns-firewall  nft list ruleset',
    '',
    '# Export to a file (can be restored with nft -f)',
    'sudo ip netns exec ns-firewall  nft list ruleset > ~/nftables-ruleset.conf',
    ])

    db.h2('Step 7 \u2014 Translate iptables Rules to nftables')
    db.code_block([
    '# iptables-translate converts one rule at a time',
    'iptables-translate -A INPUT -p tcp --dport 22 -m limit --limit 3/minute -j ACCEPT',
    '# Output: nft add rule ip filter INPUT tcp dport 22 limit rate 3/minute accept',
    '',
    '# iptables-restore-translate converts a full saved ruleset',
    'iptables-restore-translate -f ~/firewall-rules-v4.txt',
    ])

    db.summary_list([
    'Built an nftables ruleset with the same security posture as the iptables version',
    'Used the inet family for combined IPv4/IPv6 filtering in a single table',
    'Leveraged named sets to manage allowed ports without modifying rules',
    'Learned to translate existing iptables rules to nftables syntax',
    'Atomic rule replacement ensures no window of vulnerability during updates',
    ])

    # =====================================================================
    # SECTION 4: SSL/TLS Certificate Infrastructure
    # =====================================================================

    db.h1('4. SSL/TLS Certificate Infrastructure')
    db.para(
    'Transport Layer Security (TLS) protects data in transit. In this section, '
    'you will build a private Certificate Authority (CA), issue server and client '
    'certificates, and understand the trust chain that makes TLS work.'
    )

    db.h2('TLS Version Comparison')
    db.add_table(
    ['Version', 'Status', 'Key Features', 'Security Notes'],
    [
    ['TLS 1.0', 'Deprecated', 'First TLS version (1999)', 'Vulnerable to BEAST, POODLE; must be disabled'],
    ['TLS 1.1', 'Deprecated', 'Minor improvements', 'No longer considered secure; must be disabled'],
    ['TLS 1.2', 'Supported', 'AEAD ciphers, SHA-256', 'Secure with proper cipher configuration'],
    ['TLS 1.3', 'Recommended', '1-RTT handshake, no legacy ciphers', 'Fastest, most secure; mandatory for new deployments'],
    ]
    )

    db.h2('Step 1 \u2014 Create the Certificate Directory Structure')
    db.code_block([
    '# Create a PKI directory structure',
    'mkdir -p ~/pki/{ca,server,client,crl}',
    'cd ~/pki',
    ])

    db.h2('Step 2 \u2014 Create a Root Certificate Authority')
    db.code_block([
    '# Generate the CA private key (4096-bit RSA, password-protected)',
    'openssl genrsa -aes256 -passout pass:ShieldPointCA2024 \\',
    '    -out ca/ca.key 4096',
    '',
    '# Set restrictive permissions on the CA key',
    'chmod 400 ca/ca.key',
    '',
    '# Generate the self-signed CA certificate (valid 10 years)',
    'openssl req -new -x509 -days 3650 \\',
    '    -key ca/ca.key -sha256 \\',
    '    -passin pass:ShieldPointCA2024 \\',
    '    -out ca/ca.crt \\',
    '    -subj "/C=US/ST=Virginia/L=Arlington/O=ShieldPoint Security/OU=PKI/CN=ShieldPoint Root CA"',
    '',
    '# Verify the CA certificate',
    'openssl x509 -in ca/ca.crt -text -noout | head -20',
    ])

    db.note('\U0001f512',
    'In production, the CA private key should be stored on an HSM (Hardware '
    'Security Module) or an air-gapped machine. Never store CA keys on '
    'internet-connected systems. The password used here is for lab purposes only.')

    db.h2('Step 3 \u2014 Generate a Server Certificate')
    db.code_block([
    '# Generate the server private key (no password for automated services)',
    'openssl genrsa -out server/server.key 2048',
    '',
    '# Create a Certificate Signing Request (CSR)',
    'openssl req -new \\',
    '    -key server/server.key \\',
    '    -out server/server.csr \\',
    '    -subj "/C=US/ST=Virginia/L=Arlington/O=ShieldPoint Security/OU=Lab/CN=dmz.shieldpoint.lab"',
    '',
    '# Create a SAN (Subject Alternative Name) extension file',
    "cat > server/server-ext.cnf << 'EOF'",
    'authorityKeyIdentifier=keyid,issuer',
    'basicConstraints=CA:FALSE',
    'keyUsage=digitalSignature,keyEncipherment',
    'extendedKeyUsage=serverAuth',
    'subjectAltName=@alt_names',
    '',
    '[alt_names]',
    'DNS.1 = dmz.shieldpoint.lab',
    'DNS.2 = *.shieldpoint.lab',
    'IP.1 = 10.10.2.10',
    'EOF',
    '',
    '# Sign the server certificate with the CA',
    'openssl x509 -req \\',
    '    -in server/server.csr \\',
    '    -CA ca/ca.crt \\',
    '    -CAkey ca/ca.key \\',
    '    -passin pass:ShieldPointCA2024 \\',
    '    -CAcreateserial \\',
    '    -out server/server.crt \\',
    '    -days 365 -sha256 \\',
    '    -extfile server/server-ext.cnf',
    ])

    db.note('\U0001f4cc',
    'The SAN (Subject Alternative Name) field is required by modern browsers '
    'and TLS clients. The CN (Common Name) alone is no longer sufficient for '
    'certificate validation. Always include SAN entries.')

    db.h2('Step 4 \u2014 Verify the Certificate Chain')
    db.code_block([
    '# Verify the server certificate against the CA',
    'openssl verify -CAfile ca/ca.crt server/server.crt',
    '# Expected: server/server.crt: OK',
    '',
    '# Examine the server certificate details',
    'openssl x509 -in server/server.crt -text -noout',
    '',
    '# Check issuer and subject',
    'openssl x509 -in server/server.crt -issuer -subject -noout',
    '# issuer: ...CN=ShieldPoint Root CA',
    '# subject: ...CN=dmz.shieldpoint.lab',
    ])

    db.h2('Certificate Chain Diagram')
    db.code_block([
    'Root CA (ca.crt)           <-- Self-signed, trusted anchor',
    '    |',
    '    +-- Server Cert         <-- Signed by Root CA',
    '    |   (server.crt)           Used by Nginx for TLS',
    '    |',
    '    +-- Client Cert         <-- Signed by Root CA',
    '        (client.crt)           Used for mTLS authentication',
    ])

    db.summary_list([
    'Built a private PKI with a 4096-bit RSA root Certificate Authority',
    'Issued a server certificate with SAN entries for domain and IP validation',
    'Verified the certificate chain from server cert back to the root CA',
    'Learned that SAN fields are required by modern TLS clients (CN alone is insufficient)',
    'Applied file permissions (chmod 400) to protect the CA private key',
    ])

    # =====================================================================
    # SECTION 5: TLS Termination & Mutual TLS
    # =====================================================================

    db.h1('5. TLS Termination & Mutual TLS (mTLS)')
    db.para(
    'TLS termination offloads encryption at a reverse proxy so backend services '
    'handle only plaintext HTTP. Mutual TLS (mTLS) adds client-side certificate '
    'validation, ensuring both ends of the connection prove their identity.'
    )

    db.h2('TLS Termination Patterns')
    db.add_table(
    ['Pattern', 'How It Works', 'Use Case'],
    [
    ['TLS Termination', 'Proxy decrypts TLS; forwards HTTP to backend', 'Most web applications, CDNs, load balancers'],
    ['TLS Passthrough', 'Proxy forwards encrypted traffic without decrypting', 'When the proxy should not see plaintext'],
    ['End-to-End TLS', 'TLS from client to proxy AND proxy to backend (re-encryption)', 'High-security environments, PCI-DSS compliance'],
    ['mTLS', 'Both client and server present certificates', 'Service-to-service auth, zero-trust architectures'],
    ]
    )

    db.h2('Step 1 \u2014 Deploy Certificates for Nginx')
    db.code_block([
    '# Create certificate directory for Nginx',
    'sudo mkdir -p /etc/nginx/certs',
    'sudo cp ~/pki/server/server.crt /etc/nginx/certs/',
    'sudo cp ~/pki/server/server.key /etc/nginx/certs/',
    'sudo cp ~/pki/ca/ca.crt /etc/nginx/certs/',
    'sudo chmod 600 /etc/nginx/certs/server.key',
    ])

    db.h2('Step 2 \u2014 Configure Nginx for TLS Termination')
    db.code_block([
    "cat << 'NGINX_EOF' | sudo tee /etc/nginx/sites-available/tls-lab",
    'server {',
    '    listen 443 ssl;',
    '    server_name dmz.shieldpoint.lab;',
    '',
    '    # Certificate and key',
    '    ssl_certificate     /etc/nginx/certs/server.crt;',
    '    ssl_certificate_key /etc/nginx/certs/server.key;',
    '',
    '    # TLS protocol and cipher configuration',
    '    ssl_protocols TLSv1.2 TLSv1.3;',
    '    ssl_ciphers ECDHE-ECDSA-AES128-GCM-SHA256:ECDHE-RSA-AES128-GCM-SHA256:ECDHE-ECDSA-AES256-GCM-SHA384:ECDHE-RSA-AES256-GCM-SHA384;',
    '    ssl_prefer_server_ciphers on;',
    '',
    '    # Security headers',
    '    add_header Strict-Transport-Security "max-age=63072000; includeSubDomains" always;',
    '',
    '    location / {',
    '        return 200 "ShieldPoint DMZ - TLS Secured";',
    '        add_header Content-Type text/plain;',
    '    }',
    '}',
    '',
    '# HTTP redirect to HTTPS',
    'server {',
    '    listen 80;',
    '    server_name dmz.shieldpoint.lab;',
    '    return 301 https://$host$request_uri;',
    '}',
    'NGINX_EOF',
    '',
    '# Enable the site and restart Nginx',
    'sudo ln -sf /etc/nginx/sites-available/tls-lab /etc/nginx/sites-enabled/',
    'sudo rm -f /etc/nginx/sites-enabled/default',
    'sudo nginx -t && sudo systemctl restart nginx',
    ])

    db.note('\U0001f512',
    'The ssl_ciphers line only includes AEAD ciphers (GCM mode). Older ciphers '
    'like CBC mode are vulnerable to padding oracle attacks. Always restrict to '
    'ECDHE key exchange + AEAD ciphers.')

    db.h2('Step 3 \u2014 Test the TLS Connection')
    db.code_block([
    '# Test with curl (using our CA cert for verification)',
    'curl -v --cacert ~/pki/ca/ca.crt \\',
    '    --resolve dmz.shieldpoint.lab:443:10.10.2.10 \\',
    '    https://dmz.shieldpoint.lab/',
    '',
    '# Test with openssl s_client (inspect the handshake)',
    'openssl s_client -connect 10.10.2.10:443 \\',
    '    -CAfile ~/pki/ca/ca.crt \\',
    '    -servername dmz.shieldpoint.lab < /dev/null 2>/dev/null | \\',
    '    grep -E "(Protocol|Cipher|Verify)"',
    '',
    '# Expected output:',
    '#   Protocol  : TLSv1.3',
    '#   Cipher    : TLS_AES_256_GCM_SHA384',
    '#   Verify return code: 0 (ok)',
    ])

    db.h2('Step 4 \u2014 Generate a Client Certificate for mTLS')
    db.code_block([
    '# Generate client private key',
    'openssl genrsa -out ~/pki/client/client.key 2048',
    '',
    '# Create client CSR',
    'openssl req -new \\',
    '    -key ~/pki/client/client.key \\',
    '    -out ~/pki/client/client.csr \\',
    '    -subj "/C=US/ST=Virginia/O=ShieldPoint Security/OU=Engineering/CN=analyst01"',
    '',
    '# Create client extension file',
    "cat > ~/pki/client/client-ext.cnf << 'EOF'",
    'basicConstraints=CA:FALSE',
    'keyUsage=digitalSignature',
    'extendedKeyUsage=clientAuth',
    'EOF',
    '',
    '# Sign the client certificate with the same CA',
    'openssl x509 -req \\',
    '    -in ~/pki/client/client.csr \\',
    '    -CA ~/pki/ca/ca.crt \\',
    '    -CAkey ~/pki/ca/ca.key \\',
    '    -passin pass:ShieldPointCA2024 \\',
    '    -CAcreateserial \\',
    '    -out ~/pki/client/client.crt \\',
    '    -days 365 -sha256 \\',
    '    -extfile ~/pki/client/client-ext.cnf',
    '',
    '# Verify the client cert',
    'openssl verify -CAfile ~/pki/ca/ca.crt ~/pki/client/client.crt',
    ])

    db.h2('Step 5 \u2014 Enable mTLS on Nginx')
    db.code_block([
    '# Update the Nginx config to require client certificates',
    "cat << 'NGINX_EOF' | sudo tee /etc/nginx/sites-available/tls-lab",
    'server {',
    '    listen 443 ssl;',
    '    server_name dmz.shieldpoint.lab;',
    '',
    '    # Server certificate',
    '    ssl_certificate     /etc/nginx/certs/server.crt;',
    '    ssl_certificate_key /etc/nginx/certs/server.key;',
    '',
    '    # mTLS: require and verify client certificates',
    '    ssl_client_certificate /etc/nginx/certs/ca.crt;',
    '    ssl_verify_client on;',
    '',
    '    # TLS settings',
    '    ssl_protocols TLSv1.2 TLSv1.3;',
    '    ssl_ciphers ECDHE-ECDSA-AES128-GCM-SHA256:ECDHE-RSA-AES128-GCM-SHA256:ECDHE-ECDSA-AES256-GCM-SHA384:ECDHE-RSA-AES256-GCM-SHA384;',
    '    ssl_prefer_server_ciphers on;',
    '',
    '    location / {',
    '        return 200 "mTLS OK - Client: $ssl_client_s_dn";',
    '        add_header Content-Type text/plain;',
    '    }',
    '}',
    'NGINX_EOF',
    '',
    'sudo nginx -t && sudo systemctl restart nginx',
    ])

    db.h2('Step 6 \u2014 Test mTLS')
    db.code_block([
    '# Test WITH client certificate (should succeed)',
    'curl --cacert ~/pki/ca/ca.crt \\',
    '     --cert ~/pki/client/client.crt \\',
    '     --key ~/pki/client/client.key \\',
    '     --resolve dmz.shieldpoint.lab:443:10.10.2.10 \\',
    '     https://dmz.shieldpoint.lab/',
    '# Expected: mTLS OK - Client: CN=analyst01,OU=Engineering,...',
    '',
    '# Test WITHOUT client certificate (should fail)',
    'curl --cacert ~/pki/ca/ca.crt \\',
    '     --resolve dmz.shieldpoint.lab:443:10.10.2.10 \\',
    '     https://dmz.shieldpoint.lab/ 2>&1 || true',
    '# Expected: SSL handshake error (400 No required SSL certificate was sent)',
    ])

    db.note('\U0001f512',
    'mTLS is the foundation of zero-trust networking. Service meshes like Istio '
    'and Linkerd use mTLS for all service-to-service communication. In Kubernetes, '
    'mTLS ensures that even if an attacker gains network access, they cannot '
    'impersonate a service without a valid certificate.')

    db.summary_list([
    'Configured Nginx for TLS termination with TLS 1.2/1.3 and AEAD-only ciphers',
    'Added HSTS header and HTTP-to-HTTPS redirect for defense in depth',
    'Built a complete mTLS setup: CA-signed client certificates with clientAuth key usage',
    'Verified that connections without a valid client certificate are rejected',
    'Understood the role of mTLS in zero-trust and service mesh architectures',
    ])

    # =====================================================================
    # SECTION 6: VPN Configuration with WireGuard
    # =====================================================================

    db.h1('6. VPN Configuration with WireGuard')
    db.para(
    'WireGuard is a modern VPN protocol designed for simplicity and security. '
    'It uses state-of-the-art cryptography (Curve25519, ChaCha20, Poly1305) and '
    'has a minimal codebase (~4,000 lines of code vs 100,000+ for OpenVPN), '
    'making it easier to audit.'
    )

    db.h2('VPN Protocol Comparison')
    db.add_table(
    ['Protocol', 'Code Size', 'Encryption', 'Performance', 'Use Case'],
    [
    ['WireGuard', '~4K lines', 'Curve25519 + ChaCha20', 'Excellent', 'Site-to-site, remote access, containers'],
    ['OpenVPN', '~100K lines', 'OpenSSL (configurable)', 'Good', 'Legacy environments, broad client support'],
    ['IPsec/IKEv2', '~400K lines', 'Configurable', 'Variable', 'Enterprise, site-to-site between vendors'],
    ]
    )

    db.h2('Step 1 \u2014 Generate Key Pairs')
    db.code_block([
    '# Create key directory',
    'mkdir -p ~/vpn',
    '',
    '# Generate firewall (server) key pair',
    'wg genkey | tee ~/vpn/fw-private.key | wg pubkey > ~/vpn/fw-public.key',
    '',
    '# Generate external (client) key pair',
    'wg genkey | tee ~/vpn/ext-private.key | wg pubkey > ~/vpn/ext-public.key',
    '',
    '# Set restrictive permissions on private keys',
    'chmod 600 ~/vpn/*-private.key',
    '',
    '# Display keys (you will need these in the config files)',
    'echo "Firewall Public:  $(cat ~/vpn/fw-public.key)"',
    'echo "External Public:  $(cat ~/vpn/ext-public.key)"',
    ])

    db.note('\U0001f512',
    'WireGuard uses Curve25519 for key exchange. Private keys must never be '
    'shared or transmitted. In production, generate keys on the machine that '
    'will use them\u2014never generate remotely and copy.')

    db.h2('Step 2 \u2014 Create WireGuard Configuration Files')
    db.code_block([
    '# Create WireGuard config for the firewall (server side)',
    'FW_PRIV=$(cat ~/vpn/fw-private.key)',
    'EXT_PUB=$(cat ~/vpn/ext-public.key)',
    '',
    'cat > ~/vpn/wg0-fw.conf << EOF',
    '[Interface]',
    'PrivateKey = ${FW_PRIV}',
    'Address = 10.10.99.1/24',
    'ListenPort = 51820',
    '',
    '[Peer]',
    'PublicKey = ${EXT_PUB}',
    'AllowedIPs = 10.10.99.2/32',
    'EOF',
    '',
    '# Create WireGuard config for the external host (client side)',
    'EXT_PRIV=$(cat ~/vpn/ext-private.key)',
    'FW_PUB=$(cat ~/vpn/fw-public.key)',
    '',
    'cat > ~/vpn/wg0-ext.conf << EOF',
    '[Interface]',
    'PrivateKey = ${EXT_PRIV}',
    'Address = 10.10.99.2/24',
    '',
    '[Peer]',
    'PublicKey = ${FW_PUB}',
    'Endpoint = 10.10.1.1:51820',
    'AllowedIPs = 10.10.99.0/24, 10.10.2.0/24, 10.10.3.0/24',
    'PersistentKeepalive = 25',
    'EOF',
    ])

    db.note('\U0001f4cc',
    'AllowedIPs on the client side defines which subnets are routed through '
    'the VPN tunnel. Here we route the VPN subnet and both internal zones '
    'through the tunnel, while other traffic goes direct.')

    db.h2('Step 3 \u2014 Bring Up the VPN Tunnel')
    db.code_block([
    '# Create WireGuard interface in default namespace, then move to ns-firewall',
    'sudo ip link add dev wg0 type wireguard',
    'sudo ip link set wg0 netns ns-firewall',
    'sudo ip netns exec ns-firewall  wg setconf wg0 ~/vpn/wg0-fw.conf',
    'sudo ip netns exec ns-firewall  ip addr add 10.10.99.1/24 dev wg0',
    'sudo ip netns exec ns-firewall  ip link set wg0 up',
    '',
    '# Create WireGuard interface for the external host',
    'sudo ip link add dev wg1 type wireguard',
    'sudo ip link set wg1 netns ns-external',
    'sudo ip netns exec ns-external  ip link set wg1 name wg0',
    'sudo ip netns exec ns-external  wg setconf wg0 ~/vpn/wg0-ext.conf',
    'sudo ip netns exec ns-external  ip addr add 10.10.99.2/24 dev wg0',
    'sudo ip netns exec ns-external  ip link set wg0 up',
    '',
    '# Verify the tunnel is established',
    'sudo ip netns exec ns-firewall  wg show',
    'sudo ip netns exec ns-external  wg show',
    ])

    db.h2('Step 4 \u2014 Test VPN Connectivity')
    db.code_block([
    '# Ping through the VPN tunnel',
    'sudo ip netns exec ns-external  ping -c 3 10.10.99.1',
    '',
    '# Verify traffic is encrypted by capturing on the physical interface',
    '# Start a capture on the veth (physical) interface in the background',
    'sudo ip netns exec ns-firewall  tcpdump -i veth-fw1 -c 10 -n \\',
    '    "udp port 51820" -w /tmp/vpn-capture.pcap &',
    'TCPDUMP_PID=$!',
    'sleep 1',
    '',
    '# Send traffic through the VPN',
    'sudo ip netns exec ns-external  ping -c 5 10.10.99.1',
    '',
    '# Wait for capture to finish and inspect',
    'wait $TCPDUMP_PID 2>/dev/null',
    'sudo ip netns exec ns-firewall  tcpdump -r /tmp/vpn-capture.pcap -n',
    '',
    '# The tcpdump output should show UDP port 51820 traffic (WireGuard)',
    '# NOT plaintext ICMP -- proving the traffic is encrypted',
    ])

    db.note('\U0001f4a1',
    'Notice that tcpdump on the physical interface shows only UDP:51820 '
    '(WireGuard) packets. The actual ICMP ping is encrypted inside the tunnel. '
    'This is how VPNs protect data in transit even over untrusted networks.')

    db.summary_list([
    'Generated Curve25519 key pairs for both VPN endpoints',
    'Configured WireGuard with peer-specific AllowedIPs for split tunneling',
    'Verified the VPN tunnel with wg show and connectivity tests',
    'Proved traffic encryption by comparing physical captures (UDP:51820) with tunnel traffic (ICMP)',
    'Understood WireGuard advantages: minimal attack surface, modern cryptography, high performance',
    ])

    # =====================================================================
    # SECTION 7: Network Segmentation & DMZ Architecture
    # =====================================================================

    db.h1('7. Network Segmentation & DMZ Architecture')
    db.para(
    'Network segmentation divides a network into isolated zones, limiting lateral '
    'movement if an attacker compromises one host. A DMZ (Demilitarized Zone) is '
    'the classic three-zone architecture: External, DMZ, and Internal\u2014with the '
    'firewall controlling all inter-zone traffic.'
    )

    db.h2('Zone Policy Matrix')
    db.para('This matrix defines what traffic is permitted between zones. Every flow not explicitly listed is DENIED.')
    db.add_table(
    ['Source Zone', 'Destination Zone', 'Allowed Ports', 'Justification'],
    [
    ['External', 'DMZ', 'TCP 80, 443', 'Public web access to DMZ services'],
    ['External', 'Internal', 'NONE', 'No direct access to internal resources'],
    ['DMZ', 'Internal', 'TCP 5432', 'Web app queries the database'],
    ['DMZ', 'External', 'TCP 80, 443', 'DMZ fetches updates or API calls'],
    ['Internal', 'DMZ', 'TCP 22', 'Admin SSH to DMZ servers'],
    ['Internal', 'External', 'TCP 80, 443, UDP 53', 'Updates, DNS resolution'],
    ['Any', 'Firewall', 'ICMP, TCP 22 (rate-limited)', 'Management and diagnostics'],
    ]
    )

    db.h2('Step 1 \u2014 Implement the Full Zone Policy with nftables')
    db.para('We will apply the complete zone policy as a single atomic nftables ruleset.')
    db.code_block([
    '# Flush existing nftables rules and apply the zone policy atomically',
    "sudo ip netns exec ns-firewall nft -f - << 'NFTEOF'",
    'flush ruleset',
    '',
    'table inet zone_policy {',
    '    chain input {',
    '        type filter hook input priority 0; policy drop;',
    '        iifname "lo" accept',
    '        ct state established,related accept',
    '        icmp type echo-request limit rate 5/second accept',
    '        tcp dport 22 ct state new limit rate 3/minute accept',
    '        log prefix "ZONE-DROP-INPUT: " counter drop',
    '    }',
    '',
    '    chain forward {',
    '        type filter hook forward priority 0; policy drop;',
    '        ct state established,related accept',
    '        icmp type { echo-request, echo-reply } accept',
    '',
    '        # External -> DMZ: HTTP/HTTPS only',
    '        iifname "veth-fw1" oifname "veth-fw2" tcp dport { 80, 443 } ct state new accept',
    '',
    '        # DMZ -> Internal: PostgreSQL only',
    '        iifname "veth-fw2" oifname "veth-fw3" tcp dport 5432 ct state new accept',
    '',
    '        # DMZ -> External: HTTP/HTTPS (for updates/APIs)',
    '        iifname "veth-fw2" oifname "veth-fw1" tcp dport { 80, 443 } ct state new accept',
    '',
    '        # Internal -> DMZ: SSH for admin',
    '        iifname "veth-fw3" oifname "veth-fw2" tcp dport 22 ct state new accept',
    '',
    '        # Internal -> External: HTTP/HTTPS and DNS',
    '        iifname "veth-fw3" oifname "veth-fw1" tcp dport { 80, 443 } ct state new accept',
    '        iifname "veth-fw3" oifname "veth-fw1" udp dport 53 accept',
    '',
    '        # Log all dropped forward traffic',
    '        log prefix "ZONE-DROP-FORWARD: " counter drop',
    '    }',
    '',
    '    chain output {',
    '        type filter hook output priority 0; policy accept;',
    '    }',
    '}',
    'NFTEOF',
    ])

    db.h2('Step 2 \u2014 Test Allowed Flows')
    db.code_block([
    '# Start a web server in the DMZ',
    'sudo ip netns exec ns-dmz  python3 -m http.server 80 &',
    'DMZ_PID=$!',
    'sleep 1',
    '',
    '# Test: External -> DMZ HTTP (should PASS)',
    'sudo ip netns exec ns-external  curl -s --max-time 3 http://10.10.2.10/',
    'echo "External->DMZ HTTP: PASS"',
    '',
    '# Start a listener on Internal to simulate PostgreSQL',
    'sudo ip netns exec ns-internal  nc -l -p 5432 &',
    'NC_PID=$!',
    'sleep 1',
    '',
    '# Test: DMZ -> Internal PostgreSQL (should PASS)',
    'sudo ip netns exec ns-dmz  bash -c "echo test | nc -w 2 10.10.3.10 5432"',
    'echo "DMZ->Internal PostgreSQL: PASS"',
    '',
    '# Cleanup listeners',
    'kill $DMZ_PID $NC_PID 2>/dev/null',
    ])

    db.h2('Step 3 \u2014 Test Blocked Flows')
    db.code_block([
    '# Test: External -> Internal direct (should FAIL)',
    'sudo ip netns exec ns-external  ping -c 1 -W 2 10.10.3.10 2>/dev/null',
    'echo "External->Internal direct: $([[ $? -ne 0 ]] && echo BLOCKED || echo OPEN-PROBLEM)"',
    '',
    '# Test: DMZ -> Internal SSH (should FAIL -- only PostgreSQL allowed)',
    'sudo ip netns exec ns-dmz  bash -c "echo test | nc -w 2 10.10.3.10 22" 2>/dev/null',
    'echo "DMZ->Internal SSH: $([[ $? -ne 0 ]] && echo BLOCKED || echo OPEN-PROBLEM)"',
    '',
    '# Test: External -> Internal SSH (should FAIL)',
    'sudo ip netns exec ns-external  bash -c "echo test | nc -w 2 10.10.3.10 22" 2>/dev/null',
    'echo "External->Internal SSH: $([[ $? -ne 0 ]] && echo BLOCKED || echo OPEN-PROBLEM)"',
    ])

    db.note('\U0001f512',
    'The critical test is External\u2192Internal: if this passes, the segmentation '
    'is broken. An attacker who compromises a DMZ host should never be able to '
    'reach the internal network on unauthorized ports.')

    db.h2('Step 4 \u2014 Segmentation Models Comparison')
    db.add_table(
    ['Model', 'Granularity', 'Implementation', 'Use Case'],
    [
    ['Flat network', 'None', 'Single subnet, no filtering', 'Never in production (no isolation)'],
    ['VLAN segmentation', 'Subnet level', 'VLANs + inter-VLAN routing with ACLs', 'Traditional data centers'],
    ['DMZ architecture', 'Zone level', 'Firewall between External/DMZ/Internal', 'Classic perimeter defense'],
    ['Microsegmentation', 'Workload level', 'Per-host or per-pod policies', 'Cloud-native, zero-trust'],
    ]
    )

    db.note('\U0001f4a1',
    'Cloud environments use Security Groups (AWS) or NSGs (Azure) for '
    'microsegmentation. In Kubernetes, NetworkPolicies provide pod-level '
    'segmentation. You will implement these in Modules 3.1 and 5.2.')

    db.summary_list([
    'Defined a zone policy matrix mapping all allowed inter-zone traffic flows',
    'Implemented the full zone policy as an atomic nftables ruleset',
    'Verified allowed flows: External\u2192DMZ HTTP and DMZ\u2192Internal PostgreSQL',
    'Verified blocked flows: External\u2192Internal direct, DMZ\u2192Internal SSH',
    'Compared segmentation models from flat networks to microsegmentation',
    ])

    # =====================================================================
    # SECTION 8: Network Security Policies & Cloud ACL Mapping
    # =====================================================================

    db.h1('8. Network Security Policies & Cloud ACL Mapping')
    db.para(
    'A network security policy is a formal document that defines the rules '
    'governing network traffic. In this section, you will create a policy '
    'document and map it to cloud-native security controls.'
    )

    db.h2('Step 1 \u2014 Write a Network Security Policy Document')
    db.code_block([
    "cat << 'POLICY_EOF' > ~/network-security-policy.md",
    '# ShieldPoint Security - Network Security Policy',
    '## Version: 1.0 | Effective Date: 2024-01-01',
    '',
    '## 1. Default Deny',
    'All network traffic is denied unless explicitly permitted by an approved rule.',
    '',
    '## 2. Zone Definitions',
    '- **External Zone**: Untrusted networks (Internet, partner connections)',
    '- **DMZ Zone**: Public-facing services (web servers, API gateways)',
    '- **Internal Zone**: Private services (databases, app servers, admin tools)',
    '',
    '## 3. Traffic Flow Rules',
    '| ID | Source | Destination | Protocol | Ports | Action | Justification |',
    '|----|--------|-------------|----------|-------|--------|---------------|',
    '| R1 | External | DMZ | TCP | 80, 443 | ALLOW | Public web access |',
    '| R2 | External | Internal | ANY | ANY | DENY | No direct access |',
    '| R3 | DMZ | Internal | TCP | 5432 | ALLOW | Database queries |',
    '| R4 | DMZ | Internal | ANY | Other | DENY | Limit blast radius |',
    '| R5 | Internal | DMZ | TCP | 22 | ALLOW | Admin management |',
    '| R6 | Internal | External | TCP | 80,443 | ALLOW | Updates and APIs |',
    '',
    '## 4. Logging Requirements',
    '- All DENIED traffic must be logged with source, destination, port, timestamp',
    '- Logs must be retained for 90 days minimum',
    '- Log review must occur within 24 hours of a security alert',
    '',
    '## 5. Change Management',
    '- All firewall rule changes require approval from the Security team',
    '- Emergency changes must be documented within 24 hours',
    '- Rules must be reviewed quarterly',
    'POLICY_EOF',
    '',
    'cat ~/network-security-policy.md',
    ])

    db.h2('Step 2 \u2014 Cloud Security Group Mapping')
    db.para('The same network security policy maps to different constructs in each cloud provider:')
    db.add_table(
    ['Concept', 'Linux (iptables/nftables)', 'AWS', 'Azure', 'GCP'],
    [
    ['Stateful firewall', 'iptables + conntrack', 'Security Group', 'NSG', 'VPC Firewall Rule'],
    ['Stateless ACL', 'nftables (no ct)', 'Network ACL (NACL)', 'NSG (stateless mode)', 'Hierarchical Firewall Policy'],
    ['Default deny', 'Policy DROP', 'SG: implicit deny inbound', 'NSG: deny by default', 'Implied deny (priority 65535)'],
    ['Zone / subnet', 'Network namespace', 'Subnet in VPC', 'Subnet in VNet', 'Subnet in VPC'],
    ['Rule scope', 'Chain (INPUT/FORWARD)', 'Per-instance or per-ENI', 'Per-subnet or per-NIC', 'Per-network or per-instance'],
    ['Logging', '-j LOG / nft log', 'VPC Flow Logs', 'NSG Flow Logs', 'VPC Flow Logs'],
    ]
    )

    db.note('\U0001f4cc',
    'AWS Security Groups are stateful (return traffic is automatically allowed), '
    'while NACLs are stateless (you must write rules for both directions). This '
    'mirrors the difference between iptables with conntrack and raw nftables '
    'without connection tracking.')

    db.h2('Step 3 \u2014 Create a Firewall Audit Script')
    db.code_block([
    "cat << 'AUDIT_EOF' > ~/firewall-audit.sh",
    '#!/bin/bash',
    '# ShieldPoint Firewall Audit Script',
    '# Verifies current firewall rules against the network security policy',
    '',
    'echo "========================================="',
    'echo "  ShieldPoint Firewall Compliance Audit"',
    'echo "  Date: $(date +%Y-%m-%d)"',
    'echo "========================================="',
    'echo ""',
    '',
    'PASS=0',
    'FAIL=0',
    '',
    'check() {',
    '    local desc="$1"',
    '    local result="$2"',
    '    if [ "$result" = "PASS" ]; then',
    '        echo "[PASS] $desc"',
    '        ((PASS++))',
    '    else',
    '        echo "[FAIL] $desc"',
    '        ((FAIL++))',
    '    fi',
    '}',
    '',
    '# Check 1: Default policy is DROP',
    'FW_POLICY=$(sudo ip netns exec ns-firewall nft list chain inet zone_policy forward 2>/dev/null | grep "policy drop")',
    'check "FORWARD default policy is DROP" "$([[ -n "$FW_POLICY" ]] && echo PASS || echo FAIL)"',
    '',
    '# Check 2: Logging is enabled for dropped traffic',
    'FW_LOG=$(sudo ip netns exec ns-firewall nft list chain inet zone_policy forward 2>/dev/null | grep "log prefix")',
    'check "Dropped traffic is logged" "$([[ -n "$FW_LOG" ]] && echo PASS || echo FAIL)"',
    '',
    '# Check 3: External -> DMZ HTTP allowed',
    'sudo ip netns exec ns-dmz python3 -m http.server 80 &>/dev/null &',
    'TPID=$!',
    'sleep 1',
    'sudo ip netns exec ns-external curl -s --max-time 2 http://10.10.2.10/ &>/dev/null',
    'check "R1: External->DMZ HTTP allowed" "$([[ $? -eq 0 ]] && echo PASS || echo FAIL)"',
    'kill $TPID 2>/dev/null',
    '',
    '# Check 4: External -> Internal is blocked',
    'sudo ip netns exec ns-external ping -c 1 -W 1 10.10.3.10 &>/dev/null',
    'check "R2: External->Internal is BLOCKED" "$([[ $? -ne 0 ]] && echo PASS || echo FAIL)"',
    '',
    'echo ""',
    'echo "========================================="',
    'echo "  Results: $PASS passed, $FAIL failed"',
    'echo "========================================="',
    'AUDIT_EOF',
    '',
    'chmod +x ~/firewall-audit.sh',
    'sudo bash ~/firewall-audit.sh',
    ])

    db.summary_list([
    'Created a formal network security policy document with zone definitions and traffic rules',
    'Mapped Linux firewall concepts to AWS Security Groups, Azure NSGs, and GCP Firewall Rules',
    'Built an automated audit script to verify firewall compliance against the policy',
    'Understood the difference between stateful (SG) and stateless (NACL) cloud controls',
    ])

    # =====================================================================
    # SECTION 9: Verification & Integration Testing
    # =====================================================================

    db.h1('9. Verification & Integration Testing')
    db.para(
    'This final section runs end-to-end tests to verify that all security '
    'controls are working together.'
    )

    db.h2('Step 1 \u2014 Full Integration Test Script')
    db.code_block([
    "cat << 'TEST_EOF' > ~/full-verification.sh",
    '#!/bin/bash',
    'echo "============================================="',
    'echo "  Module 2.2 - Full Integration Verification"',
    'echo "  Date: $(date +%Y-%m-%d)"',
    'echo "============================================="',
    '',
    'PASS=0; FAIL=0; TOTAL=0',
    '',
    'test_result() {',
    '    ((TOTAL++))',
    '    if [ "$2" = "PASS" ]; then',
    '        echo "  [PASS] $1"',
    '        ((PASS++))',
    '    else',
    '        echo "  [FAIL] $1"',
    '        ((FAIL++))',
    '    fi',
    '}',
    '',
    'echo ""',
    'echo "--- Firewall Rules ---"',
    'FW_RULES=$(sudo ip netns exec ns-firewall nft list ruleset 2>/dev/null)',
    'test_result "nftables ruleset is loaded" "$([[ -n "$FW_RULES" ]] && echo PASS || echo FAIL)"',
    'test_result "Default FORWARD policy is DROP" "$(echo "$FW_RULES" | grep -q "policy drop" && echo PASS || echo FAIL)"',
    'test_result "Logging is enabled" "$(echo "$FW_RULES" | grep -q "log prefix" && echo PASS || echo FAIL)"',
    '',
    'echo ""',
    'echo "--- TLS Infrastructure ---"',
    'test_result "CA certificate exists" "$([[ -f ~/pki/ca/ca.crt ]] && echo PASS || echo FAIL)"',
    'test_result "Server certificate exists" "$([[ -f ~/pki/server/server.crt ]] && echo PASS || echo FAIL)"',
    'test_result "Client certificate exists" "$([[ -f ~/pki/client/client.crt ]] && echo PASS || echo FAIL)"',
    'test_result "Server cert verifies against CA" "$(openssl verify -CAfile ~/pki/ca/ca.crt ~/pki/server/server.crt 2>/dev/null | grep -q OK && echo PASS || echo FAIL)"',
    'test_result "Client cert verifies against CA" "$(openssl verify -CAfile ~/pki/ca/ca.crt ~/pki/client/client.crt 2>/dev/null | grep -q OK && echo PASS || echo FAIL)"',
    '',
    'echo ""',
    'echo "--- VPN Tunnel ---"',
    'test_result "WireGuard interface on firewall" "$(sudo ip netns exec ns-firewall ip link show wg0 2>/dev/null | grep -q wg0 && echo PASS || echo FAIL)"',
    'test_result "VPN tunnel connectivity" "$(sudo ip netns exec ns-external ping -c 1 -W 2 10.10.99.1 2>/dev/null | grep -q \"1 received\" && echo PASS || echo FAIL)"',
    '',
    'echo ""',
    'echo "--- Network Segmentation ---"',
    'sudo ip netns exec ns-dmz python3 -m http.server 80 &>/dev/null &',
    'TPID=$!; sleep 1',
    'test_result "External->DMZ:80 allowed" "$(sudo ip netns exec ns-external curl -s --max-time 2 http://10.10.2.10/ &>/dev/null && echo PASS || echo FAIL)"',
    'kill $TPID 2>/dev/null',
    'test_result "External->Internal blocked" "$(sudo ip netns exec ns-external ping -c 1 -W 1 10.10.3.10 &>/dev/null; [[ $? -ne 0 ]] && echo PASS || echo FAIL)"',
    '',
    'echo ""',
    'echo "--- Policy & Audit ---"',
    'test_result "Security policy document exists" "$([[ -f ~/network-security-policy.md ]] && echo PASS || echo FAIL)"',
    'test_result "Audit script exists" "$([[ -f ~/firewall-audit.sh ]] && echo PASS || echo FAIL)"',
    '',
    'echo ""',
    'echo "============================================="',
    'echo "  Results: $PASS/$TOTAL passed, $FAIL failed"',
    'echo "============================================="',
    'TEST_EOF',
    '',
    'chmod +x ~/full-verification.sh',
    'sudo bash ~/full-verification.sh',
    ])

    db.note('\U0001f4a1',
    'Run this verification script any time you modify firewall rules or '
    'certificates. Automated compliance testing is a core DevSecOps '
    'practice\u2014you will build on this in Module 6.1 (CI/CD Pipeline Security).')

    db.summary_list([
    'Ran a comprehensive integration test covering firewalls, TLS, VPN, and segmentation',
    'Verified that all security controls work together without conflicts',
    'Built a reusable verification script for ongoing compliance testing',
    ])

    # =====================================================================
    # CLEANUP
    # =====================================================================

    db.h1('Cleanup')
    db.para('Remove all lab resources to restore the system to its original state.')

    db.code_block([
    '# Stop any background processes',
    'sudo killall python3 2>/dev/null',
    '',
    '# Remove WireGuard interfaces',
    'sudo ip netns exec ns-firewall  ip link del wg0 2>/dev/null',
    'sudo ip netns exec ns-external  ip link del wg0 2>/dev/null',
    '',
    '# Remove network namespaces (automatically removes veth pairs)',
    'sudo ip netns del ns-external 2>/dev/null',
    'sudo ip netns del ns-firewall 2>/dev/null',
    'sudo ip netns del ns-dmz 2>/dev/null',
    'sudo ip netns del ns-internal 2>/dev/null',
    '',
    '# Remove Nginx lab config',
    'sudo rm -f /etc/nginx/sites-enabled/tls-lab',
    'sudo rm -f /etc/nginx/sites-available/tls-lab',
    'sudo rm -rf /etc/nginx/certs',
    'sudo systemctl restart nginx 2>/dev/null',
    '',
    '# Remove lab files',
    'rm -rf ~/pki ~/vpn ~/firewall-rules-v4.txt ~/nftables-ruleset.conf',
    'rm -f ~/network-security-policy.md ~/firewall-audit.sh ~/full-verification.sh',
    'rm -f /tmp/vpn-capture.pcap',
    ])

    # =====================================================================
    # BEST PRACTICE NOTES
    # =====================================================================

    db.h1('Best Practice Notes')

    db.numbered('1. Default deny: Always set firewall policies to DROP and explicitly allow only required traffic. This applies equally to iptables, nftables, cloud security groups, and Kubernetes NetworkPolicies.')
    db.numbered('2. Stateful filtering: Use connection tracking (conntrack / ct state) to allow return traffic automatically. Writing separate rules for request and response doubles complexity and error risk.')
    db.numbered('3. Defense in depth: Layer multiple controls\u2014firewall rules AND TLS AND VPN AND segmentation. No single control should be the only line of defense.')
    db.numbered('4. Certificate lifecycle: Automate certificate renewal (use cert-manager in Kubernetes, ACME/Let\u2019s Encrypt in production). Expired certificates cause outages and security gaps.')
    db.numbered('5. mTLS for service-to-service: In zero-trust architectures, mTLS ensures both client and server authenticate. Service meshes (Istio, Linkerd) automate this at scale.')
    db.numbered('6. VPN key rotation: Rotate WireGuard keys periodically (quarterly minimum). Automate key distribution using a configuration management tool (Ansible, Terraform).')
    db.numbered('7. Segmentation testing: Regularly test that blocked flows remain blocked. Firewall rule drift is a leading cause of breaches\u2014automate verification as shown in this project.')
    db.numbered('8. Log everything: Every denied packet should be logged and forwarded to a SIEM. Firewall logs are often the first indicator of reconnaissance or lateral movement.')

    db.add_table(
    ['Best Practice', 'Framework Reference', 'This Project Section'],
    [
    ['Default deny', 'CIS Control 13.4, PCI-DSS 1.2.1', 'Section 2 (iptables), Section 3 (nftables)'],
    ['Encrypt data in transit', 'NIST 800-53 SC-8, PCI-DSS 4.1', 'Section 4 (TLS), Section 6 (VPN)'],
    ['Network segmentation', 'PCI-DSS 1.3, NIST 800-53 SC-7', 'Section 7 (DMZ Architecture)'],
    ['Mutual authentication', 'NIST 800-53 IA-3, Zero Trust', 'Section 5 (mTLS)'],
    ['Firewall logging', 'CIS Control 8.5, PCI-DSS 10.1', 'Section 2 (iptables LOG), Section 3 (nft log)'],
    ['Security policy docs', 'ISO 27001 A.13, CIS Control 12', 'Section 8 (Policy Document)'],
    ]
    )

    # =====================================================================
    # PROJECT COMPLETE
    # =====================================================================

    db.h1('Project Complete')
    db.para(
    'You have built a comprehensive network security lab covering the core '
    'controls that protect enterprise networks:'
    )
    db.bullet('Stateful firewalling with iptables (legacy) and nftables (modern)')
    db.bullet('A private PKI with root CA, server certificates, and client certificates')
    db.bullet('TLS termination with Nginx and AEAD-only cipher suites')
    db.bullet('Mutual TLS (mTLS) for zero-trust service authentication')
    db.bullet('WireGuard VPN with encrypted tunnels verified via packet capture')
    db.bullet('Three-zone DMZ architecture with zone-based forwarding policies')
    db.bullet('Network security policy document mapped to cloud-native controls (AWS, Azure, GCP)')
    db.bullet('Automated compliance verification scripts')

    db.para(
    'These skills directly apply to cloud security groups (Module 3.1), '
    'Kubernetes NetworkPolicies (Module 5.2), and CI/CD security gates (Module 6.1).'
    )

    db.note('\U0001f4a1',
    'Next module: Module 3.1 \u2014 Cloud Platform Foundations (AWS & GCP). '
    'You will apply the segmentation and security group concepts from this '
    'module to cloud-native VPC design and IAM policies.')

    # =====================================================================
    # SAVE
    # =====================================================================


    # Save
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    db.save(
        os.path.join(base, 'docx', '2.2_Network-Security-Controls-Project.docx'),
        os.path.join(base, 'markdown', '2.2_Network-Security-Controls-Project.md'),
    )


if __name__ == '__main__':
    generate()
