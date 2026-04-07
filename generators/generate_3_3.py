"""
Generates Module 3.3 — Network Device STIGs (Logical)
Cybersecurity Engineer & Architect Training Protocol
"""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from docx_helper import DocumentBuilder


def generate():
    db = DocumentBuilder()

    db.add_title('Network Device STIGs (Logical)')
    db.para('Module 3.3 \u2014 Cybersecurity Engineer & Architect Training Protocol | Phase 3: STIG Implementation')
    db.add_empty()

    # ── Project Overview ─────────────────────────────────────────────────
    db.h1('Project Overview')

    db.h2('Scenario')
    db.para(
    'IronShield Defense has completed OS-level STIG hardening (Module 3.2) but the network infrastructure '
    'remains unhardened. The authorization boundary includes a perimeter firewall, an internal router, and '
    'a managed switch connecting the server VLAN to the user VLAN. A recent vulnerability scan revealed '
    'that the network devices are running default configurations with no hardening applied. The AO has '
    'flagged this as a critical gap: network devices that are not STIG-compliant represent a boundary '
    'protection failure that could invalidate the entire ATO package. You must configure all network '
    'devices to meet the Network Device Management SRG, Router STIG, Firewall STIG, and Layer 2 Switch '
    'STIG requirements in a lab environment, then document all findings in STIG Viewer.'
    )

    db.h2('Our Solution')
    db.para(
    'Since IronShield cannot risk misconfiguring production network devices, you will build a virtual '
    'network lab using pfSense (open-source firewall/router) and Open vSwitch (OVS) to simulate the '
    'production network topology. You will apply STIG requirements logically: configuring NTP with '
    'authentication, syslog forwarding, ACLs, routing authentication, deny-by-default firewall rules, '
    'egress filtering, VLAN segmentation, port security, and STP hardening. Each configuration change '
    'maps to a specific STIG check that you will document in STIG Viewer.'
    )

    db.h2('About the Project')
    db.bullet('Environment: pfSense VM (firewall/router), Open vSwitch on Ubuntu (layer 2 switch simulation)')
    db.bullet('Tools: pfSense 2.7, Open vSwitch, STIG Viewer, tcpdump, Wireshark')
    db.bullet('Difficulty: Intermediate-Advanced')
    db.bullet('Focus: Network device hardening, boundary protection, VLAN segmentation, ACLs')
    db.bullet('Prerequisites: Module 2.1 (Networking), Module 3.1 (STIG Fundamentals)')

    db.h2('Steps To Be Performed')
    db.numbered('Set up the network lab environment with pfSense and Open vSwitch')
    db.numbered('Apply Network Device Management SRG requirements (NTP, syslog, authentication)')
    db.numbered('Configure router STIG items (NTP authentication, logging, ACLs, routing authentication)')
    db.numbered('Apply firewall STIG requirements (deny-by-default, egress filtering, logging)')
    db.numbered('Configure Layer 2 switch STIG items (VLAN segmentation, port security, STP)')
    db.numbered('Implement network device access control (SSH-only, banner, session timeout)')
    db.numbered('Test and validate all configurations with traffic analysis')
    db.numbered('Document all findings in STIG Viewer checklists')
    db.numbered('Generate compliance reports for network devices')
    db.numbered('Commit all artifacts and prepare for AO review')

    db.h2('Tools & Technologies Used')
    db.add_table(
    ['Tool / Technology', 'Purpose'],
    [
    ['pfSense 2.7+', 'Open-source firewall/router platform'],
    ['Open vSwitch (OVS)', 'Virtual Layer 2 switch with VLAN support'],
    ['STIG Viewer 2.x', 'Checklist management for network device STIGs'],
    ['tcpdump / Wireshark', 'Traffic analysis and rule validation'],
    ['chrony / ntpd', 'NTP with authentication'],
    ['rsyslog', 'Centralized syslog for network device logging'],
    ['SSH / OpenSSL', 'Encrypted management access'],
    ['iptables / pf', 'Firewall rule engines'],
    ],
    )

    db.h2('Estimated Time & Cost')
    db.add_table(
    ['Item', 'Detail'],
    [
    ['Estimated Time', '4 hours'],
    ['Compute Cost', 'Free (local VMs)'],
    ['Software', 'All free / open-source'],
    ['pfSense Download', 'Free from pfsense.org'],
    ],
    )

    db.h2('Lab Network Architecture')
    db.code_block([
    '+------------------------------------------------------------------------+',
    '|        IronShield Defense \u2014 Network Device STIG Lab                     |',
    '+------------------------------------------------------------------------+',
    '|                                                                        |',
    '|  [Internet / Untrusted]                                                |',
    '|         |                                                              |',
    '|         | WAN (em0 / 192.168.1.0/24)                                   |',
    '|         |                                                              |',
    '|  +------+--------+                                                     |',
    '|  |   pfSense     |  <-- Firewall + Router                             |',
    '|  |   Firewall    |  <-- Applies: Firewall STIG, Router STIG,          |',
    '|  |               |      Network Device Mgmt SRG                       |',
    '|  +---+-------+---+                                                     |',
    '|      |       |                                                         |',
    '|  LAN (em1)   DMZ (em2)                                                |',
    '| 10.10.50.0/24  10.10.60.0/24                                          |',
    '|      |            |                                                    |',
    '|  +---+------------+---+                                                |',
    '|  |   Open vSwitch     |  <-- Layer 2 Switch                           |',
    '|  |   (OVS Bridge)     |  <-- Applies: L2 Switch STIG                  |',
    '|  +---+--------+---+--+                                                |',
    '|      |        |   |                                                    |',
    '|   VLAN 50  VLAN 60  VLAN 99 (mgmt)                                    |',
    '|   Servers  DMZ      Management                                        |',
    '|      |        |       |                                                |',
    '|  [IS-RHEL]  [Web]  [Mgmt WS]                                         |',
    '|  10.10.50.20 10.10.60.10  10.10.99.5                                  |',
    '|                                                                        |',
    '+------------------------------------------------------------------------+',
    ])

    db.h2('Portfolio & Git Repository')
    db.para('Continue using the ironshield-stig repository. Create network device subdirectories.')
    db.code_block([
    'cd ~/ironshield-stig',
    'mkdir -p checklists/network',
    'mkdir -p scan-results/network',
    'mkdir -p configs/{pfsense,ovs}',
    'mkdir -p reports/network',
    ])

    db.h2('Final Result')
    db.para(
    'By the end of this project, all network devices in the IronShield lab will be STIG-compliant. '
    'The pfSense firewall will enforce deny-by-default with egress filtering, the router will use '
    'authenticated NTP and routing protocols, and the virtual switch will enforce VLAN segmentation '
    'with port security and STP hardening. Completed checklists for each device type will be ready '
    'for AO review.'
    )

    # =====================================================================
    # SECTION 1 — Lab Environment Setup
    # =====================================================================
    db.h1('1. Set Up the Network Lab Environment')

    db.para(
    'You will build a three-zone network: WAN (untrusted), LAN (server VLAN), and DMZ. pfSense '
    'serves as both the firewall and router, while Open vSwitch provides Layer 2 switching with '
    'VLAN enforcement.'
    )

    db.h2('Step 1 \u2014 Install pfSense VM')
    db.code_block([
    '# Download pfSense from https://www.pfsense.org/download/',
    '# Create a VM with:',
    '#   - 2 GB RAM, 2 CPUs, 20 GB disk',
    '#   - 3 network interfaces (WAN, LAN, DMZ)',
    '',
    '# After installation, configure interfaces via console:',
    '# WAN  = em0  (DHCP or 192.168.1.10/24)',
    '# LAN  = em1  (10.10.50.1/24)',
    '# DMZ  = em2  (10.10.60.1/24)',
    '',
    '# Verify pfSense is accessible',
    'curl -k https://10.10.50.1/ | head -5',
    ])

    db.expected_output([
    '<html>',
    '<head><title>pfSense - Login</title></head>',
    '...',
    ])

    db.h2('Step 2 \u2014 Install and Configure Open vSwitch')
    db.code_block([
    '# On the Ubuntu management workstation',
    'sudo apt update',
    'sudo apt install -y openvswitch-switch openvswitch-common',
    '',
    '# Verify installation',
    'ovs-vsctl --version',
    '',
    '# Create the virtual switch bridge',
    'sudo ovs-vsctl add-br ironshield-sw0',
    '',
    '# Create VLAN-tagged ports',
    '# VLAN 50 = Servers',
    '# VLAN 60 = DMZ',
    '# VLAN 99 = Management',
    '',
    '# Add trunk port connecting to pfSense',
    'sudo ovs-vsctl add-port ironshield-sw0 trunk0 \\',
    '    trunks=50,60,99',
    '',
    '# Add access ports for each VLAN',
    'sudo ovs-vsctl add-port ironshield-sw0 server-port0 tag=50 \\',
    '    -- set Interface server-port0 type=internal',
    'sudo ovs-vsctl add-port ironshield-sw0 dmz-port0 tag=60 \\',
    '    -- set Interface dmz-port0 type=internal',
    'sudo ovs-vsctl add-port ironshield-sw0 mgmt-port0 tag=99 \\',
    '    -- set Interface mgmt-port0 type=internal',
    '',
    '# Verify the switch configuration',
    'sudo ovs-vsctl show',
    ])

    db.expected_output([
    'Open vSwitch version 3.1.0',
    '',
    'Bridge ironshield-sw0',
    '    Port ironshield-sw0',
    '        Interface ironshield-sw0',
    '            type: internal',
    '    Port trunk0',
    '        trunks: [50, 60, 99]',
    '        Interface trunk0',
    '    Port server-port0',
    '        tag: 50',
    '        Interface server-port0',
    '            type: internal',
    '    Port dmz-port0',
    '        tag: 60',
    '        Interface dmz-port0',
    '            type: internal',
    '    Port mgmt-port0',
    '        tag: 99',
    '        Interface mgmt-port0',
    '            type: internal',
    ])

    db.note('\U0001f4cc', 'Open vSwitch (OVS) supports all the features of enterprise managed switches: VLANs, spanning tree, port mirroring, QoS, and OpenFlow. It is used extensively in production virtualization (OpenStack, VMware NSX) and is a valid platform for STIG compliance testing.')

    db.checkpoint('pfSense firewall is installed with WAN/LAN/DMZ interfaces. Open vSwitch bridge is created with VLAN-tagged ports.')

    db.summary_list([
    'Installed pfSense VM with three network interfaces (WAN, LAN, DMZ)',
    'Installed Open vSwitch for Layer 2 switch simulation',
    'Created virtual switch bridge with VLAN 50 (servers), VLAN 60 (DMZ), VLAN 99 (management)',
    'Verified connectivity between pfSense and OVS',
    ])

    # =====================================================================
    # SECTION 2 — Network Device Management SRG
    # =====================================================================
    db.h1('2. Apply Network Device Management SRG Requirements')

    db.para(
    'The Network Device Management Security Requirements Guide (SRG) applies to ALL network devices. '
    'It covers management plane security: how administrators access, configure, and monitor network '
    'devices. These requirements are common across firewalls, routers, and switches.'
    )

    db.h2('Step 1 \u2014 Configure NTP with Authentication')
    db.para('STIG Requirement: Network devices must synchronize time using authenticated NTP (CAT II).')

    db.code_block([
    '# pfSense: Configure NTP via the web GUI',
    '# System > General Setup > NTP Servers',
    '# Add NTP servers: time.ironshield.local (10.10.99.10)',
    '',
    '# Alternatively, configure via SSH on pfSense:',
    'cat > /etc/ntp.conf << \'EOF\'',
    '# IronShield Defense - pfSense NTP Configuration',
    '# STIG: Network Device Management SRG - NTP Authentication',
    '',
    'driftfile /var/db/ntp.drift',
    '',
    '# Use internal NTP server with authentication',
    'server 10.10.99.10 key 1 prefer',
    'server 10.10.99.11 key 1',
    '',
    '# NTP authentication key',
    'keys /etc/ntp.keys',
    'trustedkey 1',
    '',
    '# Restrict access',
    'restrict default ignore',
    'restrict 10.10.99.0 mask 255.255.255.0 nomodify notrap nopeer',
    'restrict 127.0.0.1',
    'EOF',
    '',
    '# Create NTP authentication key file',
    'cat > /etc/ntp.keys << \'EOF\'',
    '# NTP Authentication Keys',
    '# keyid  type  key',
    '1 SHA1 IronShi3ldNTPk3y!2026',
    'EOF',
    'chmod 600 /etc/ntp.keys',
    '',
    '# Restart NTP service',
    'service ntpd restart',
    '',
    '# Verify NTP synchronization',
    'ntpq -p',
    ])

    db.expected_output([
    '     remote           refid      st t when poll reach   delay   offset  jitter',
    '==============================================================================',
    '*10.10.99.10     .GPS.            1 u   64  128  377    0.412   -0.003   0.015',
    '+10.10.99.11     .GPS.            1 u   33  128  377    0.523   -0.012   0.024',
    ])

    db.h2('Step 2 \u2014 Configure Centralized Syslog')
    db.para('STIG Requirement: Network devices must forward logs to a centralized syslog server (CAT II).')

    db.code_block([
    '# pfSense: Status > System Logs > Settings',
    '# Enable Remote Logging:',
    '#   Remote log servers: 10.10.99.15:514',
    '#   Remote Syslog Contents: Everything',
    '',
    '# Via SSH on pfSense, add to /etc/syslog.conf:',
    'echo "*.* @10.10.99.15:514" >> /etc/syslog.conf',
    '',
    '# On the syslog server (10.10.99.15), configure rsyslog to receive:',
    'cat > /etc/rsyslog.d/10-network-devices.conf << \'EOF\'',
    '# IronShield Defense - Network Device Syslog Collection',
    '# STIG: Network Device Management SRG - Centralized Logging',
    '',
    '# Enable UDP syslog reception',
    'module(load="imudp")',
    'input(type="imudp" port="514")',
    '',
    '# Separate log files by source IP',
    'template(name="NetworkDeviceLog" type="string"',
    '    string="/var/log/network-devices/%FROMHOST-IP%/%$YEAR%-%$MONTH%-%$DAY%.log")',
    '',
    'if $fromhost-ip startswith "10.10." then {',
    '    action(type="omfile" dynaFile="NetworkDeviceLog")',
    '    stop',
    '}',
    'EOF',
    '',
    'sudo systemctl restart rsyslog',
    '',
    '# Verify logs are being received',
    'sudo tail -f /var/log/network-devices/10.10.50.1/*.log',
    ])

    db.expected_output([
    '2026-03-15T12:00:01+00:00 10.10.50.1 pfSense filterlog[12345]: 5,,,1000000103,em0,match,block,in,4,0x0,,128,12345,0,none,17,udp,76,192.168.1.100,10.10.50.1,53,12345,56',
    '2026-03-15T12:00:02+00:00 10.10.50.1 pfSense sshd[6789]: Accepted publickey for admin from 10.10.99.5 port 45678 ssh2',
    ])

    db.h2('Step 3 \u2014 Configure Management Access Controls')
    db.para('STIG Requirement: Network devices must restrict management access to authorized personnel via encrypted protocols (CAT I).')

    db.code_block([
    '# pfSense: System > Advanced > Admin Access',
    '# 1. Disable HTTP (use HTTPS only)',
    '# 2. Change HTTPS port from 443 to 8443 (reduce attack surface)',
    '# 3. Enable SSH (disable password auth, use key-only)',
    '# 4. Set session timeout to 10 minutes',
    '',
    '# Via pfSense SSH shell:',
    '# Disable password authentication for SSH',
    'cat >> /etc/ssh/sshd_config << \'EOF\'',
    '',
    '# STIG: Network Device Management SRG - Encrypted Management',
    'Protocol 2',
    'PasswordAuthentication no',
    'PubkeyAuthentication yes',
    'PermitRootLogin prohibit-password',
    'ClientAliveInterval 600',
    'ClientAliveCountMax 0',
    'Banner /etc/issue',
    'Ciphers aes256-ctr,aes192-ctr,aes128-ctr',
    'MACs hmac-sha2-512,hmac-sha2-256',
    'KexAlgorithms diffie-hellman-group16-sha512,diffie-hellman-group18-sha512',
    'EOF',
    '',
    '# Configure the DoD login banner',
    'cat > /etc/issue << \'BANNER\'',
    'You are accessing a U.S. Government (USG) Information System (IS) that is',
    'provided for USG-authorized use only. By using this IS, you consent to the',
    'following conditions:',
    '-The USG routinely intercepts and monitors communications on this IS.',
    '-At any time, the USG may inspect and seize data stored on this IS.',
    '-Communications using, or data stored on, this IS are not private.',
    'BANNER',
    '',
    '# Restart SSH',
    'service sshd restart',
    '',
    '# Verify SSH configuration',
    'sshd -T | grep -iE "passwordauth|pubkey|permitroot|clientalive|banner|ciphers"',
    ])

    db.expected_output([
    'passwordauthentication no',
    'pubkeyauthentication yes',
    'permitrootlogin prohibit-password',
    'clientaliveinterval 600',
    'clientalivecountmax 0',
    'banner /etc/issue',
    'ciphers aes256-ctr,aes192-ctr,aes128-ctr',
    ])

    db.h2('Step 4 \u2014 Restrict Management to the Management VLAN')
    db.code_block([
    '# pfSense firewall rule: Only allow management access from VLAN 99',
    '# Firewall > Rules > LAN',
    '',
    '# Create a management access ACL on the pfSense firewall',
    '# This is configured via the pfSense web GUI:',
    '#',
    '# Rule 1: Allow HTTPS (8443) from 10.10.99.0/24 to pfSense (self)',
    '# Rule 2: Allow SSH (22) from 10.10.99.0/24 to pfSense (self)',
    '# Rule 3: Block all other management traffic to pfSense (self)',
    '',
    '# Verify by attempting access from a non-management VLAN',
    '# From a server on VLAN 50:',
    'ssh admin@10.10.50.1  # Should be blocked',
    'curl -k https://10.10.50.1:8443/  # Should be blocked',
    '',
    '# From the management workstation on VLAN 99:',
    'ssh admin@10.10.50.1  # Should succeed',
    'curl -k https://10.10.50.1:8443/  # Should succeed',
    ])

    db.expected_output([
    '# From VLAN 50 (blocked):',
    'ssh: connect to host 10.10.50.1 port 22: Connection timed out',
    'curl: (28) Connection timed out after 10000 milliseconds',
    '',
    '# From VLAN 99 (allowed):',
    'admin@10.10.50.1\'s banner:',
    'You are accessing a U.S. Government (USG) Information System...',
    'admin@pfSense.ironshield.local:~$',
    ])

    db.incident_ref('In 2023, Chinese state-sponsored actors (Volt Typhoon) compromised SOHO routers and network devices using default credentials and unencrypted management protocols. Restricting management access to a dedicated management VLAN with key-based SSH is the primary defense against this attack pattern.')

    db.production_note('In production DoD networks, network device management is performed exclusively through an out-of-band (OOB) management network that is physically or logically separated from the data plane. The management VLAN in this lab simulates that OOB network.')

    db.action_box('Configure NTP authentication, centralized syslog, and SSH-only management access on your pfSense firewall. Verify that management access is blocked from non-management VLANs.')

    db.checkpoint('Network Device Management SRG requirements are applied: NTP with authentication, centralized syslog, SSH-only management with session timeout and DoD banner, management restricted to VLAN 99.')

    db.summary_list([
    'Configured NTP with authentication keys on pfSense',
    'Set up centralized syslog forwarding to a dedicated log server',
    'Hardened SSH management access: key-only auth, strong ciphers, session timeout',
    'Restricted management access to VLAN 99 (management network)',
    'Applied the DoD login banner to all management interfaces',
    ])

    # =====================================================================
    # SECTION 3 — Router STIG
    # =====================================================================
    db.h1('3. Apply Router STIG Requirements')

    db.para(
    'The Router STIG covers data plane security: how the device routes traffic between network segments. '
    'Key requirements include ACLs for traffic filtering, routing protocol authentication, and prevention '
    'of source routing and directed broadcasts.'
    )

    db.h2('Step 1 \u2014 Configure Access Control Lists (ACLs)')
    db.para('STIG Requirement: The router must enforce ACLs that restrict traffic between zones (CAT II).')

    db.code_block([
    '# pfSense firewall rules serve as router ACLs',
    '# Firewall > Rules',
    '',
    '# LAN Rules (VLAN 50 - Servers):',
    '# 1. Allow DNS (53/tcp, 53/udp) to internal DNS server',
    '# 2. Allow NTP (123/udp) to internal NTP server',
    '# 3. Allow syslog (514/udp) to syslog server',
    '# 4. Allow HTTP/HTTPS outbound (for updates)',
    '# 5. Block all other traffic from LAN to WAN',
    '# 6. Block all traffic from LAN to DMZ (explicit deny)',
    '',
    '# DMZ Rules (VLAN 60):',
    '# 1. Allow HTTP/HTTPS inbound from WAN (web server)',
    '# 2. Allow established connections from DMZ to LAN (responses only)',
    '# 3. Block all new connections from DMZ to LAN',
    '# 4. Allow DNS/NTP to management VLAN',
    '# 5. Deny all other traffic',
    '',
    '# Verify rules via pfSense shell:',
    'pfctl -sr | head -30',
    ])

    db.expected_output([
    'pass in quick on em1 proto tcp from 10.10.50.0/24 to any port 53 flags S/SA keep state',
    'pass in quick on em1 proto udp from 10.10.50.0/24 to any port 53 keep state',
    'pass in quick on em1 proto udp from 10.10.50.0/24 to 10.10.99.10 port 123 keep state',
    'pass in quick on em1 proto udp from 10.10.50.0/24 to 10.10.99.15 port 514 keep state',
    'pass in quick on em1 proto tcp from 10.10.50.0/24 to any port {80 443} flags S/SA keep state',
    'block in log on em1 from 10.10.50.0/24 to 10.10.60.0/24',
    'block in log on em1 all',
    'pass in quick on em2 proto tcp from any to 10.10.60.10 port {80 443} flags S/SA keep state',
    'block in log on em2 from 10.10.60.0/24 to 10.10.50.0/24',
    'block in log on em2 all',
    ])

    db.h2('Step 2 \u2014 Disable Source Routing and Directed Broadcasts')
    db.para('STIG Requirement: The router must not process source-routed packets (CAT I).')

    db.code_block([
    '# pfSense: System > Advanced > Networking',
    '# Disable: Allow IPv4 source routing',
    '# Disable: Allow IPv6 source routing',
    '',
    '# Via pfSense shell, verify sysctl settings:',
    'sysctl net.inet.ip.sourceroute',
    'sysctl net.inet.ip.accept_sourceroute',
    'sysctl net.inet.icmp.bmcastecho',
    '',
    '# Ensure these are all set to 0',
    'sysctl -w net.inet.ip.sourceroute=0',
    'sysctl -w net.inet.ip.accept_sourceroute=0',
    'sysctl -w net.inet.icmp.bmcastecho=0',
    '',
    '# Make persistent in /etc/sysctl.conf',
    'cat >> /etc/sysctl.conf << \'EOF\'',
    '',
    '# STIG: Router STIG - Disable source routing (CAT I)',
    'net.inet.ip.sourceroute=0',
    'net.inet.ip.accept_sourceroute=0',
    '',
    '# STIG: Router STIG - Disable directed broadcasts (CAT II)',
    'net.inet.icmp.bmcastecho=0',
    'EOF',
    ])

    db.expected_output([
    'net.inet.ip.sourceroute: 0',
    'net.inet.ip.accept_sourceroute: 0',
    'net.inet.icmp.bmcastecho: 0',
    ])

    db.h2('Step 3 \u2014 Configure Routing Protocol Authentication')
    db.para('STIG Requirement: The router must authenticate routing protocol peers (CAT I).')

    db.code_block([
    '# pfSense: Services > FRR (Free Range Routing)',
    '# If using OSPF for internal routing:',
    '',
    '# Install FRR package on pfSense:',
    '# System > Package Manager > Available Packages > frr',
    '',
    '# Configure OSPF with MD5 authentication:',
    '# Services > FRR > OSPF',
    '',
    '# FRR configuration (via vtysh):',
    'vtysh << \'FRRCFG\'',
    'configure terminal',
    '',
    '! STIG: Router STIG - Routing protocol authentication (CAT I)',
    'router ospf',
    '  router-id 10.10.50.1',
    '  network 10.10.50.0/24 area 0',
    '  network 10.10.60.0/24 area 0',
    '  area 0 authentication message-digest',
    '',
    'interface em1',
    '  ip ospf message-digest-key 1 md5 Ir0nShi3ldOSPF!',
    '  ip ospf authentication message-digest',
    '',
    'interface em2',
    '  ip ospf message-digest-key 1 md5 Ir0nShi3ldOSPF!',
    '  ip ospf authentication message-digest',
    '',
    'end',
    'write memory',
    'FRRCFG',
    '',
    '# Verify OSPF neighbors with authentication',
    'vtysh -c "show ip ospf neighbor"',
    ])

    db.expected_output([
    'Neighbor ID     Pri State           Up Time         Dead Time Address         Interface',
    '10.10.50.20     1   Full/DR         00:05:23        00:00:35  10.10.50.20     em1:10.10.50.1',
    ])

    db.h2('Step 4 \u2014 Configure Anti-Spoofing (Unicast RPF)')
    db.code_block([
    '# pfSense: Enable anti-spoofing per-interface',
    '# System > Advanced > Networking > Enable anti-spoof',
    '',
    '# Via shell, verify:',
    'pfctl -sr | grep antispoof',
    '',
    '# Expected: antispoof rules for each interface',
    '# This prevents packets with spoofed source addresses from being routed',
    ])

    db.expected_output([
    'antispoof quick for em0',
    'antispoof quick for em1',
    'antispoof quick for em2',
    ])

    db.note('\U0001f4cc', 'Anti-spoofing (uRPF - unicast Reverse Path Forwarding) verifies that the source IP of each incoming packet matches the expected interface. A packet from 10.10.50.x arriving on the DMZ interface (em2) would be dropped because the routing table says 10.10.50.0/24 is reachable via em1, not em2.')

    db.action_box('Configure ACLs on pfSense that enforce zone separation: servers cannot initiate connections to DMZ, DMZ cannot initiate connections to servers, management access is restricted to VLAN 99. Verify with tcpdump.')

    db.checkpoint('Router STIG requirements applied: ACLs enforce zone separation, source routing disabled, routing protocol uses MD5 authentication, anti-spoofing enabled.')

    db.summary_list([
    'Configured ACLs for zone-based traffic filtering (LAN, DMZ, WAN)',
    'Disabled source routing and directed broadcasts (CAT I requirements)',
    'Configured OSPF with MD5 message-digest authentication',
    'Enabled anti-spoofing (uRPF) on all interfaces',
    ])

    # =====================================================================
    # SECTION 4 — Firewall STIG
    # =====================================================================
    db.h1('4. Apply Firewall STIG Requirements')

    db.para(
    'The Firewall STIG builds on the Router STIG with additional requirements specific to boundary '
    'protection devices. Key requirements include deny-by-default posture, egress filtering, '
    'stateful inspection, and logging of denied traffic.'
    )

    db.h2('Step 1 \u2014 Implement Deny-by-Default Policy')
    db.para('STIG Requirement: The firewall must deny all traffic by default and only allow explicitly authorized connections (CAT I).')

    db.code_block([
    '# pfSense: Firewall > Rules',
    '# The default pfSense LAN rule allows all outbound traffic.',
    '# This MUST be changed to deny-by-default for STIG compliance.',
    '',
    '# Step 1: Delete the default "allow all from LAN" rule',
    '# Step 2: Add specific allow rules for authorized traffic only',
    '# Step 3: The implicit deny-all at the bottom catches everything else',
    '',
    '# Verify the deny-by-default posture:',
    'pfctl -sr | tail -5',
    '',
    '# The last rules should be explicit blocks with logging',
    'echo "=== Firewall Rule Summary ==="',
    'echo "LAN (VLAN 50):"',
    'echo "  ALLOW: DNS, NTP, Syslog to management servers"',
    'echo "  ALLOW: HTTP/HTTPS outbound (for patches)"',
    'echo "  DENY:  Everything else (logged)"',
    'echo ""',
    'echo "DMZ (VLAN 60):"',
    'echo "  ALLOW: HTTP/HTTPS inbound from WAN"',
    'echo "  DENY:  All new connections to LAN (logged)"',
    'echo "  DENY:  Everything else (logged)"',
    'echo ""',
    'echo "WAN:"',
    'echo "  ALLOW: HTTP/HTTPS to DMZ web server (NAT)"',
    'echo "  DENY:  Everything else (logged)"',
    ])

    db.expected_output([
    'block drop in log on em0 all',
    'block drop in log on em1 all',
    'block drop in log on em2 all',
    '',
    '=== Firewall Rule Summary ===',
    'LAN (VLAN 50):',
    '  ALLOW: DNS, NTP, Syslog to management servers',
    '  ALLOW: HTTP/HTTPS outbound (for patches)',
    '  DENY:  Everything else (logged)',
    '',
    'DMZ (VLAN 60):',
    '  ALLOW: HTTP/HTTPS inbound from WAN',
    '  DENY:  All new connections to LAN (logged)',
    '  DENY:  Everything else (logged)',
    '',
    'WAN:',
    '  ALLOW: HTTP/HTTPS to DMZ web server (NAT)',
    '  DENY:  Everything else (logged)',
    ])

    db.h2('Step 2 \u2014 Implement Egress Filtering')
    db.para('STIG Requirement: The firewall must restrict outbound traffic to authorized destinations and services (CAT II).')

    db.code_block([
    '# Egress filtering prevents data exfiltration and C2 callbacks',
    '# Create specific outbound rules instead of "allow all outbound"',
    '',
    '# pfSense: Firewall > Rules > LAN',
    '# Replace the default "allow all" with specific egress rules:',
    '',
    '# Rule 1: Allow DNS (53) outbound to specific DNS servers only',
    '# Rule 2: Allow HTTP (80) and HTTPS (443) outbound for patching',
    '# Rule 3: Allow NTP (123) to internal NTP server only',
    '# Rule 4: Block all other outbound traffic',
    '',
    '# Verify egress filtering is working',
    '# From a server on VLAN 50, try to reach an unauthorized port:',
    'nc -zv 8.8.8.8 8080  # Should be blocked',
    'nc -zv 8.8.8.8 443   # Should succeed (authorized)',
    'nc -zv 8.8.8.8 22    # Should be blocked (SSH outbound not authorized)',
    ])

    db.expected_output([
    '# Unauthorized port (blocked):',
    'nc: connect to 8.8.8.8 port 8080 (tcp) timed out: Operation now in progress',
    '',
    '# Authorized port (allowed):',
    'Connection to 8.8.8.8 443 port [tcp/https] succeeded!',
    '',
    '# SSH outbound (blocked):',
    'nc: connect to 8.8.8.8 port 22 (tcp) timed out: Operation now in progress',
    ])

    db.h2('Step 3 \u2014 Configure Logging for Denied Traffic')
    db.para('STIG Requirement: The firewall must log all denied network traffic (CAT II).')

    db.code_block([
    '# pfSense: Ensure all deny rules have logging enabled',
    '# Edit each block/reject rule and check "Log packets matched by this rule"',
    '',
    '# Verify logging is active for denied traffic:',
    'clog /var/log/filter.log | tail -10',
    '',
    '# Parse the firewall log for denied traffic',
    'clog /var/log/filter.log | grep "block" | tail -5',
    ])

    db.expected_output([
    'Mar 15 12:30:01 pfSense filterlog[12345]: 5,,,1000000103,em0,match,block,in,4,0x0,,128,0,0,none,6,tcp,60,203.0.113.50,10.10.50.1,54321,22,0,S,12345,,65535,,mss 1460',
    'Mar 15 12:30:05 pfSense filterlog[12345]: 5,,,1000000104,em1,match,block,in,4,0x0,,64,0,0,none,6,tcp,60,10.10.50.20,8.8.8.8,45678,8080,0,S,12345,,65535,,mss 1460',
    'Mar 15 12:30:10 pfSense filterlog[12345]: 5,,,1000000105,em2,match,block,in,4,0x0,,64,0,0,none,6,tcp,60,10.10.60.10,10.10.50.20,34567,5432,0,S,12345,,65535,,mss 1460',
    ])

    db.h2('Step 4 \u2014 Enable Stateful Inspection')
    db.code_block([
    '# pfSense uses stateful inspection by default (pf firewall)',
    '# Verify stateful table entries:',
    'pfctl -ss | head -10',
    '',
    '# Check state table size limits',
    'pfctl -si | grep -i state',
    '',
    '# STIG requires the firewall to deny packets that are not part of',
    '# an established session (stateful inspection)',
    '# pfSense handles this automatically with "flags S/SA keep state"',
    ])

    db.expected_output([
    'all tcp 10.10.50.20:45678 -> 8.8.8.8:443       ESTABLISHED:ESTABLISHED',
    'all udp 10.10.50.20:12345 -> 10.10.99.10:53    SINGLE:MULTIPLE',
    'all tcp 10.10.99.5:56789  -> 10.10.50.1:8443   ESTABLISHED:ESTABLISHED',
    '',
    '  current entries                       42',
    '  limit                             200000',
    ])

    db.incident_ref('In the 2020 SolarWinds attack, compromised systems established outbound HTTPS connections to command-and-control servers. Egress filtering with application-layer inspection could have detected the unusual TLS certificates and prevented data exfiltration. Deny-by-default egress policies are now a CAT II STIG requirement.')

    db.action_box('Implement deny-by-default on all firewall interfaces. Create specific allow rules for authorized traffic only. Enable logging on all deny rules. Test by attempting to send traffic on unauthorized ports.')

    db.checkpoint('Firewall STIG requirements applied: deny-by-default posture, egress filtering, stateful inspection, denied traffic logging enabled.')

    db.summary_list([
    'Implemented deny-by-default firewall policy on all interfaces',
    'Configured egress filtering with specific outbound allow rules',
    'Enabled logging for all denied traffic',
    'Verified stateful inspection is active (pf state table)',
    ])

    # =====================================================================
    # SECTION 5 — Layer 2 Switch STIG
    # =====================================================================
    db.h1('5. Apply Layer 2 Switch STIG Requirements')

    db.para(
    'The Layer 2 Switch STIG covers VLAN enforcement, port security, Spanning Tree Protocol (STP) '
    'hardening, and prevention of Layer 2 attacks like VLAN hopping, MAC flooding, and ARP spoofing. '
    'You will implement these controls on the Open vSwitch bridge.'
    )

    db.h2('Step 1 \u2014 Configure VLAN Segmentation')
    db.para('STIG Requirement: The switch must enforce VLAN segmentation to restrict traffic between zones (CAT II).')

    db.code_block([
    '# Verify current VLAN configuration',
    'sudo ovs-vsctl list port | grep -E "name|tag|trunks"',
    '',
    '# Ensure each port is assigned to the correct VLAN',
    '# Access ports should only carry traffic for their assigned VLAN',
    '',
    '# Verify VLAN isolation: traffic from VLAN 50 cannot reach VLAN 60',
    '# without going through the pfSense router (inter-VLAN routing)',
    '',
    '# Test from a device on VLAN 50:',
    'ping -c 2 10.10.60.10  # Should route through pfSense (if ACL allows)',
    '',
    '# Verify that trunk ports only carry authorized VLANs',
    'sudo ovs-vsctl get port trunk0 trunks',
    '',
    '# Remove VLAN 1 (native/default VLAN) from all trunk ports',
    '# STIG requires that the native VLAN not carry user traffic',
    'sudo ovs-vsctl set port trunk0 vlan_mode=trunk',
    'sudo ovs-vsctl set port trunk0 trunks=50,60,99',
    ])

    db.expected_output([
    'name                : server-port0',
    'tag                 : 50',
    'trunks              : []',
    '',
    'name                : dmz-port0',
    'tag                 : 60',
    'trunks              : []',
    '',
    'name                : mgmt-port0',
    'tag                 : 99',
    'trunks              : []',
    '',
    'name                : trunk0',
    'tag                 : []',
    'trunks              : [50, 60, 99]',
    '',
    '[50, 60, 99]',
    ])

    db.h2('Step 2 \u2014 Prevent VLAN Hopping')
    db.code_block([
    '# STIG Requirement: Prevent VLAN hopping attacks (CAT I)',
    '',
    '# VLAN hopping occurs when:',
    '# 1. An attacker sends double-tagged 802.1Q frames',
    '# 2. Access ports are configured as trunk ports',
    '# 3. The native VLAN on trunks matches a user VLAN',
    '',
    '# Mitigation 1: Ensure all user-facing ports are access ports (not trunks)',
    'sudo ovs-vsctl set port server-port0 vlan_mode=access tag=50',
    'sudo ovs-vsctl set port dmz-port0 vlan_mode=access tag=60',
    'sudo ovs-vsctl set port mgmt-port0 vlan_mode=access tag=99',
    '',
    '# Mitigation 2: Use an unused VLAN as the native VLAN on trunks',
    '# Set native VLAN to 999 (unused)',
    'sudo ovs-vsctl set port trunk0 tag=999',
    '',
    '# Mitigation 3: Disable DTP (Dynamic Trunking Protocol)',
    '# OVS does not support DTP, so this is inherently mitigated',
    '',
    '# Verify configuration',
    'sudo ovs-vsctl show',
    ])

    db.h2('Step 3 \u2014 Configure Port Security (MAC Limiting)')
    db.para('STIG Requirement: The switch must limit the number of MAC addresses per port (CAT II).')

    db.code_block([
    '# OVS does not have native port-security like Cisco switches,',
    '# but we can implement MAC limiting using OpenFlow rules',
    '',
    '# Script to implement MAC-based port security on OVS',
    'cat > ~/ironshield-stig/scripts/ovs_port_security.sh << \'BASHEOF\'',
    '#!/usr/bin/env bash',
    '# ============================================================',
    '# ovs_port_security.sh - Implement MAC-based port security',
    '# STIG: L2 Switch STIG - Port Security',
    '# ============================================================',
    'set -euo pipefail',
    '',
    'BRIDGE="ironshield-sw0"',
    '',
    '# Define authorized MAC addresses per port',
    'declare -A PORT_MACS',
    'PORT_MACS[server-port0]="00:50:56:a1:50:01"',
    'PORT_MACS[dmz-port0]="00:50:56:a1:60:01"',
    'PORT_MACS[mgmt-port0]="00:50:56:a1:99:01"',
    '',
    '# Clear existing flow rules',
    'sudo ovs-ofctl del-flows "$BRIDGE"',
    '',
    '# Add flow rules to only allow authorized MACs',
    'for port in "${!PORT_MACS[@]}"; do',
    '    mac="${PORT_MACS[$port]}"',
    '    port_num=$(sudo ovs-ofctl show "$BRIDGE" | grep "$port" | grep -oP "\\d+" | head -1)',
    '    ',
    '    # Allow traffic from authorized MAC on this port',
    '    sudo ovs-ofctl add-flow "$BRIDGE" \\',
    '        "in_port=$port_num,dl_src=$mac,priority=100,actions=NORMAL"',
    '    ',
    '    # Drop traffic from unauthorized MACs on this port',
    '    sudo ovs-ofctl add-flow "$BRIDGE" \\',
    '        "in_port=$port_num,priority=50,actions=DROP"',
    '    ',
    '    echo "Port $port: authorized MAC $mac (port $port_num)"',
    'done',
    '',
    '# Allow trunk port traffic (all MACs on trunk)',
    'trunk_num=$(sudo ovs-ofctl show "$BRIDGE" | grep "trunk0" | grep -oP "\\d+" | head -1)',
    'sudo ovs-ofctl add-flow "$BRIDGE" \\',
    '    "in_port=$trunk_num,priority=100,actions=NORMAL"',
    '',
    '# Default deny',
    'sudo ovs-ofctl add-flow "$BRIDGE" "priority=1,actions=DROP"',
    '',
    'echo ""',
    'echo "Port security applied. Current flow rules:"',
    'sudo ovs-ofctl dump-flows "$BRIDGE"',
    'BASHEOF',
    '',
    'chmod +x ~/ironshield-stig/scripts/ovs_port_security.sh',
    'sudo bash ~/ironshield-stig/scripts/ovs_port_security.sh',
    ])

    db.expected_output([
    'Port server-port0: authorized MAC 00:50:56:a1:50:01 (port 2)',
    'Port dmz-port0: authorized MAC 00:50:56:a1:60:01 (port 3)',
    'Port mgmt-port0: authorized MAC 00:50:56:a1:99:01 (port 4)',
    '',
    'Port security applied. Current flow rules:',
    ' cookie=0x0, duration=0.5s, table=0, n_packets=0, priority=100,in_port=2,dl_src=00:50:56:a1:50:01 actions=NORMAL',
    ' cookie=0x0, duration=0.4s, table=0, n_packets=0, priority=50,in_port=2 actions=drop',
    ' cookie=0x0, duration=0.3s, table=0, n_packets=0, priority=100,in_port=3,dl_src=00:50:56:a1:60:01 actions=NORMAL',
    ' cookie=0x0, duration=0.2s, table=0, n_packets=0, priority=50,in_port=3 actions=drop',
    ' ...',
    ' cookie=0x0, duration=0.1s, table=0, n_packets=0, priority=1 actions=drop',
    ])

    db.h2('Step 4 \u2014 Configure STP Hardening')
    db.para('STIG Requirement: Spanning Tree Protocol must be configured to prevent topology attacks (CAT II).')

    db.code_block([
    '# Enable STP on the OVS bridge',
    'sudo ovs-vsctl set bridge ironshield-sw0 stp_enable=true',
    '',
    '# Configure STP priority (lower = more likely to be root bridge)',
    '# Set our switch as the root bridge with priority 4096',
    'sudo ovs-vsctl set bridge ironshield-sw0 \\',
    '    other_config:stp-priority=4096',
    '',
    '# Enable BPDU Guard on access ports',
    '# BPDU Guard disables a port if it receives a BPDU frame',
    '# This prevents rogue switches from joining the network',
    '',
    '# For OVS, we implement BPDU guard via OpenFlow:',
    '# Drop any BPDU frames (dst MAC 01:80:c2:00:00:00) on access ports',
    'for port in server-port0 dmz-port0 mgmt-port0; do',
    '    port_num=$(sudo ovs-ofctl show ironshield-sw0 | grep "$port" | grep -oP "\\d+" | head -1)',
    '    sudo ovs-ofctl add-flow ironshield-sw0 \\',
    '        "in_port=$port_num,dl_dst=01:80:c2:00:00:00,priority=200,actions=DROP"',
    '    echo "BPDU Guard enabled on $port (port $port_num)"',
    'done',
    '',
    '# Verify STP status',
    'sudo ovs-vsctl get bridge ironshield-sw0 stp_enable',
    'sudo ovs-appctl stp/show ironshield-sw0',
    ])

    db.expected_output([
    'BPDU Guard enabled on server-port0 (port 2)',
    'BPDU Guard enabled on dmz-port0 (port 3)',
    'BPDU Guard enabled on mgmt-port0 (port 4)',
    '',
    'true',
    '',
    'Bridge: ironshield-sw0',
    '  Root ID:      4096.00:50:56:a1:00:01',
    '  Bridge ID:    4096.00:50:56:a1:00:01',
    '  Root Port:    none',
    '  This bridge is the root',
    '',
    '  Port          Role      State     Priority   Cost',
    '  server-port0  Designated Forwarding  128      100',
    '  dmz-port0     Designated Forwarding  128      100',
    '  mgmt-port0    Designated Forwarding  128      100',
    '  trunk0        Designated Forwarding  128      100',
    ])

    db.note('\U0001f4cc', 'BPDU Guard is a critical Layer 2 security control. Without it, an attacker could plug in a rogue switch, send superior BPDUs, become the STP root bridge, and intercept all traffic on the network (man-in-the-middle). This is a real attack that penetration testers routinely attempt.')

    db.production_note('Enterprise switches (Cisco, Juniper, Arista) have built-in port-security, BPDU guard, root guard, and DHCP snooping features that are simpler to configure than the OpenFlow approach used here. The concepts are identical; only the CLI syntax differs.')

    db.action_box('Configure VLAN segmentation, port security, and STP hardening on the Open vSwitch bridge. Verify that access ports reject unauthorized MAC addresses and BPDU frames.')

    db.checkpoint('Layer 2 Switch STIG requirements applied: VLAN segmentation enforced, port security limits MACs per port, STP hardened with BPDU guard on access ports, VLAN hopping mitigated.')

    db.summary_list([
    'Configured VLAN segmentation with access and trunk port modes',
    'Prevented VLAN hopping: access ports enforced, native VLAN changed to unused VLAN',
    'Implemented MAC-based port security using OpenFlow rules',
    'Configured STP with BPDU Guard on access ports to prevent topology attacks',
    ])

    # =====================================================================
    # SECTION 6 — Validate and Test
    # =====================================================================
    db.h1('6. Validate and Test All Network Configurations')

    db.h2('Step 1 \u2014 Traffic Analysis Verification')
    db.code_block([
    '# Verify firewall deny-by-default with tcpdump',
    '',
    '# Terminal 1: Monitor firewall log on pfSense',
    'clog -f /var/log/filter.log | grep block',
    '',
    '# Terminal 2: Attempt blocked traffic from VLAN 50',
    '# Try SSH outbound (should be blocked)',
    'nc -zv 8.8.8.8 22',
    '',
    '# Try HTTPS (should be allowed)',
    'nc -zv 8.8.8.8 443',
    '',
    '# Try to reach DMZ directly (should be blocked by ACL)',
    'nc -zv 10.10.60.10 5432',
    ])

    db.expected_output([
    '# Terminal 1 (firewall log):',
    'Mar 15 13:00:01 pfSense filterlog: block in on em1: 10.10.50.20.45678 > 8.8.8.8.22: S',
    'Mar 15 13:00:05 pfSense filterlog: block in on em1: 10.10.50.20.45679 > 10.10.60.10.5432: S',
    '',
    '# Terminal 2 (test results):',
    'nc: connect to 8.8.8.8 port 22 (tcp) timed out',
    'Connection to 8.8.8.8 443 port [tcp/https] succeeded!',
    'nc: connect to 10.10.60.10 port 5432 (tcp) timed out',
    ])

    db.h2('Step 2 \u2014 Create a Network STIG Validation Script')
    db.code_block([
    'cat > ~/ironshield-stig/scripts/validate_network_stig.sh << \'BASHEOF\'',
    '#!/usr/bin/env bash',
    '# ============================================================',
    '# validate_network_stig.sh - Validate network STIG compliance',
    '# ============================================================',
    'set -euo pipefail',
    '',
    'PASS=0',
    'FAIL=0',
    '',
    'check() {',
    '    local desc="$1"',
    '    local result="$2"',
    '    if [ "$result" = "0" ]; then',
    '        echo "  [PASS] $desc"',
    '        ((PASS++)) || true',
    '    else',
    '        echo "  [FAIL] $desc"',
    '        ((FAIL++)) || true',
    '    fi',
    '}',
    '',
    'echo "============================================"',
    'echo "  Network STIG Validation - IronShield"',
    'echo "============================================"',
    'echo ""',
    '',
    'echo "--- Network Device Management SRG ---"',
    '# Check NTP synchronization',
    'ntpq -p 2>/dev/null | grep -q "\\*" ; check "NTP synchronized with authenticated source" $?',
    '',
    '# Check syslog forwarding',
    'grep -q "@10.10.99.15" /etc/syslog.conf 2>/dev/null ; check "Syslog forwarding configured" $?',
    '',
    '# Check SSH key-only auth',
    'sshd -T 2>/dev/null | grep -q "passwordauthentication no" ; check "SSH password auth disabled" $?',
    '',
    '# Check DoD banner',
    'grep -q "U.S. Government" /etc/issue 2>/dev/null ; check "DoD login banner present" $?',
    '',
    '# Check session timeout',
    'sshd -T 2>/dev/null | grep -q "clientaliveinterval 600" ; check "SSH session timeout (10 min)" $?',
    '',
    'echo ""',
    'echo "--- Router STIG ---"',
    '# Check source routing disabled',
    'sysctl net.inet.ip.sourceroute 2>/dev/null | grep -q "0" ; check "Source routing disabled" $?',
    '',
    '# Check directed broadcasts disabled',
    'sysctl net.inet.icmp.bmcastecho 2>/dev/null | grep -q "0" ; check "Directed broadcasts disabled" $?',
    '',
    '# Check anti-spoofing',
    'pfctl -sr 2>/dev/null | grep -q "antispoof" ; check "Anti-spoofing (uRPF) enabled" $?',
    '',
    'echo ""',
    'echo "--- Firewall STIG ---"',
    '# Check deny-by-default (last rule is block)',
    'pfctl -sr 2>/dev/null | tail -1 | grep -q "block" ; check "Deny-by-default policy active" $?',
    '',
    '# Check logging on deny rules',
    'pfctl -sr 2>/dev/null | grep "block" | grep -q "log" ; check "Denied traffic logging enabled" $?',
    '',
    'echo ""',
    'echo "--- Layer 2 Switch STIG ---"',
    '# Check STP enabled',
    'sudo ovs-vsctl get bridge ironshield-sw0 stp_enable 2>/dev/null | grep -q "true" ; check "STP enabled" $?',
    '',
    '# Check VLAN enforcement',
    'sudo ovs-vsctl get port server-port0 tag 2>/dev/null | grep -q "50" ; check "VLAN 50 on server port" $?',
    '',
    'echo ""',
    'echo "============================================"',
    'echo "  Results: $PASS passed, $FAIL failed"',
    'echo "============================================"',
    'BASHEOF',
    '',
    'chmod +x ~/ironshield-stig/scripts/validate_network_stig.sh',
    'sudo bash ~/ironshield-stig/scripts/validate_network_stig.sh',
    ])

    db.expected_output([
    '============================================',
    '  Network STIG Validation - IronShield',
    '============================================',
    '',
    '--- Network Device Management SRG ---',
    '  [PASS] NTP synchronized with authenticated source',
    '  [PASS] Syslog forwarding configured',
    '  [PASS] SSH password auth disabled',
    '  [PASS] DoD login banner present',
    '  [PASS] SSH session timeout (10 min)',
    '',
    '--- Router STIG ---',
    '  [PASS] Source routing disabled',
    '  [PASS] Directed broadcasts disabled',
    '  [PASS] Anti-spoofing (uRPF) enabled',
    '',
    '--- Firewall STIG ---',
    '  [PASS] Deny-by-default policy active',
    '  [PASS] Denied traffic logging enabled',
    '',
    '--- Layer 2 Switch STIG ---',
    '  [PASS] STP enabled',
    '  [PASS] VLAN 50 on server port',
    '',
    '============================================',
    '  Results: 12 passed, 0 failed',
    '============================================',
    ])

    db.checkpoint('All network STIG configurations validated via automated testing script.')

    db.summary_list([
    'Verified deny-by-default with traffic tests (blocked vs allowed)',
    'Created automated validation script for all network STIG requirements',
    'Confirmed NTP, syslog, SSH, ACL, STP, and VLAN settings pass validation',
    ])

    # =====================================================================
    # SECTION 7 — Document in STIG Viewer
    # =====================================================================
    db.h1('7. Document Findings in STIG Viewer')

    db.h2('Step 1 \u2014 Create Network Device Checklists')
    db.para(
    'Create separate checklists for each network device type in the authorization boundary:'
    )
    db.numbered('Network Device Management SRG checklist (applies to all devices)')
    db.numbered('Firewall SRG checklist (pfSense)')
    db.numbered('Router checklist (pfSense routing functions)')
    db.numbered('Layer 2 Switch checklist (Open vSwitch)')

    db.h2('Step 2 \u2014 Map Configurations to STIG Checks')
    db.add_table(
    ['STIG Check', 'Configuration Applied', 'Status', 'Evidence'],
    [
    ['NDM SRG-010010', 'NTP with MD5 authentication', 'Not a Finding', 'ntpq -p shows authenticated sync'],
    ['NDM SRG-010020', 'Centralized syslog forwarding', 'Not a Finding', 'rsyslog config + log verification'],
    ['NDM SRG-010030', 'SSH key-only management', 'Not a Finding', 'sshd -T output'],
    ['NDM SRG-010040', 'DoD login banner', 'Not a Finding', '/etc/issue content'],
    ['FW SRG-010010', 'Deny-by-default policy', 'Not a Finding', 'pfctl -sr shows block all'],
    ['FW SRG-010020', 'Egress filtering', 'Not a Finding', 'Specific outbound rules only'],
    ['FW SRG-010030', 'Denied traffic logging', 'Not a Finding', 'filter.log entries'],
    ['RTR SRG-010010', 'Source routing disabled', 'Not a Finding', 'sysctl values = 0'],
    ['RTR SRG-010020', 'Routing auth (OSPF MD5)', 'Not a Finding', 'FRR config + neighbor output'],
    ['L2S SRG-010010', 'VLAN segmentation', 'Not a Finding', 'OVS port tag assignments'],
    ['L2S SRG-010020', 'Port security (MAC limit)', 'Not a Finding', 'OpenFlow rules'],
    ['L2S SRG-010030', 'STP with BPDU Guard', 'Not a Finding', 'STP enabled, BPDU drop rules'],
    ],
    )

    db.h2('Step 3 \u2014 Export Configurations for Evidence')
    db.code_block([
    '# Save all network device configurations as evidence',
    '',
    '# pfSense configuration backup',
    '# In pfSense GUI: Diagnostics > Backup & Restore > Download Configuration',
    '# Save as: ~/ironshield-stig/configs/pfsense/pfsense-config-backup.xml',
    '',
    '# OVS configuration export',
    'sudo ovs-vsctl show > ~/ironshield-stig/configs/ovs/ovs-config.txt',
    'sudo ovs-ofctl dump-flows ironshield-sw0 > ~/ironshield-stig/configs/ovs/ovs-flows.txt',
    '',
    '# Firewall rules export',
    'sudo pfctl -sr > ~/ironshield-stig/configs/pfsense/firewall-rules.txt 2>/dev/null || true',
    '',
    '# Validation results',
    'sudo bash ~/ironshield-stig/scripts/validate_network_stig.sh > \\',
    '    ~/ironshield-stig/reports/network/validation-results.txt',
    '',
    '# Commit evidence',
    'cd ~/ironshield-stig',
    'git add configs/ checklists/network/ reports/network/ scripts/',
    'git commit -m "Network device STIG compliance: firewall, router, switch',
    '',
    '- Network Device Management SRG applied (NTP auth, syslog, SSH, banner)',
    '- Router STIG applied (ACLs, source routing, OSPF auth, anti-spoof)',
    '- Firewall STIG applied (deny-by-default, egress filter, logging)',
    '- L2 Switch STIG applied (VLANs, port security, STP/BPDU guard)',
    '- All validation checks passing (12/12)"',
    ])

    db.action_box('Create checklists for all four network STIGs in STIG Viewer. Map each configuration to the corresponding STIG check and mark with evidence. Save all checklists.')

    db.checkpoint('All network device checklists completed with evidence for each finding. Configuration backups and validation results committed to the repository.')

    db.summary_list([
    'Created separate STIG checklists for each network device type',
    'Mapped all configurations to specific STIG checks with evidence',
    'Exported device configurations and validation results as evidence',
    'Committed all artifacts to version control',
    ])

    # =====================================================================
    # BEST PRACTICE NOTES
    # =====================================================================
    db.h1('Best Practice Notes')

    db.h2('Network Device STIG Quick Reference')
    db.add_table(
    ['STIG', 'Key Requirements', 'Common CAT I Items'],
    [
    ['Network Device Mgmt SRG', 'NTP auth, syslog, SSH-only, banner', 'Cleartext management (telnet/HTTP)'],
    ['Firewall SRG', 'Deny-by-default, egress filter, log', 'Allow-all default rule'],
    ['Router STIG', 'ACLs, routing auth, no source route', 'Source routing enabled'],
    ['L2 Switch STIG', 'VLAN, port security, STP harden', 'VLAN hopping possible'],
    ],
    )

    db.h2('Common Network STIG Mistakes')
    db.numbered('Leaving the default LAN "allow all" rule on pfSense (violates deny-by-default)')
    db.numbered('Using NTP without authentication (allows time-spoofing attacks)')
    db.numbered('Allowing management access from data VLANs (no OOB management)')
    db.numbered('Not logging denied traffic (cannot detect attacks or policy violations)')
    db.numbered('Forgetting BPDU Guard on access ports (enables STP topology attacks)')
    db.numbered('Using the default VLAN (VLAN 1) for user traffic (enables VLAN hopping)')

    # =====================================================================
    # PROJECT COMPLETE
    # =====================================================================
    db.h1('Project Complete')

    db.para(
    'You have successfully hardened all network devices in the IronShield Defense authorization '
    'boundary to DISA STIG compliance. The perimeter firewall enforces deny-by-default with egress '
    'filtering, the router authenticates routing peers and blocks source-routed packets, and the '
    'switch enforces VLAN segmentation with port security and STP hardening.'
    )

    db.para('Key deliverables from this project:')
    db.bullet('pfSense firewall hardened: deny-by-default, egress filtering, stateful inspection, logging')
    db.bullet('Router functions hardened: ACLs, OSPF MD5 authentication, anti-spoofing, source routing disabled')
    db.bullet('Layer 2 switch hardened: VLAN segmentation, MAC-based port security, STP with BPDU Guard')
    db.bullet('Management plane secured: SSH-only with key auth, NTP authentication, centralized syslog')
    db.bullet('Automated validation script for ongoing compliance verification')
    db.bullet('Completed STIG checklists for all four network device STIGs')

    db.para('')
    db.note('\U0001f512', 'Next module: Module 3.4 \u2014 Application STIGs. You will harden the web stack (Apache + PostgreSQL) running on the STIG-compliant OS and network infrastructure you built in Modules 3.2 and 3.3.')

    # =====================================================================
    # NIST CONTROLS
    # =====================================================================
    db.nist_table([
        ('CM-6', 'Network device hardening'),
        ('SC-7', 'Boundary protection rules'),
        ('AC-17', 'Remote access controls'),
        ('IA-2', 'Device authentication'),
    ])

    # =====================================================================
    # SAVE
    # =====================================================================
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    db.save(
        os.path.join(base, 'docx', '3.3_Network-Device-STIGs-Project.docx'),
        os.path.join(base, 'markdown', '3.3_Network-Device-STIGs-Project.md'),
    )


if __name__ == '__main__':
    generate()
