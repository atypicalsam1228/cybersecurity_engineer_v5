"""
Generates Module 1.2 — Linux Hardening
Cybersecurity Engineer & Architect Training Protocol
"""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from docx_helper import DocumentBuilder


def generate():
    db = DocumentBuilder()

    db.add_title('Linux System Hardening & CIS Compliance')
    db.para('Module 1.2 \u2014 Hardening a Linux Server Against CIS Benchmarks')
    db.para('')

    # ── Project Overview ─────────────────────────────────────────────────
    db.h1('Project Overview')

    db.h2('Scenario')
    db.para(
    'You are a Security Engineer at IronGate Infrastructure, a hosting provider that manages '
    'Linux servers for regulated clients in healthcare and financial services. A recent audit '
    'flagged several servers as non-compliant with CIS (Center for Internet Security) benchmarks. '
    'Your manager has assigned you to harden a fresh Ubuntu 22.04 server, document every change, '
    'and set up automated patching so the environment stays compliant between audit cycles.'
    )

    db.h2('Our Solution')
    db.para(
    'In this project, you will systematically harden an Ubuntu 22.04 VM by working through '
    'CIS Benchmark controls. You will disable unnecessary services, remove unused packages, '
    'lock down SSH with key-based authentication, audit SUID/SGID binaries, configure AppArmor, '
    'and set up unattended-upgrades for automated security patching. Each section maps to '
    'specific CIS Benchmark control numbers so you understand the compliance framework.'
    )

    db.h2('About the Project')
    db.bullet('Operating System: Ubuntu 22.04 LTS (Server)')
    db.bullet('Environment: Local VM (VirtualBox, UTM, or VMware)')
    db.bullet('Difficulty: Beginner to Intermediate')
    db.bullet('Focus: CIS compliance, system hardening, patch automation')
    db.bullet('Prerequisites: Module 1.1 (Linux Administration Fundamentals)')

    db.h2('Steps To Be Performed')
    db.numbered('Set up the lab environment and take a pre-hardening baseline')
    db.numbered('Disable unnecessary services and remove unused packages')
    db.numbered('Harden SSH with key-based authentication and secure configuration')
    db.numbered('Audit and remediate filesystem permissions, SUID/SGID binaries')
    db.numbered('Configure AppArmor mandatory access control')
    db.numbered('Set up automated patching with unattended-upgrades')
    db.numbered('Run a post-hardening audit and compare against baseline')
    db.numbered('Verify and test the hardened system')

    db.h2('Tools & Technologies Used')
    db.add_table(
    ['Tool / Technology', 'Purpose'],
    [
    ['Ubuntu 22.04 LTS', 'Target server to be hardened'],
    ['CIS Benchmarks (Ubuntu)', 'Industry-standard hardening guidelines'],
    ['OpenSSH Server', 'Remote access service to be hardened'],
    ['ssh-keygen / ssh-copy-id', 'SSH key pair management'],
    ['AppArmor', 'Mandatory access control framework'],
    ['unattended-upgrades', 'Automated security patch management'],
    ['systemctl', 'Service management and disabling'],
    ['find / stat / chmod', 'Filesystem permission auditing'],
    ['lynis', 'Open-source security auditing tool'],
    ['VirtualBox / UTM', 'Local VM for safe lab environment'],
    ],
    )

    db.h2('Estimated Time & Cost')
    db.add_table(
    ['Item', 'Detail'],
    [
    ['Estimated Time', '2.5 hours'],
    ['Compute Cost', 'Free (local VM)'],
    ['Cloud Services', 'None required'],
    ['Software', 'All free / open-source'],
    ],
    )

    db.h2('Architectural Diagram')
    db.code_block([
    '+-------------------------------------------------------------------+',
    '|                  Linux Hardening Workflow                         |',
    '+-------------------------------------------------------------------+',
    '|                                                                   |',
    '|  +------------------+     +-------------------+                   |',
    '|  | Pre-Hardening    |     | CIS Benchmark     |                   |',
    '|  | Baseline (lynis) | --> | Control Mapping   |                   |',
    '|  +------------------+     +-------------------+                   |',
    '|           |                        |                              |',
    '|           v                        v                              |',
    '|  +-----------------------------------------------------------+   |',
    '|  |              Hardening Steps                              |   |',
    '|  |                                                           |   |',
    '|  |  1. Disable Services    4. SUID/SGID Audit               |   |',
    '|  |  2. Remove Packages     5. AppArmor Config               |   |',
    '|  |  3. SSH Hardening       6. Patch Automation              |   |',
    '|  +-----------------------------------------------------------+   |',
    '|           |                                                      |',
    '|           v                                                      |',
    '|  +------------------+     +-------------------+                   |',
    '|  | Post-Hardening   |     | Compliance Report |                   |',
    '|  | Audit (lynis)    | --> | (Before vs After) |                   |',
    '|  +------------------+     +-------------------+                   |',
    '|                                                                   |',
    '+-------------------------------------------------------------------+',
    ])

    db.h2('Final Result')
    db.para(
    'At the end of this project you will have a fully hardened Ubuntu 22.04 server that passes '
    'key CIS Benchmark controls. You will have documented before-and-after audit scores, '
    'configured SSH for key-only authentication, locked down filesystem permissions, enabled '
    'AppArmor enforcement, and automated security patching. You will understand how regulated '
    'industries use CIS Benchmarks as a compliance framework and how to systematically harden '
    'any Linux system.'
    )

    # =====================================================================
    # SECTION 1 — Lab Setup & Pre-Hardening Baseline
    # =====================================================================
    db.h1('1. Lab Setup & Pre-Hardening Baseline')

    db.para(
    'Before making any changes, capture a baseline audit of the system. This gives you a '
    '"before" snapshot to compare against after hardening, which is exactly how auditors '
    'verify compliance improvements.'
    )

    db.h2('Step 1 \u2014 Prepare the VM')
    db.para('Start with a fresh Ubuntu 22.04 Server installation. Ensure you have:')
    db.bullet('At least 2 GB RAM and 20 GB disk allocated to the VM')
    db.bullet('Network adapter set to NAT or Bridged mode')
    db.bullet('A non-root user with sudo access (created during OS installation)')

    db.code_block([
    '# Verify your system',
    'lsb_release -a',
    'uname -r',
    'whoami',
    'id',
    ])
    db.expected_output([
    'Distributor ID:  Ubuntu',
    'Description:     Ubuntu 22.04.4 LTS',
    'Release:         22.04',
    'Codename:        jammy',
    '',
    '5.15.0-100-generic',
    '',
    'admin',
    'uid=1000(admin) gid=1000(admin) groups=1000(admin),27(sudo)',
    ])

    db.note('\U0001f4cc', 'Never harden a production system without testing in a lab first. Always take a VM snapshot before starting so you can roll back if something breaks.')

    db.h2('Step 2 \u2014 Take a VM Snapshot')
    db.code_block([
    '# In VirtualBox (run from host machine):',
    '# VBoxManage snapshot "Ubuntu-Hardening" take "pre-hardening-baseline"',
    '',
    '# Or use the VirtualBox GUI: Machine > Take Snapshot',
    '# Name it: "pre-hardening-baseline"',
    ])

    db.h2('Step 3 \u2014 Install Lynis Security Auditing Tool')
    db.para('Lynis is an open-source security auditing tool that checks your system against hardening best practices:')
    db.code_block([
    'sudo apt update && sudo apt upgrade -y',
    'sudo apt install -y lynis',
    'lynis --version',
    ])
    db.expected_output([
    'Reading package lists... Done',
    'The following NEW packages will be installed:',
    '  lynis',
    'Setting up lynis (3.0.9-1) ...',
    '',
    'Lynis 3.0.9',
    ])

    db.h2('Step 4 \u2014 Run the Pre-Hardening Baseline Audit')
    db.code_block([
    '# Create a directory for audit reports',
    'mkdir -p ~/hardening-project/reports',
    '',
    '# Run the full lynis audit',
    'sudo lynis audit system --no-colors 2>&1 | tee ~/hardening-project/reports/baseline_audit.txt',
    '',
    '# Save the hardening index score',
    'echo "=== BASELINE SCORE ===" >> ~/hardening-project/reports/baseline_audit.txt',
    'grep "Hardening index" ~/hardening-project/reports/baseline_audit.txt',
    ])
    db.expected_output([
    '[ Lynis 3.0.9 ]',
    '  <<< Lynis audit system >>>',
    '  ... (many checks will scroll by for 1-2 minutes) ...',
    '',
    '  === BASELINE SCORE ===',
    '  Hardening index : 58 [###########         ]',
    '  Tests performed : 256',
    '  Plugins enabled : 2',
    ])

    db.para('Record your baseline hardening index score. A fresh Ubuntu 22.04 installation typically scores between 55-65 out of 100. Our goal is to reach 80+ after hardening.')

    db.note('\U0001f4a1', 'Lynis maps its checks to CIS Benchmarks, NIST, and other compliance frameworks. The hardening index gives you a single number to track improvement. In regulated environments, auditors want to see both the score and the specific controls that were remediated.')

    db.h2('Step 5 \u2014 Review Key CIS Benchmark Categories')
    db.add_table(
    ['CIS Section', 'Category', 'What It Covers'],
    [
    ['1', 'Initial Setup', 'Filesystem config, software updates, boot settings'],
    ['2', 'Services', 'Disabling unnecessary services (inetd, X Window, etc.)'],
    ['3', 'Network Configuration', 'IP forwarding, ICMP redirects, TCP wrappers'],
    ['4', 'Logging and Auditing', 'rsyslog, auditd, log file permissions'],
    ['5', 'Access, Authentication, Authorization', 'SSH, PAM, password policies, sudo'],
    ['6', 'System Maintenance', 'File permissions, SUID/SGID audit, user accounts'],
    ],
    )

    db.summary_list([
    'Prepared an Ubuntu 22.04 VM with a snapshot for rollback',
    'Installed Lynis security auditing tool',
    'Captured a pre-hardening baseline audit score',
    'Reviewed the CIS Benchmark category structure',
    ])

    # =====================================================================
    # SECTION 2 — Disable Unnecessary Services & Remove Packages
    # =====================================================================
    db.h1('2. Disable Unnecessary Services & Remove Unused Packages')

    db.para(
    'Every running service is an attack surface. CIS Benchmark Section 2 requires disabling '
    'services that are not needed for the server\'s role. This is one of the highest-impact '
    'hardening steps you can take.'
    )

    db.h2('Step 1 \u2014 Identify Running Services')
    db.code_block([
    '# List all enabled services',
    'systemctl list-unit-files --type=service --state=enabled',
    '',
    '# List all services currently running',
    'systemctl list-units --type=service --state=running',
    ])
    db.expected_output([
    'UNIT FILE                          STATE    PRESET',
    'apparmor.service                   enabled  enabled',
    'cron.service                       enabled  enabled',
    'networkd-dispatcher.service        enabled  enabled',
    'rsyslog.service                    enabled  enabled',
    'ssh.service                        enabled  enabled',
    'snapd.service                      enabled  enabled',
    'cups.service                       enabled  enabled',
    '... (your list may vary)',
    ])

    db.h2('Step 2 \u2014 Identify Services to Disable')
    db.para('Review the output and identify services not required for a hardened server. Common candidates:')

    db.add_table(
    ['Service', 'CIS Control', 'Risk', 'Action'],
    [
    ['cups (printing)', '2.2.4', 'Unnecessary attack surface', 'Disable & remove'],
    ['avahi-daemon (mDNS)', '2.2.3', 'Network service discovery', 'Disable & remove'],
    ['snapd', 'N/A', 'Package manager, not needed on servers', 'Disable & remove'],
    ['ModemManager', 'N/A', 'Modem management, not needed', 'Disable & remove'],
    ['bluetooth', '2.2.18', 'Wireless protocol, server risk', 'Disable & remove'],
    ['whoopsie (error reporting)', 'N/A', 'Sends data externally', 'Disable & remove'],
    ['apport (crash reporting)', 'N/A', 'Can leak sensitive data', 'Disable & remove'],
    ],
    )

    db.h2('Step 3 \u2014 Disable and Remove Unnecessary Services')
    db.code_block([
    '# Stop, disable, and remove CUPS (printing)',
    'sudo systemctl stop cups 2>/dev/null || true',
    'sudo systemctl disable cups 2>/dev/null || true',
    'sudo apt purge -y cups cups-browsed 2>/dev/null || true',
    '',
    '# Stop, disable, and remove Avahi (mDNS/DNS-SD)',
    'sudo systemctl stop avahi-daemon 2>/dev/null || true',
    'sudo systemctl disable avahi-daemon 2>/dev/null || true',
    'sudo apt purge -y avahi-daemon 2>/dev/null || true',
    '',
    '# Disable and remove snapd',
    'sudo systemctl stop snapd 2>/dev/null || true',
    'sudo systemctl disable snapd 2>/dev/null || true',
    'sudo apt purge -y snapd 2>/dev/null || true',
    'sudo rm -rf /snap /var/snap /var/lib/snapd',
    '',
    '# Disable ModemManager',
    'sudo systemctl stop ModemManager 2>/dev/null || true',
    'sudo systemctl disable ModemManager 2>/dev/null || true',
    'sudo apt purge -y modemmanager 2>/dev/null || true',
    '',
    '# Disable Bluetooth',
    'sudo systemctl stop bluetooth 2>/dev/null || true',
    'sudo systemctl disable bluetooth 2>/dev/null || true',
    '',
    '# Disable error/crash reporting',
    'sudo systemctl stop whoopsie 2>/dev/null || true',
    'sudo systemctl disable whoopsie 2>/dev/null || true',
    'sudo systemctl stop apport 2>/dev/null || true',
    'sudo systemctl disable apport 2>/dev/null || true',
    'sudo apt purge -y whoopsie apport 2>/dev/null || true',
    ])
    db.expected_output([
    'Synchronizing state of cups.service with SysV service script ...',
    'Removed /etc/systemd/system/multi-user.target.wants/cups.service.',
    'Removing cups (2.4.1-5ubuntu4) ...',
    'Removing avahi-daemon (0.8-5ubuntu5) ...',
    'Removing snapd (2.58+22.04) ...',
    '... (multiple packages removed)',
    'Processing triggers for man-db ...',
    ])

    db.h2('Step 4 \u2014 Remove Unused Packages and Clean Up')
    db.code_block([
    '# Remove orphaned dependencies',
    'sudo apt autoremove -y',
    '',
    '# Clean package cache',
    'sudo apt autoclean',
    '',
    '# Verify removed services are gone',
    'systemctl list-unit-files --type=service --state=enabled | wc -l',
    'echo "Enabled services reduced."',
    ])
    db.expected_output([
    '0 upgraded, 0 newly installed, 3 to remove and 0 not upgraded.',
    'After this operation, 45.2 MB disk space will be freed.',
    '',
    '14',
    'Enabled services reduced.',
    ])

    db.h2('Step 5 \u2014 Disable Unused Filesystems (CIS 1.1)')
    db.para('CIS recommends disabling kernel modules for filesystems that are not in use:')
    db.code_block([
    '# Create a hardening config file for unused filesystem modules',
    'cat <<EOF | sudo tee /etc/modprobe.d/cis-hardening.conf',
    '# CIS 1.1.1.1 - Disable cramfs',
    'install cramfs /bin/true',
    '',
    '# CIS 1.1.1.2 - Disable freevxfs',
    'install freevxfs /bin/true',
    '',
    '# CIS 1.1.1.3 - Disable jffs2',
    'install jffs2 /bin/true',
    '',
    '# CIS 1.1.1.4 - Disable hfs',
    'install hfs /bin/true',
    '',
    '# CIS 1.1.1.5 - Disable hfsplus',
    'install hfsplus /bin/true',
    '',
    '# CIS 1.1.1.7 - Disable udf',
    'install udf /bin/true',
    '',
    '# CIS 1.1.1.8 - Disable USB storage',
    'install usb-storage /bin/true',
    'EOF',
    ])

    db.note('\U0001f512', 'Disabling USB storage via modprobe prevents unauthorized USB devices from being mounted. This is a common requirement in data centers and regulated environments where physical access controls are enforced.')

    db.summary_list([
    'Identified and disabled 7+ unnecessary services (CUPS, Avahi, snapd, Bluetooth, etc.)',
    'Removed unused packages and cleaned up orphaned dependencies',
    'Disabled unused filesystem kernel modules per CIS Section 1.1',
    'Reduced the system attack surface significantly',
    ])

    # =====================================================================
    # SECTION 3 — SSH Hardening
    # =====================================================================
    db.h1('3. SSH Hardening')

    db.para(
    'SSH is typically the only remote access method on a hardened Linux server, making it a '
    'critical attack surface. CIS Benchmark Section 5.2 contains over 20 controls specifically '
    'for SSH. In this section you will implement key-based authentication, disable root login, '
    'and lock down the SSH daemon configuration.'
    )

    db.h2('Step 1 \u2014 Generate an SSH Key Pair')
    db.para('On your HOST machine (not the VM), generate an Ed25519 key pair:')
    db.code_block([
    '# Run this on your HOST machine (laptop/desktop)',
    'ssh-keygen -t ed25519 -C "hardening-lab-key" -f ~/.ssh/hardening_lab_key',
    '',
    '# View the public key',
    'cat ~/.ssh/hardening_lab_key.pub',
    ])
    db.expected_output([
    'Generating public/private ed25519 key pair.',
    'Enter passphrase (empty for no passphrase):',
    'Your identification has been saved in /home/admin/.ssh/hardening_lab_key',
    'Your public key has been saved in /home/admin/.ssh/hardening_lab_key.pub',
    'The key fingerprint is:',
    'SHA256:xYz123... hardening-lab-key',
    '',
    'ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAA... hardening-lab-key',
    ])

    db.note('\U0001f4cc', 'Ed25519 keys are preferred over RSA for new deployments. They are shorter, faster, and more secure. If you must use RSA, use a minimum of 4096 bits: ssh-keygen -t rsa -b 4096.')

    db.h2('Step 2 \u2014 Copy the Public Key to the VM')
    db.code_block([
    '# From your HOST machine, copy the key to the VM',
    '# Replace <vm-ip> with your VM\'s IP address',
    'ssh-copy-id -i ~/.ssh/hardening_lab_key.pub <your-username>@<vm-ip>',
    '',
    '# Test key-based login (should not prompt for password)',
    'ssh -i ~/.ssh/hardening_lab_key <your-username>@<vm-ip>',
    ])

    db.para('If ssh-copy-id is not available, manually copy the key:')
    db.code_block([
    '# On the VM, ensure the .ssh directory exists',
    'mkdir -p ~/.ssh',
    'chmod 700 ~/.ssh',
    '',
    '# Paste your public key into authorized_keys',
    'echo "ssh-ed25519 AAAA... hardening-lab-key" >> ~/.ssh/authorized_keys',
    'chmod 600 ~/.ssh/authorized_keys',
    ])

    db.h2('Step 3 \u2014 Back Up the SSH Configuration')
    db.code_block([
    '# Always back up before modifying',
    'sudo cp /etc/ssh/sshd_config /etc/ssh/sshd_config.backup.$(date +%Y%m%d)',
    'ls -la /etc/ssh/sshd_config*',
    ])

    db.h2('Step 4 \u2014 Harden the SSH Daemon Configuration')
    db.para('Create a hardened SSH configuration drop-in file:')
    db.code_block([
    '# Create a CIS-compliant SSH hardening config',
    'cat <<EOF | sudo tee /etc/ssh/sshd_config.d/cis-hardening.conf',
    '# ============================================================',
    '# CIS Benchmark SSH Hardening - IronGate Infrastructure',
    '# ============================================================',
    '',
    '# CIS 5.2.1 - Ensure permissions on /etc/ssh/sshd_config are configured',
    '# (handled by file permissions below)',
    '',
    '# CIS 5.2.2 - Ensure SSH access is limited',
    'AllowUsers ${USER}',
    '',
    '# CIS 5.2.4 - Disable SSH root login',
    'PermitRootLogin no',
    '',
    '# CIS 5.2.5 - Ensure SSH PermitEmptyPasswords is disabled',
    'PermitEmptyPasswords no',
    '',
    '# CIS 5.2.6 - Disable password authentication (key-only)',
    'PasswordAuthentication no',
    '',
    '# CIS 5.2.7 - Disable host-based authentication',
    'HostbasedAuthentication no',
    '',
    '# CIS 5.2.8 - Set SSH idle timeout (300 seconds = 5 minutes)',
    'ClientAliveInterval 300',
    'ClientAliveCountMax 2',
    '',
    '# CIS 5.2.9 - Set login grace time to 60 seconds',
    'LoginGraceTime 60',
    '',
    '# CIS 5.2.10 - Limit max authentication attempts',
    'MaxAuthTries 4',
    '',
    '# CIS 5.2.11 - Set max sessions',
    'MaxSessions 4',
    '',
    '# CIS 5.2.12 - Set max startups to prevent DoS',
    'MaxStartups 10:30:60',
    '',
    '# CIS 5.2.13 - Disable X11 forwarding',
    'X11Forwarding no',
    '',
    '# CIS 5.2.14 - Set SSH banner',
    'Banner /etc/issue.net',
    '',
    '# CIS 5.2.15 - Use strong ciphers only',
    'Ciphers aes256-gcm@openssh.com,aes128-gcm@openssh.com,aes256-ctr',
    '',
    '# CIS 5.2.16 - Use strong MACs only',
    'MACs hmac-sha2-512-etm@openssh.com,hmac-sha2-256-etm@openssh.com',
    '',
    '# CIS 5.2.17 - Use strong key exchange algorithms',
    'KexAlgorithms curve25519-sha256,curve25519-sha256@libssh.org,diffie-hellman-group16-sha512',
    '',
    '# Additional hardening',
    'Protocol 2',
    'PermitUserEnvironment no',
    'DisableForwarding yes',
    'EOF',
    ])

    db.h2('Step 5 \u2014 Set the SSH Warning Banner')
    db.code_block([
    '# Create a legal warning banner (CIS 5.2.14)',
    'cat <<EOF | sudo tee /etc/issue.net',
    '******************************************************************',
    '*  WARNING: Unauthorized access to this system is prohibited.    *',
    '*  All connections are monitored and recorded. By accessing       *',
    '*  this system, you consent to monitoring and recording.          *',
    '*  Disconnect IMMEDIATELY if you are not an authorized user.      *',
    '******************************************************************',
    'EOF',
    ])

    db.h2('Step 6 \u2014 Set Correct File Permissions on SSH Files')
    db.code_block([
    '# CIS 5.2.1 - sshd_config permissions',
    'sudo chmod 600 /etc/ssh/sshd_config',
    'sudo chown root:root /etc/ssh/sshd_config',
    '',
    '# Secure SSH host keys',
    'sudo chmod 600 /etc/ssh/ssh_host_*_key',
    'sudo chmod 644 /etc/ssh/ssh_host_*_key.pub',
    ])

    db.h2('Step 7 \u2014 Validate and Restart SSH')
    db.code_block([
    '# Validate the configuration (catches syntax errors before restart)',
    'sudo sshd -t',
    '',
    '# If validation passes, restart SSH',
    'sudo systemctl restart sshd',
    'sudo systemctl status sshd',
    ])
    db.expected_output([
    '(no output from sshd -t means the config is valid)',
    '',
    '\u25cf ssh.service - OpenBSD Secure Shell server',
    '     Loaded: loaded (/lib/systemd/system/ssh.service; enabled; preset: enabled)',
    '     Active: active (running) since Fri 2026-03-14 11:00:00 UTC; 1s ago',
    '   Main PID: 3456 (sshd)',
    ])

    db.note('\U0001f512', 'CRITICAL: Before closing your current SSH session, open a SECOND terminal and verify you can still log in with your key. If you lock yourself out, use the VM console (VirtualBox/VMware GUI) to fix the configuration.')

    db.h2('Step 8 \u2014 Verify SSH Hardening')
    db.code_block([
    '# Test from your HOST machine:',
    '',
    '# Test 1: Key-based login should work',
    'ssh -i ~/.ssh/hardening_lab_key <your-username>@<vm-ip> "echo SSH key auth works"',
    '',
    '# Test 2: Password login should be rejected',
    'ssh -o PubkeyAuthentication=no <your-username>@<vm-ip>',
    '# Expected: Permission denied (publickey)',
    '',
    '# Test 3: Root login should be rejected',
    'ssh -i ~/.ssh/hardening_lab_key root@<vm-ip>',
    '# Expected: Permission denied (publickey)',
    ])
    db.expected_output([
    '# Test 1:',
    'SSH key auth works',
    '',
    '# Test 2:',
    'admin@<vm-ip>: Permission denied (publickey).',
    '',
    '# Test 3:',
    'root@<vm-ip>: Permission denied (publickey).',
    ])

    db.add_table(
    ['CIS Control', 'Setting', 'Value', 'Security Impact'],
    [
    ['5.2.4', 'PermitRootLogin', 'no', 'Prevents direct root access via SSH'],
    ['5.2.6', 'PasswordAuthentication', 'no', 'Eliminates brute-force password attacks'],
    ['5.2.8', 'ClientAliveInterval', '300', 'Disconnects idle sessions after 5 minutes'],
    ['5.2.10', 'MaxAuthTries', '4', 'Limits password guessing attempts'],
    ['5.2.13', 'X11Forwarding', 'no', 'Prevents GUI forwarding attacks'],
    ['5.2.15', 'Ciphers', 'AES-256-GCM, AES-128-GCM', 'Only strong encryption algorithms'],
    ],
    )

    db.summary_list([
    'Generated an Ed25519 SSH key pair and configured key-based authentication',
    'Disabled password authentication and root login per CIS 5.2.4 / 5.2.6',
    'Configured idle timeout, max auth tries, and strong cipher suites',
    'Set a legal warning banner and correct file permissions on SSH files',
    'Validated the configuration with sshd -t before restarting',
    ])

    # =====================================================================
    # SECTION 4 — Filesystem Permissions & SUID/SGID Auditing
    # =====================================================================
    db.h1('4. Filesystem Permissions & SUID/SGID Auditing')

    db.para(
    'SUID (Set User ID) and SGID (Set Group ID) binaries run with elevated privileges. '
    'An attacker who finds a vulnerability in a SUID binary can escalate to root. CIS Benchmark '
    'Section 6 requires regular auditing of these binaries and strict filesystem permissions.'
    )

    db.h2('Step 1 \u2014 Understand SUID and SGID')
    db.add_table(
    ['Permission', 'Octal', 'Effect', 'Example'],
    [
    ['SUID', '4000', 'Binary runs as the file owner (usually root)', '/usr/bin/passwd'],
    ['SGID', '2000', 'Binary runs with the file group privileges', '/usr/bin/wall'],
    ['Sticky Bit', '1000', 'Only file owner can delete in shared dirs', '/tmp'],
    ],
    )

    db.code_block([
    '# How to identify special permissions',
    'ls -la /usr/bin/passwd',
    '# Output: -rwsr-xr-x  (the "s" in user execute = SUID)',
    '',
    'ls -la /usr/bin/wall',
    '# Output: -rwxr-sr-x  (the "s" in group execute = SGID)',
    ])

    db.h2('Step 2 \u2014 Find All SUID Binaries')
    db.code_block([
    '# Find all SUID binaries on the system',
    'sudo find / -perm -4000 -type f 2>/dev/null | sort | tee ~/hardening-project/reports/suid_binaries.txt',
    '',
    '# Count them',
    'echo "Total SUID binaries: $(wc -l < ~/hardening-project/reports/suid_binaries.txt)"',
    ])
    db.expected_output([
    '/usr/bin/chfn',
    '/usr/bin/chsh',
    '/usr/bin/fusermount3',
    '/usr/bin/gpasswd',
    '/usr/bin/mount',
    '/usr/bin/newgrp',
    '/usr/bin/passwd',
    '/usr/bin/pkexec',
    '/usr/bin/su',
    '/usr/bin/sudo',
    '/usr/bin/umount',
    '/usr/lib/dbus-1.0/dbus-daemon-launch-helper',
    '/usr/lib/openssh/ssh-keysign',
    'Total SUID binaries: 13',
    ])

    db.h2('Step 3 \u2014 Find All SGID Binaries')
    db.code_block([
    '# Find all SGID binaries',
    'sudo find / -perm -2000 -type f 2>/dev/null | sort | tee ~/hardening-project/reports/sgid_binaries.txt',
    '',
    '# Count them',
    'echo "Total SGID binaries: $(wc -l < ~/hardening-project/reports/sgid_binaries.txt)"',
    ])

    db.h2('Step 4 \u2014 Create an Approved SUID/SGID Baseline')
    db.para('Define which SUID/SGID binaries are approved for your server role:')
    db.code_block([
    'cat > ~/hardening-project/reports/approved_suid.txt << \'EOF\'',
    '# Approved SUID binaries for Ubuntu 22.04 Server',
    '# IronGate Infrastructure - Approved Baseline',
    '/usr/bin/passwd',
    '/usr/bin/sudo',
    '/usr/bin/su',
    '/usr/bin/chfn',
    '/usr/bin/chsh',
    '/usr/bin/gpasswd',
    '/usr/bin/newgrp',
    '/usr/bin/mount',
    '/usr/bin/umount',
    '/usr/bin/fusermount3',
    '/usr/lib/openssh/ssh-keysign',
    '/usr/lib/dbus-1.0/dbus-daemon-launch-helper',
    'EOF',
    ])

    db.h2('Step 5 \u2014 Write an Audit Script to Compare')
    db.code_block([
    'cat > ~/hardening-project/audit_suid.sh << \'BASHEOF\'',
    '#!/usr/bin/env bash',
    '# Audit SUID binaries against approved baseline',
    'set -euo pipefail',
    '',
    'APPROVED="$HOME/hardening-project/reports/approved_suid.txt"',
    'REPORT="$HOME/hardening-project/reports/suid_audit_$(date +%Y%m%d).txt"',
    '',
    'echo "=== SUID/SGID Audit Report ===" > "$REPORT"',
    'echo "Date: $(date)" >> "$REPORT"',
    'echo "" >> "$REPORT"',
    '',
    '# Find current SUID binaries',
    'echo "--- Unauthorized SUID Binaries ---" >> "$REPORT"',
    'FOUND=0',
    '',
    'while IFS= read -r binary; do',
    '    if ! grep -qxF "$binary" "$APPROVED"; then',
    '        echo "  [ALERT] Unapproved SUID: $binary" | tee -a "$REPORT"',
    '        ((FOUND++)) || true',
    '    fi',
    'done < <(sudo find / -perm -4000 -type f 2>/dev/null | sort)',
    '',
    'if [[ "$FOUND" -eq 0 ]]; then',
    '    echo "  No unauthorized SUID binaries found." | tee -a "$REPORT"',
    'else',
    '    echo "" | tee -a "$REPORT"',
    '    echo "  [WARNING] $FOUND unauthorized SUID binary(ies) found!" | tee -a "$REPORT"',
    'fi',
    '',
    'echo "" >> "$REPORT"',
    'echo "Report saved to: $REPORT"',
    'BASHEOF',
    '',
    'chmod +x ~/hardening-project/audit_suid.sh',
    'sudo bash ~/hardening-project/audit_suid.sh',
    ])
    db.expected_output([
    '=== SUID/SGID Audit Report ===',
    'Date: Fri Mar 14 11:15:00 UTC 2026',
    '',
    '--- Unauthorized SUID Binaries ---',
    '  [ALERT] Unapproved SUID: /usr/bin/pkexec',
    '',
    '  [WARNING] 1 unauthorized SUID binary(ies) found!',
    '',
    'Report saved to: /home/admin/hardening-project/reports/suid_audit_20260314.txt',
    ])

    db.h2('Step 6 \u2014 Remove SUID from Unnecessary Binaries')
    db.para('If the audit finds unapproved SUID binaries, remove the SUID bit:')
    db.code_block([
    '# Example: Remove SUID from a binary that doesn\'t need it',
    '# sudo chmod u-s /path/to/binary',
    '',
    '# Common candidates for SUID removal on a server:',
    '# sudo chmod u-s /usr/bin/pkexec      # PolicyKit (if not using GUI)',
    '# sudo chmod u-s /usr/bin/at           # at scheduler (if not used)',
    '',
    '# Verify the change',
    '# ls -la /usr/bin/pkexec',
    '# Should show -rwxr-xr-x (no "s")',
    ])

    db.note('\U0001f512', 'Be careful when removing SUID bits. Some binaries like passwd and sudo REQUIRE SUID to function. Always test after making changes. If you remove SUID from sudo, you will lock yourself out of root access!')

    db.h2('Step 7 \u2014 Audit World-Writable Files and Directories')
    db.code_block([
    '# CIS 6.1.10 - Find world-writable files',
    'sudo find / -xdev -type f -perm -0002 2>/dev/null | tee ~/hardening-project/reports/world_writable_files.txt',
    '',
    '# CIS 6.1.11 - Find world-writable directories without sticky bit',
    'sudo find / -xdev -type d \\( -perm -0002 -a ! -perm -1000 \\) 2>/dev/null | tee ~/hardening-project/reports/world_writable_dirs.txt',
    '',
    '# Fix: Add sticky bit to world-writable directories',
    'while IFS= read -r dir; do',
    '    echo "Adding sticky bit to: $dir"',
    '    sudo chmod +t "$dir"',
    'done < ~/hardening-project/reports/world_writable_dirs.txt',
    ])

    db.h2('Step 8 \u2014 Check for Unowned Files')
    db.code_block([
    '# CIS 6.1.12 - Find files with no owner',
    'sudo find / -xdev -nouser 2>/dev/null | tee ~/hardening-project/reports/no_owner_files.txt',
    '',
    '# CIS 6.1.13 - Find files with no group',
    'sudo find / -xdev -nogroup 2>/dev/null | tee ~/hardening-project/reports/no_group_files.txt',
    ])

    db.summary_list([
    'Audited all SUID and SGID binaries on the system',
    'Created an approved SUID baseline and a comparison audit script',
    'Identified and remediated world-writable files and directories',
    'Checked for unowned files that could indicate compromise or misconfiguration',
    ])

    # =====================================================================
    # SECTION 5 — AppArmor Configuration
    # =====================================================================
    db.h1('5. AppArmor Mandatory Access Control')

    db.para(
    'AppArmor is a Linux Security Module (LSM) that provides mandatory access control (MAC). '
    'Unlike traditional discretionary access control (file permissions), AppArmor confines programs '
    'to a limited set of resources regardless of the user running them. CIS Benchmark Section 1.6 '
    'requires that either AppArmor or SELinux is enabled and enforcing.'
    )

    db.h2('Step 1 \u2014 Understand AppArmor vs SELinux')
    db.add_table(
    ['Feature', 'AppArmor', 'SELinux'],
    [
    ['Default on', 'Ubuntu, Debian, SUSE', 'RHEL, CentOS, Fedora'],
    ['Configuration', 'Path-based profiles', 'Label-based policies'],
    ['Learning curve', 'Easier to learn', 'More complex, more granular'],
    ['Profile creation', 'aa-genprof, aa-logprof', 'audit2allow, semanage'],
    ['Modes', 'Enforce, Complain, Disabled', 'Enforcing, Permissive, Disabled'],
    ],
    )

    db.note('\U0001f4cc', 'Ubuntu uses AppArmor by default. RHEL/CentOS uses SELinux. Both achieve the same goal: confining processes. This project focuses on AppArmor since we are using Ubuntu. The concepts transfer directly to SELinux.')

    db.h2('Step 2 \u2014 Verify AppArmor is Installed and Running')
    db.code_block([
    '# Check AppArmor status',
    'sudo aa-status',
    '',
    '# Check the systemd service',
    'sudo systemctl status apparmor',
    '',
    '# Verify the kernel module is loaded',
    'cat /sys/module/apparmor/parameters/enabled',
    '# Expected output: Y',
    ])
    db.expected_output([
    'apparmor module is loaded.',
    '38 profiles are loaded.',
    '36 profiles are in enforce mode.',
    '2 profiles are in complain mode.',
    '4 processes have profiles defined.',
    '',
    '\u25cf apparmor.service - AppArmor initialization',
    '     Active: active (exited)',
    '',
    'Y',
    ])

    db.h2('Step 3 \u2014 Understand AppArmor Modes')
    db.add_table(
    ['Mode', 'Behavior', 'Use Case'],
    [
    ['Enforce', 'Blocks violations and logs them', 'Production systems'],
    ['Complain', 'Allows violations but logs them', 'Testing new profiles'],
    ['Disabled', 'Profile is not loaded', 'Troubleshooting only'],
    ],
    )

    db.code_block([
    '# List profiles and their modes',
    'sudo aa-status 2>/dev/null | head -30',
    '',
    '# Example output shows:',
    '#   profiles in enforce mode',
    '#   profiles in complain mode',
    '#   processes with profiles defined',
    ])

    db.h2('Step 4 \u2014 Install AppArmor Utilities')
    db.code_block([
    '# Install additional AppArmor tools',
    'sudo apt install -y apparmor-utils apparmor-profiles apparmor-profiles-extra',
    ])

    db.h2('Step 5 \u2014 Enforce All Existing Profiles')
    db.para('Ensure all loaded profiles are in enforce mode, not complain mode:')
    db.code_block([
    '# Find profiles in complain mode',
    'sudo aa-status 2>/dev/null | grep -A 100 "profiles are in complain mode" | head -20',
    '',
    '# Set all complain-mode profiles to enforce',
    'sudo aa-enforce /etc/apparmor.d/*',
    '',
    '# Verify',
    'sudo aa-status | grep "profiles are in enforce mode"',
    ])
    db.expected_output([
    'Setting /etc/apparmor.d/usr.bin.man to enforce mode.',
    'Setting /etc/apparmor.d/usr.sbin.rsyslogd to enforce mode.',
    '...',
    '',
    '40 profiles are in enforce mode.',
    ])

    db.h2('Step 6 \u2014 Create a Custom AppArmor Profile')
    db.para('Create a profile to confine a custom script. This demonstrates the profile creation workflow:')
    db.code_block([
    '# Create a sample script to confine',
    'cat > ~/hardening-project/sample_app.sh << \'BASHEOF\'',
    '#!/usr/bin/env bash',
    '# A simple app that reads a config and writes a log',
    'echo "App started at $(date)" >> /tmp/sample_app.log',
    'cat /etc/hostname >> /tmp/sample_app.log',
    'echo "App completed" >> /tmp/sample_app.log',
    'BASHEOF',
    'chmod +x ~/hardening-project/sample_app.sh',
    '',
    '# Create an AppArmor profile for it',
    'cat <<EOF | sudo tee /etc/apparmor.d/home.hardening-project.sample_app',
    '#include <tunables/global>',
    '',
    'profile sample_app $HOME/hardening-project/sample_app.sh {',
    '  #include <abstractions/base>',
    '  #include <abstractions/bash>',
    '',
    '  # Allow reading the script itself',
    '  owner $HOME/hardening-project/sample_app.sh r,',
    '',
    '  # Allow reading hostname',
    '  /etc/hostname r,',
    '',
    '  # Allow writing to the specific log file only',
    '  /tmp/sample_app.log w,',
    '',
    '  # Allow executing standard utilities',
    '  /usr/bin/date rix,',
    '  /usr/bin/cat rix,',
    '  /usr/bin/echo rix,',
    '}',
    'EOF',
    '',
    '# Load the profile',
    'sudo apparmor_parser -r /etc/apparmor.d/home.hardening-project.sample_app',
    '',
    '# Verify it loaded',
    'sudo aa-status | grep sample_app',
    ])

    db.h2('Step 7 \u2014 Test the AppArmor Profile')
    db.code_block([
    '# This should work (allowed by profile)',
    'bash ~/hardening-project/sample_app.sh',
    'cat /tmp/sample_app.log',
    '',
    '# Check AppArmor logs for any denials',
    'sudo dmesg | grep -i apparmor | tail -10',
    ])

    db.note('\U0001f4a1', 'In production, you would use aa-genprof to automatically generate profiles by running the application in complain mode first. The tool watches what the application accesses and builds a profile from the observed behavior. Then you switch to enforce mode.')

    db.summary_list([
    'Verified AppArmor is installed, running, and the kernel module is enabled',
    'Installed additional AppArmor utilities and community profiles',
    'Set all existing profiles to enforce mode per CIS 1.6',
    'Created and loaded a custom AppArmor profile for a sample application',
    'Understood the difference between AppArmor and SELinux',
    ])

    # =====================================================================
    # SECTION 6 — Automated Patching
    # =====================================================================
    db.h1('6. Automated Patch Management')

    db.para(
    'Unpatched systems are the number one cause of breaches. CIS Benchmark Section 1.9 '
    'requires that software updates are applied regularly. In this section you will configure '
    'unattended-upgrades to automatically install security patches on Ubuntu.'
    )

    db.h2('Step 1 \u2014 Install unattended-upgrades')
    db.code_block([
    'sudo apt install -y unattended-upgrades apt-listchanges',
    ])

    db.h2('Step 2 \u2014 Configure Automatic Security Updates')
    db.para('Edit the unattended-upgrades configuration:')
    db.code_block([
    '# Back up the original configuration',
    'sudo cp /etc/apt/apt.conf.d/50unattended-upgrades /etc/apt/apt.conf.d/50unattended-upgrades.backup',
    '',
    '# Configure unattended-upgrades',
    'cat <<\'EOF\' | sudo tee /etc/apt/apt.conf.d/50unattended-upgrades',
    '// CIS-compliant unattended-upgrades configuration',
    '// IronGate Infrastructure',
    '',
    'Unattended-Upgrade::Allowed-Origins {',
    '    "${distro_id}:${distro_codename}";',
    '    "${distro_id}:${distro_codename}-security";',
    '    "${distro_id}ESMApps:${distro_codename}-apps-security";',
    '    "${distro_id}ESM:${distro_codename}-infra-security";',
    '};',
    '',
    '// Remove unused kernel packages after upgrade',
    'Unattended-Upgrade::Remove-Unused-Kernel-Packages "true";',
    '',
    '// Remove unused auto-installed dependencies',
    'Unattended-Upgrade::Remove-Unused-Dependencies "true";',
    '',
    '// Automatically reboot if required (at 3 AM)',
    'Unattended-Upgrade::Automatic-Reboot "true";',
    'Unattended-Upgrade::Automatic-Reboot-Time "03:00";',
    '',
    '// Send email notification (if mail is configured)',
    '// Unattended-Upgrade::Mail "admin@example.com";',
    '// Unattended-Upgrade::MailReport "on-change";',
    '',
    '// Log syslog facility',
    'Unattended-Upgrade::SyslogEnable "true";',
    'Unattended-Upgrade::SyslogFacility "daemon";',
    'EOF',
    ])

    db.note('\U0001f512', 'Automatic-Reboot is set to "true" for lab purposes. In production, coordinate reboot windows with your team. Many organizations disable auto-reboot and use maintenance windows to manually reboot after kernel updates.')

    db.h2('Step 3 \u2014 Enable the Automatic Update Timer')
    db.code_block([
    '# Configure the update frequency',
    'cat <<\'EOF\' | sudo tee /etc/apt/apt.conf.d/20auto-upgrades',
    'APT::Periodic::Update-Package-Lists "1";',
    'APT::Periodic::Unattended-Upgrade "1";',
    'APT::Periodic::Download-Upgradeable-Packages "1";',
    'APT::Periodic::AutocleanInterval "7";',
    'EOF',
    ])

    db.add_table(
    ['Setting', 'Value', 'Meaning'],
    [
    ['Update-Package-Lists', '"1"', 'Update package lists daily'],
    ['Unattended-Upgrade', '"1"', 'Apply upgrades daily'],
    ['Download-Upgradeable-Packages', '"1"', 'Download packages daily'],
    ['AutocleanInterval', '"7"', 'Clean package cache weekly'],
    ],
    )

    db.h2('Step 4 \u2014 Verify the Configuration')
    db.code_block([
    '# Test the configuration (dry run)',
    'sudo unattended-upgrades --dry-run --debug',
    '',
    '# Check the systemd timer is active',
    'sudo systemctl status apt-daily-upgrade.timer',
    'sudo systemctl status apt-daily.timer',
    ])

    db.h2('Step 5 \u2014 Review Patch Logs')
    db.code_block([
    '# View unattended-upgrades log',
    'sudo cat /var/log/unattended-upgrades/unattended-upgrades.log 2>/dev/null || echo "No patches applied yet."',
    '',
    '# View dpkg log for recent installations',
    'grep "install\\|upgrade" /var/log/dpkg.log | tail -20',
    ])

    db.h2('Step 6 \u2014 RHEL/CentOS Equivalent (Reference)')
    db.para('For Red Hat-based systems, you would use dnf-automatic instead:')
    db.code_block([
    '# RHEL/CentOS equivalent (reference only, do not run on Ubuntu)',
    '# sudo dnf install -y dnf-automatic',
    '# sudo vi /etc/dnf/automatic.conf',
    '#   [commands]',
    '#   apply_updates = yes',
    '#   upgrade_type = security',
    '# sudo systemctl enable --now dnf-automatic.timer',
    ])

    db.add_table(
    ['Distribution', 'Tool', 'Config File', 'Timer'],
    [
    ['Ubuntu/Debian', 'unattended-upgrades', '/etc/apt/apt.conf.d/50unattended-upgrades', 'apt-daily-upgrade.timer'],
    ['RHEL/CentOS 8+', 'dnf-automatic', '/etc/dnf/automatic.conf', 'dnf-automatic.timer'],
    ['RHEL/CentOS 7', 'yum-cron', '/etc/yum/yum-cron.conf', 'yum-cron.service'],
    ],
    )

    db.summary_list([
    'Installed and configured unattended-upgrades for automatic security patching',
    'Configured daily package list updates and security patch application',
    'Set up automatic reboot scheduling for kernel updates',
    'Verified the configuration with a dry run and confirmed timers are active',
    'Learned the RHEL/CentOS equivalents (dnf-automatic, yum-cron)',
    ])

    # =====================================================================
    # SECTION 7 — Post-Hardening Audit & Comparison
    # =====================================================================
    db.h1('7. Post-Hardening Audit & Comparison')

    db.para(
    'Now that all hardening steps are complete, run a second Lynis audit and compare the '
    'scores. This before-vs-after comparison is exactly what auditors want to see during '
    'compliance reviews.'
    )

    db.h2('Step 1 \u2014 Run the Post-Hardening Audit')
    db.code_block([
    '# Run the full lynis audit again',
    'sudo lynis audit system --no-colors 2>&1 | tee ~/hardening-project/reports/post_hardening_audit.txt',
    '',
    '# Extract the hardening index',
    'echo ""',
    'echo "=== POST-HARDENING SCORE ==="',
    'grep "Hardening index" ~/hardening-project/reports/post_hardening_audit.txt',
    ])

    db.h2('Step 2 \u2014 Compare Before and After')
    db.code_block([
    'echo "=========================================="',
    'echo " Hardening Comparison Report"',
    'echo "=========================================="',
    'echo ""',
    '',
    'echo "BEFORE:"',
    'grep "Hardening index" ~/hardening-project/reports/baseline_audit.txt',
    '',
    'echo ""',
    'echo "AFTER:"',
    'grep "Hardening index" ~/hardening-project/reports/post_hardening_audit.txt',
    '',
    'echo ""',
    'echo "=== Warnings Comparison ==="',
    'BEFORE_WARNINGS=$(grep -c "\\[WARNING\\]" ~/hardening-project/reports/baseline_audit.txt || echo "0")',
    'AFTER_WARNINGS=$(grep -c "\\[WARNING\\]" ~/hardening-project/reports/post_hardening_audit.txt || echo "0")',
    'echo "Warnings BEFORE: $BEFORE_WARNINGS"',
    'echo "Warnings AFTER:  $AFTER_WARNINGS"',
    '',
    'echo ""',
    'echo "=== Suggestions Comparison ==="',
    'BEFORE_SUGGESTIONS=$(grep -c "\\[SUGGESTION\\]" ~/hardening-project/reports/baseline_audit.txt || echo "0")',
    'AFTER_SUGGESTIONS=$(grep -c "\\[SUGGESTION\\]" ~/hardening-project/reports/post_hardening_audit.txt || echo "0")',
    'echo "Suggestions BEFORE: $BEFORE_SUGGESTIONS"',
    'echo "Suggestions AFTER:  $AFTER_SUGGESTIONS"',
    ])

    db.h2('Step 3 \u2014 Generate a Compliance Summary')
    db.code_block([
    'cat > ~/hardening-project/reports/compliance_summary.txt << \'EOF\'',
    '==========================================================',
    ' IronGate Infrastructure - CIS Hardening Compliance Report',
    '==========================================================',
    '',
    'Server:        Ubuntu 22.04 LTS',
    'Date:          $(date)',
    'Engineer:      [Your Name]',
    'Benchmark:     CIS Ubuntu Linux 22.04 LTS v1.0',
    '',
    'Controls Implemented:',
    '  [x] CIS 1.1   - Disabled unused filesystem modules',
    '  [x] CIS 2.2   - Disabled unnecessary services',
    '  [x] CIS 5.2   - SSH hardened (key-only, no root, strong ciphers)',
    '  [x] CIS 6.1   - SUID/SGID audit completed',
    '  [x] CIS 6.1   - World-writable files/dirs remediated',
    '  [x] CIS 1.6   - AppArmor enforcing',
    '  [x] CIS 1.9   - Automated patching configured',
    '',
    'Remaining Items:',
    '  [ ] CIS 3.x   - Network hardening (Module 2.1)',
    '  [ ] CIS 4.x   - Logging and auditd (Module 2.3)',
    '  [ ] CIS 5.4   - PAM password policies',
    '  [ ] CIS 5.5   - User timeout and umask settings',
    '',
    'EOF',
    '',
    'cat ~/hardening-project/reports/compliance_summary.txt',
    ])

    db.note('\U0001f4a1', 'A well-documented compliance summary with control IDs is what separates a junior sysadmin from a security engineer. Auditors want to see specific CIS control numbers mapped to specific changes. Always document what you did AND what remains to be done.')

    db.summary_list([
    'Ran a post-hardening Lynis audit and recorded the improved score',
    'Compared before and after warning and suggestion counts',
    'Generated a compliance summary mapping each change to CIS control numbers',
    'Documented remaining items for future hardening phases',
    ])

    # =====================================================================
    # SECTION 8 — Verification & Testing
    # =====================================================================
    db.h1('8. Verification & Testing')

    db.para('Run these verification checks to confirm all hardening measures are active and working correctly.')

    db.h2('Step 1 \u2014 Verify Services Are Disabled')
    db.code_block([
    'echo "=== Service Verification ==="',
    'for svc in cups avahi-daemon snapd ModemManager bluetooth whoopsie apport; do',
    '    status=$(systemctl is-enabled "$svc" 2>/dev/null || echo "not-found")',
    '    if [[ "$status" == "enabled" ]]; then',
    '        echo "  [FAIL] $svc is still enabled"',
    '    else',
    '        echo "  [PASS] $svc is $status"',
    '    fi',
    'done',
    ])

    db.h2('Step 2 \u2014 Verify SSH Hardening')
    db.code_block([
    'echo "=== SSH Configuration Verification ==="',
    'echo ""',
    '',
    '# Check critical SSH settings',
    'check_ssh() {',
    '    local setting="$1"',
    '    local expected="$2"',
    '    local actual',
    '    actual=$(sudo sshd -T 2>/dev/null | grep -i "^${setting} " | awk \'{print $2}\')',
    '    if [[ "${actual,,}" == "${expected,,}" ]]; then',
    '        echo "  [PASS] $setting = $actual"',
    '    else',
    '        echo "  [FAIL] $setting = $actual (expected: $expected)"',
    '    fi',
    '}',
    '',
    'check_ssh "PermitRootLogin" "no"',
    'check_ssh "PasswordAuthentication" "no"',
    'check_ssh "PermitEmptyPasswords" "no"',
    'check_ssh "X11Forwarding" "no"',
    'check_ssh "MaxAuthTries" "4"',
    'check_ssh "ClientAliveInterval" "300"',
    ])

    db.h2('Step 3 \u2014 Verify AppArmor')
    db.code_block([
    'echo "=== AppArmor Verification ==="',
    'ENFORCE=$(sudo aa-status 2>/dev/null | grep "profiles are in enforce mode" | awk \'{print $1}\')',
    'COMPLAIN=$(sudo aa-status 2>/dev/null | grep "profiles are in complain mode" | awk \'{print $1}\')',
    '',
    'echo "  Profiles in enforce mode:  ${ENFORCE:-0}"',
    'echo "  Profiles in complain mode: ${COMPLAIN:-0}"',
    '',
    'if [[ "${ENFORCE:-0}" -gt 0 && "${COMPLAIN:-0}" -eq 0 ]]; then',
    '    echo "  [PASS] All profiles are enforcing"',
    'else',
    '    echo "  [WARN] Some profiles are in complain mode"',
    'fi',
    ])

    db.h2('Step 4 \u2014 Verify Automated Patching')
    db.code_block([
    'echo "=== Patch Automation Verification ==="',
    '',
    '# Check timer status',
    'if systemctl is-active apt-daily-upgrade.timer > /dev/null 2>&1; then',
    '    echo "  [PASS] apt-daily-upgrade.timer is active"',
    'else',
    '    echo "  [FAIL] apt-daily-upgrade.timer is not active"',
    'fi',
    '',
    '# Check configuration',
    'if grep -q "Unattended-Upgrade::Allowed-Origins" /etc/apt/apt.conf.d/50unattended-upgrades; then',
    '    echo "  [PASS] unattended-upgrades is configured"',
    'else',
    '    echo "  [FAIL] unattended-upgrades not configured"',
    'fi',
    '',
    '# Dry run test',
    'echo "  Running dry-run test..."',
    'if sudo unattended-upgrades --dry-run 2>&1 | grep -q "No packages found"; then',
    '    echo "  [PASS] Dry run completed (no pending updates)"',
    'else',
    '    echo "  [PASS] Dry run completed (updates available)"',
    'fi',
    ])

    db.h2('Step 5 \u2014 Verify Filesystem Hardening')
    db.code_block([
    'echo "=== Filesystem Verification ==="',
    '',
    '# Check for disabled kernel modules',
    'if [[ -f /etc/modprobe.d/cis-hardening.conf ]]; then',
    '    MODULES=$(grep -c "install.*bin/true" /etc/modprobe.d/cis-hardening.conf)',
    '    echo "  [PASS] $MODULES filesystem modules disabled"',
    'else',
    '    echo "  [FAIL] CIS modprobe config not found"',
    'fi',
    '',
    '# Check SSH config permissions',
    'SSHD_PERMS=$(stat -c "%a" /etc/ssh/sshd_config)',
    'if [[ "$SSHD_PERMS" == "600" ]]; then',
    '    echo "  [PASS] sshd_config permissions: $SSHD_PERMS"',
    'else',
    '    echo "  [FAIL] sshd_config permissions: $SSHD_PERMS (expected 600)"',
    'fi',
    ])

    db.summary_list([
    'Verified all unnecessary services are disabled or removed',
    'Confirmed SSH hardening settings match CIS requirements',
    'Validated AppArmor profiles are in enforce mode',
    'Tested automated patching with a dry run',
    'Checked filesystem kernel module restrictions and file permissions',
    ])

    # =====================================================================
    # CLEANUP
    # =====================================================================
    db.h1('Cleanup')

    db.para(
    'This project modifies your VM configuration for hardening purposes. '
    'If you need to start over, restore from your VM snapshot.'
    )

    db.h2('Restore to Pre-Hardening State (If Needed)')
    db.code_block([
    '# In VirtualBox (from host machine):',
    '# VBoxManage snapshot "Ubuntu-Hardening" restore "pre-hardening-baseline"',
    '',
    '# Or use the VirtualBox GUI: Machine > Snapshots > Restore',
    ])

    db.h2('Remove Project Files Only (Keep Hardening)')
    db.code_block([
    '# Remove only the project tracking directory',
    'rm -rf ~/hardening-project',
    ])

    db.note('\U0001f4a1', 'Do NOT undo the hardening on this VM. Keep it hardened and use it as your base image for future modules. A hardened base is the starting point for all production deployments.')

    # =====================================================================
    # BEST PRACTICE NOTES
    # =====================================================================
    db.h1('Best Practice Notes')

    db.h2('Hardening Workflow for Production')
    db.numbered('Start with a CIS Benchmark audit (Lynis, OpenSCAP, or commercial scanner)')
    db.numbered('Prioritize CRITICAL and HIGH findings first')
    db.numbered('Test every change in a lab environment before applying to production')
    db.numbered('Document each change with the CIS control number it addresses')
    db.numbered('Take snapshots/backups at each major milestone')
    db.numbered('Verify changes do not break application functionality')
    db.numbered('Schedule regular re-audits (monthly minimum)')
    db.numbered('Automate as much as possible (patches, SUID scans, service checks)')

    db.h2('Common Hardening Mistakes')
    db.add_table(
    ['Mistake', 'Consequence', 'Prevention'],
    [
    ['Disabling SSH password auth before testing keys', 'Locked out of server', 'Always test key login in a second terminal first'],
    ['Removing SUID from sudo or passwd', 'Cannot escalate to root', 'Only remove SUID from binaries you verified are unnecessary'],
    ['Setting AppArmor to enforce without testing', 'Application breaks silently', 'Always test in complain mode first, then switch to enforce'],
    ['Enabling auto-reboot on production without coordination', 'Unexpected downtime', 'Disable auto-reboot in production; use maintenance windows'],
    ['Hardening without documenting changes', 'Cannot troubleshoot or audit', 'Keep a hardening log with CIS control numbers'],
    ['Applying all CIS controls blindly', 'Some controls conflict with app requirements', 'Review each control against your application needs'],
    ],
    )

    db.h2('Hardening Resources')
    db.add_table(
    ['Resource', 'URL / Location', 'Purpose'],
    [
    ['CIS Benchmarks', 'cisecurity.org/cis-benchmarks', 'Official hardening guidelines (free PDF)'],
    ['Lynis', 'cisofy.com/lynis', 'Open-source security auditing tool'],
    ['OpenSCAP', 'open-scap.org', 'NIST SCAP compliance scanner'],
    ['Ubuntu Security Guide', 'ubuntu.com/security', 'Ubuntu-specific security documentation'],
    ['STIGs', 'stigviewer.com', 'DoD Security Technical Implementation Guides'],
    ],
    )

    # =====================================================================
    # PROJECT COMPLETE
    # =====================================================================
    db.h1('Project Complete')

    db.para(
    'Congratulations! You have systematically hardened an Ubuntu 22.04 server against CIS '
    'Benchmark controls and documented the entire process with before-and-after audit scores.'
    )

    db.para('In this project you learned:')
    db.bullet('CIS Benchmarks: How to use industry-standard hardening guidelines with specific control numbers')
    db.bullet('Service hardening: Identifying and disabling unnecessary services to reduce attack surface')
    db.bullet('SSH hardening: Key-based authentication, disabling root login, strong ciphers, and idle timeouts')
    db.bullet('Filesystem security: Auditing SUID/SGID binaries, world-writable files, and unowned files')
    db.bullet('AppArmor: Mandatory access control concepts, enforcing profiles, and creating custom profiles')
    db.bullet('Patch automation: Configuring unattended-upgrades for automatic security patching')
    db.bullet('Audit methodology: Before-and-after scoring to demonstrate compliance improvements')

    db.para('')
    db.para('Key deliverables:')
    db.bullet('Pre-hardening baseline audit report (Lynis)')
    db.bullet('Disabled 7+ unnecessary services and removed unused packages')
    db.bullet('CIS-compliant SSH configuration with key-only authentication')
    db.bullet('SUID/SGID audit with approved baseline and comparison script')
    db.bullet('AppArmor enforcing with custom profile')
    db.bullet('Automated security patching via unattended-upgrades')
    db.bullet('Post-hardening audit report with score comparison')
    db.bullet('Compliance summary mapping changes to CIS control numbers')

    db.para('')
    db.note('\U0001f512', 'Next module: Module 1.3 \u2014 Scripting Languages. You will learn Bash, Python, and PowerShell to automate the hardening checks you performed manually in this project.')

    # =====================================================================
    # SAVE
    # =====================================================================


    # Save
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    db.save(
        os.path.join(base, 'docx', '1.2_Linux-Hardening-Project.docx'),
        os.path.join(base, 'markdown', '1.2_Linux-Hardening-Project.md'),
    )


if __name__ == '__main__':
    generate()
