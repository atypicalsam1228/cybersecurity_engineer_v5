"""
Generates Module 1.3 — Scripting Languages
Cybersecurity Engineer & Architect Training Protocol
"""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from docx_helper import DocumentBuilder


def generate():
    db = DocumentBuilder()

    db.add_title('Security Scripting & Automation Fundamentals')
    db.para('Module 1.3 — Scripting Languages for Cybersecurity Operations')
    db.para('')

    # ── Project Overview ────────────────────────────────────────────────
    db.h1('Project Overview')

    db.h2('Scenario')
    db.para(
    'You have just been hired as a Junior Security Engineer at CyberNova Solutions, '
    'a managed security services provider (MSSP). Your team is responsible for monitoring '
    'dozens of client environments and producing daily compliance reports. Currently, senior '
    'engineers spend hours each morning manually reviewing user accounts, parsing log files, '
    'and running compliance checks by hand. Your manager has tasked you with automating these '
    'repetitive workflows using Bash, Python, and PowerShell so the team can focus on higher-value '
    'threat analysis work.'
    )

    db.h2('Our Solution')
    db.para(
    'In this project, you will build a Security Automation Toolkit consisting of scripts in three '
    'languages. You will create Bash scripts for user auditing and cron-based automation, Python '
    'scripts for log parsing, API-driven threat intelligence lookups, and compliance report generation, '
    'and PowerShell scripts for Windows event log analysis and Active Directory user auditing. By the '
    'end of this project, you will have a portable toolkit that mirrors real-world security operations workflows.'
    )

    db.h2('About the Project')
    db.bullet('Language: Bash, Python 3, PowerShell 7+')
    db.bullet('Environment: Linux VM (Ubuntu 22.04+) for Bash/Python; Windows or PowerShell Core on Linux for PowerShell')
    db.bullet('Difficulty: Beginner to Intermediate')
    db.bullet('Focus: Security automation, log analysis, compliance checking, API integration')

    db.h2('Steps To Be Performed')
    db.numbered('Set up the project workspace and install prerequisites')
    db.numbered('Write Bash scripts: variables, loops, conditionals, functions, and file manipulation')
    db.numbered('Automate Bash scripts with cron scheduling')
    db.numbered('Write Python scripts: file I/O, JSON/YAML parsing, subprocess, and the requests library')
    db.numbered('Build a Python log parser and compliance checker')
    db.numbered('Write PowerShell scripts: cmdlets, pipeline, and remoting basics')
    db.numbered('Create an integrated security audit report generator')
    db.numbered('Verify and test the complete toolkit')

    db.h2('Tools & Technologies Used')
    db.add_table(
    ['Tool / Technology', 'Purpose'],
    [
    ['Bash (GNU Bash 5.x)', 'Shell scripting for Linux automation'],
    ['Python 3.10+', 'General-purpose security scripting'],
    ['PowerShell 7+', 'Windows/hybrid environment scripting'],
    ['cron / crontab', 'Scheduled task automation on Linux'],
    ['requests (Python)', 'HTTP API calls for threat intelligence'],
    ['json / yaml modules', 'Structured data parsing'],
    ['subprocess (Python)', 'Running system commands from Python'],
    ['journalctl / syslog', 'Log sources for parsing exercises'],
    ['VirtualBox / UTM', 'Local VM for safe lab environment'],
    ],
    )

    db.h2('Estimated Time & Cost')
    db.add_table(
    ['Item', 'Detail'],
    [
    ['Estimated Time', '3 hours'],
    ['Compute Cost', 'Free (local VM)'],
    ['Cloud Services', 'None required'],
    ['Software', 'All free / open-source'],
    ],
    )

    db.h2('Architectural Diagram')
    db.code_block([
    '+-------------------------------------------------------------------+',
    '|                   Security Automation Toolkit                     |',
    '+-------------------------------------------------------------------+',
    '|                                                                   |',
    '|  +-------------------+  +--------------------+  +--------------+  |',
    '|  |   Bash Scripts    |  |  Python Scripts    |  |  PowerShell  |  |',
    '|  |                   |  |                    |  |   Scripts    |  |',
    '|  | - user_audit.sh   |  | - log_parser.py    |  | - Get-Audit  |  |',
    '|  | - log_monitor.sh  |  | - compliance.py    |  | - Get-Events |  |',
    '|  | - backup_cron.sh  |  | - threat_intel.py  |  | - Export-CSV |  |',
    '|  +--------+----------+  +---------+----------+  +------+-------+  |',
    '|           |                       |                     |         |',
    '|           v                       v                     v         |',
    '|  +-------------------+  +--------------------+  +--------------+  |',
    '|  |  /var/log/syslog  |  |  JSON/YAML Config  |  |  Event Logs  |  |',
    '|  |  /var/log/auth.log|  |  API Responses     |  |  AD Objects  |  |',
    '|  |  cron scheduler   |  |  CSV/HTML Reports  |  |  CSV Reports |  |',
    '|  +-------------------+  +--------------------+  +--------------+  |',
    '+-------------------------------------------------------------------+',
    ])

    db.h2('Final Result')
    db.para(
    'At the end of this project you will have a fully functional Security Automation Toolkit '
    'containing 8+ scripts across Bash, Python, and PowerShell. The toolkit will automate user '
    'auditing, parse and filter security logs, query a threat intelligence API, generate compliance '
    'reports in CSV and JSON format, and run on a scheduled basis via cron. You will understand how '
    'to choose the right scripting language for each task and how security teams use automation in '
    'daily operations.'
    )

    # ═══════════════════════════════════════════════════════════════════════
    # SECTION 1 — Workspace Setup
    # ═══════════════════════════════════════════════════════════════════════
    db.h1('1. Project Workspace Setup')

    db.para('Before writing any scripts, set up an organized project workspace and install all prerequisites.')

    db.h2('Step 1 — Create the Project Directory Structure')
    db.code_block([
    'mkdir -p ~/security-toolkit/{bash,python,powershell,logs,reports,config}',
    'cd ~/security-toolkit',
    'touch README.md',
    ])

    db.h2('Step 2 — Install Prerequisites')
    db.para('Install Python 3, pip, PowerShell, and required Python packages:')
    db.code_block([
    '# Update packages',
    'sudo apt update && sudo apt upgrade -y',
    '',
    '# Install Python 3 and pip (usually pre-installed on Ubuntu 22.04)',
    'sudo apt install -y python3 python3-pip python3-venv',
    '',
    '# Create a virtual environment for the project',
    'python3 -m venv ~/security-toolkit/venv',
    'source ~/security-toolkit/venv/bin/activate',
    '',
    '# Install Python libraries',
    'pip install requests pyyaml',
    '',
    '# Install PowerShell 7 on Ubuntu',
    'sudo apt install -y wget apt-transport-https',
    'wget -q "https://packages.microsoft.com/config/ubuntu/$(lsb_release -rs)/packages-microsoft-prod.deb"',
    'sudo dpkg -i packages-microsoft-prod.deb',
    'sudo apt update',
    'sudo apt install -y powershell',
    ])

    db.note('\U0001f4cc', 'PowerShell 7 runs on Linux via "pwsh". You do not need a Windows machine to complete the PowerShell sections, though having one available is helpful for the Active Directory exercises.')

    db.h2('Step 3 — Generate Sample Log Data')
    db.para('Create realistic sample logs so your scripts have data to work with:')
    db.code_block([
    'cat > ~/security-toolkit/logs/sample_auth.log << \'LOGEOF\'',
    'Mar 14 08:12:01 webserver sshd[1234]: Accepted publickey for admin from 10.0.1.50 port 22 ssh2',
    'Mar 14 08:15:33 webserver sshd[1240]: Failed password for root from 203.0.113.42 port 22 ssh2',
    'Mar 14 08:15:35 webserver sshd[1240]: Failed password for root from 203.0.113.42 port 22 ssh2',
    'Mar 14 08:15:37 webserver sshd[1240]: Failed password for root from 203.0.113.42 port 22 ssh2',
    'Mar 14 08:15:39 webserver sshd[1240]: Failed password for root from 203.0.113.42 port 22 ssh2',
    'Mar 14 08:15:41 webserver sshd[1240]: Failed password for root from 203.0.113.42 port 22 ssh2',
    'Mar 14 08:20:00 webserver sshd[1301]: Accepted password for developer from 192.168.1.100 port 22 ssh2',
    'Mar 14 09:01:12 webserver sshd[1455]: Failed password for invalid user test from 198.51.100.23 port 22 ssh2',
    'Mar 14 09:01:14 webserver sshd[1455]: Failed password for invalid user admin from 198.51.100.23 port 22 ssh2',
    'Mar 14 09:30:00 webserver sudo: developer : TTY=pts/0 ; PWD=/home/developer ; USER=root ; COMMAND=/bin/systemctl restart nginx',
    'Mar 14 10:00:01 webserver CRON[1678]: (root) CMD (/usr/local/bin/backup.sh)',
    'Mar 14 10:05:22 webserver sshd[1700]: Accepted publickey for deployer from 10.0.1.60 port 22 ssh2',
    'Mar 14 11:15:00 webserver sshd[1890]: Failed password for root from 203.0.113.42 port 22 ssh2',
    'Mar 14 11:15:02 webserver sshd[1890]: Failed password for root from 203.0.113.42 port 22 ssh2',
    'Mar 14 11:15:04 webserver sshd[1890]: Failed password for root from 203.0.113.42 port 22 ssh2',
    'LOGEOF',
    ])

    db.h2('Step 4 — Create a Sample Compliance Policy (YAML)')
    db.para('Create a YAML configuration file that defines compliance rules:')
    db.code_block([
    'cat > ~/security-toolkit/config/compliance_policy.yaml << \'YAMLEOF\'',
    'policy_name: "CyberNova Baseline Security Policy"',
    'version: "1.0"',
    'last_updated: "2026-03-14"',
    '',
    'rules:',
    '  - id: "SEC-001"',
    '    name: "No passwordless accounts"',
    '    description: "All user accounts must have a password set"',
    '    check: "password_set"',
    '    severity: "CRITICAL"',
    '',
    '  - id: "SEC-002"',
    '    name: "Root SSH disabled"',
    '    description: "SSH root login must be disabled"',
    '    check: "root_ssh_disabled"',
    '    severity: "HIGH"',
    '',
    '  - id: "SEC-003"',
    '    name: "No unauthorized SUID binaries"',
    '    description: "Only approved binaries may have SUID bit set"',
    '    check: "suid_binaries"',
    '    severity: "HIGH"',
    '    approved_suid:',
    '      - /usr/bin/passwd',
    '      - /usr/bin/sudo',
    '      - /usr/bin/chfn',
    '      - /usr/bin/chsh',
    '      - /usr/bin/newgrp',
    '      - /usr/bin/gpasswd',
    '      - /usr/bin/mount',
    '      - /usr/bin/umount',
    '      - /usr/bin/su',
    '',
    '  - id: "SEC-004"',
    '    name: "Firewall enabled"',
    '    description: "UFW firewall must be active"',
    '    check: "firewall_active"',
    '    severity: "CRITICAL"',
    '',
    '  - id: "SEC-005"',
    '    name: "Failed login threshold"',
    '    description: "Alert if more than 5 failed logins from a single IP"',
    '    check: "failed_login_threshold"',
    '    threshold: 5',
    '    severity: "MEDIUM"',
    'YAMLEOF',
    ])

    db.h2('Step 5 — Verify the Workspace')
    db.code_block([
    'tree ~/security-toolkit',
    'python3 --version',
    'pwsh --version',
    'bash --version | head -1',
    ])

    db.para('Expected output structure:')
    db.code_block([
    'security-toolkit/',
    '  bash/',
    '  python/',
    '  powershell/',
    '  logs/',
    '    sample_auth.log',
    '  reports/',
    '  config/',
    '    compliance_policy.yaml',
    '  venv/',
    '  README.md',
    ])

    db.summary_list([
    'Created organized project directory with language-specific folders',
    'Installed Python 3, pip, required libraries (requests, pyyaml), and PowerShell 7',
    'Generated sample authentication log data for parsing exercises',
    'Created a YAML compliance policy configuration file',
    ])

    # ═══════════════════════════════════════════════════════════════════════
    # SECTION 2 — Bash: Variables, Loops, Conditionals, Functions
    # ═══════════════════════════════════════════════════════════════════════
    db.h1('2. Bash Scripting — Core Fundamentals')

    db.para(
    'Bash is the default shell on most Linux systems and the go-to language for quick '
    'system administration tasks. In this section you will build a user auditing script that '
    'demonstrates variables, loops, conditionals, functions, and file manipulation.'
    )

    db.h2('Step 1 — Create the User Audit Script')
    db.para('This script audits local user accounts for security issues:')
    db.code_block([
    'cat > ~/security-toolkit/bash/user_audit.sh << \'BASHEOF\'',
    '#!/usr/bin/env bash',
    '# ============================================================',
    '# user_audit.sh — Audit local user accounts for security issues',
    '# CyberNova Solutions — Security Automation Toolkit',
    '# ============================================================',
    '',
    'set -euo pipefail',
    '',
    '# ── Variables ──',
    'REPORT_DIR="$HOME/security-toolkit/reports"',
    'TIMESTAMP=$(date +"%Y%m%d_%H%M%S")',
    'REPORT_FILE="${REPORT_DIR}/user_audit_${TIMESTAMP}.txt"',
    'TOTAL_USERS=0',
    'ISSUES_FOUND=0',
    'MIN_UID=1000      # Minimum UID for regular (non-system) users',
    '',
    '# ── Functions ──',
    '',
    'log_header() {',
    '    echo "=========================================="',
    '    echo " CyberNova User Audit Report"',
    '    echo " Generated: $(date)"',
    '    echo " Hostname:  $(hostname)"',
    '    echo "=========================================="',
    '    echo ""',
    '}',
    '',
    'log_finding() {',
    '    # Usage: log_finding "SEVERITY" "message"',
    '    local severity="$1"',
    '    local message="$2"',
    '    echo "[${severity}] ${message}"',
    '    ((ISSUES_FOUND++)) || true',
    '}',
    '',
    'check_password_status() {',
    '    local username="$1"',
    '    # passwd -S returns status: P (password set), L (locked), NP (no password)',
    '    local status',
    '    status=$(sudo passwd -S "$username" 2>/dev/null | awk \'{print $2}\')',
    '',
    '    if [[ "$status" == "NP" ]]; then',
    '        log_finding "CRITICAL" "User $username has NO PASSWORD set"',
    '    elif [[ "$status" == "L" ]]; then',
    '        echo "  [INFO] User $username account is locked"',
    '    fi',
    '}',
    '',
    'check_shell() {',
    '    local username="$1"',
    '    local shell="$2"',
    '',
    '    # Flag if system accounts have interactive shells',
    '    local uid',
    '    uid=$(id -u "$username" 2>/dev/null || echo "0")',
    '',
    '    if [[ "$uid" -lt "$MIN_UID" && "$uid" -ne 0 ]]; then',
    '        if [[ "$shell" == */bash || "$shell" == */sh || "$shell" == */zsh ]]; then',
    '            log_finding "WARNING" "System user $username (UID $uid) has interactive shell: $shell"',
    '        fi',
    '    fi',
    '}',
    '',
    'check_home_permissions() {',
    '    local username="$1"',
    '    local homedir="$2"',
    '',
    '    if [[ -d "$homedir" ]]; then',
    '        local perms',
    '        perms=$(stat -c "%a" "$homedir" 2>/dev/null)',
    '        if [[ "$perms" -gt 750 ]]; then',
    '            log_finding "WARNING" "User $username home directory $homedir has loose permissions: $perms"',
    '        fi',
    '    fi',
    '}',
    '',
    '# ── Main Logic ──',
    '',
    'echo "Starting user audit..."',
    '',
    '# Write report with header',
    'log_header | tee "$REPORT_FILE"',
    '',
    '# Loop through /etc/passwd',
    'while IFS=: read -r username password uid gid comment homedir shell; do',
    '    # Conditional: only audit regular users (UID >= 1000) and root',
    '    if [[ "$uid" -ge "$MIN_UID" || "$uid" -eq 0 ]]; then',
    '        ((TOTAL_USERS++)) || true',
    '        echo "--- Auditing: $username (UID: $uid) ---" | tee -a "$REPORT_FILE"',
    '',
    '        # Run checks',
    '        check_password_status "$username" | tee -a "$REPORT_FILE"',
    '        check_shell "$username" "$shell" | tee -a "$REPORT_FILE"',
    '        check_home_permissions "$username" "$homedir" | tee -a "$REPORT_FILE"',
    '    fi',
    'done < /etc/passwd',
    '',
    '# ── Summary ──',
    'echo "" | tee -a "$REPORT_FILE"',
    'echo "=========================================="  | tee -a "$REPORT_FILE"',
    'echo " Audit Complete"                            | tee -a "$REPORT_FILE"',
    'echo " Total users audited: $TOTAL_USERS"         | tee -a "$REPORT_FILE"',
    'echo " Issues found:        $ISSUES_FOUND"        | tee -a "$REPORT_FILE"',
    'echo " Report saved to:     $REPORT_FILE"         | tee -a "$REPORT_FILE"',
    'echo "=========================================="  | tee -a "$REPORT_FILE"',
    'BASHEOF',
    '',
    'chmod +x ~/security-toolkit/bash/user_audit.sh',
    ])

    db.note('\U0001f4cc', 'The set -euo pipefail line at the top enables strict mode: exit on error (-e), treat unset variables as errors (-u), and fail on any command in a pipeline (-o pipefail). Always use this in production scripts.')

    db.h2('Step 2 — Run the User Audit Script')
    db.code_block([
    'cd ~/security-toolkit',
    'sudo bash bash/user_audit.sh',
    ])

    db.para('Review the generated report:')
    db.code_block([
    'cat ~/security-toolkit/reports/user_audit_*.txt',
    ])

    db.h2('Step 3 — Bash Concepts Reference')
    db.add_table(
    ['Concept', 'Syntax', 'Example from Script'],
    [
    ['Variable assignment', 'VAR="value"', 'REPORT_DIR="$HOME/security-toolkit/reports"'],
    ['Command substitution', '$(command)', 'TIMESTAMP=$(date +"%Y%m%d_%H%M%S")'],
    ['Function definition', 'func_name() { ... }', 'log_finding() { local severity="$1"; ... }'],
    ['For/While loop', 'while read; do ... done', 'while IFS=: read -r username ... ; do'],
    ['Conditional (if)', 'if [[ condition ]]; then', 'if [[ "$status" == "NP" ]]; then'],
    ['Arithmetic', '((var++)) || true', '((ISSUES_FOUND++)) || true'],
    ['File redirection', 'cmd | tee file', 'echo "..." | tee -a "$REPORT_FILE"'],
    ],
    )

    db.summary_list([
    'Created a Bash user audit script using variables, loops, conditionals, and functions',
    'Used /etc/passwd parsing to audit user accounts for security issues',
    'Checked password status, shell assignments, and home directory permissions',
    'Generated a timestamped audit report in the reports/ directory',
    ])

    # ═══════════════════════════════════════════════════════════════════════
    # SECTION 3 — Bash: Log Monitoring & Cron Automation
    # ═══════════════════════════════════════════════════════════════════════
    db.h1('3. Bash Scripting — Log Monitoring & Cron Automation')

    db.para(
    'Now build a log monitoring script and schedule it with cron to run automatically. '
    'This demonstrates file manipulation, pattern matching, and cron scheduling.'
    )

    db.h2('Step 1 — Create the Log Monitor Script')
    db.code_block([
    'cat > ~/security-toolkit/bash/log_monitor.sh << \'BASHEOF\'',
    '#!/usr/bin/env bash',
    '# ============================================================',
    '# log_monitor.sh — Monitor auth logs for suspicious activity',
    '# ============================================================',
    '',
    'set -euo pipefail',
    '',
    'LOG_FILE="${1:-$HOME/security-toolkit/logs/sample_auth.log}"',
    'REPORT_DIR="$HOME/security-toolkit/reports"',
    'TIMESTAMP=$(date +"%Y%m%d_%H%M%S")',
    'ALERT_FILE="${REPORT_DIR}/alerts_${TIMESTAMP}.txt"',
    'THRESHOLD=3',
    '',
    'echo "=== SSH Log Monitor Report ===" > "$ALERT_FILE"',
    'echo "Generated: $(date)" >> "$ALERT_FILE"',
    'echo "Log file:  $LOG_FILE" >> "$ALERT_FILE"',
    'echo "" >> "$ALERT_FILE"',
    '',
    '# ── Count failed logins per IP ──',
    'echo "--- Failed Login Attempts by IP ---" >> "$ALERT_FILE"',
    '',
    '# Use awk to extract IPs from failed password lines, sort, and count',
    'grep "Failed password" "$LOG_FILE" \\',
    '    | grep -oP "from \\K[0-9]+\\.[0-9]+\\.[0-9]+\\.[0-9]+" \\',
    '    | sort \\',
    '    | uniq -c \\',
    '    | sort -rn \\',
    '    | while read -r count ip; do',
    '        if [[ "$count" -ge "$THRESHOLD" ]]; then',
    '            echo "[ALERT] $ip — $count failed attempts (exceeds threshold of $THRESHOLD)" >> "$ALERT_FILE"',
    '        else',
    '            echo "[INFO]  $ip — $count failed attempts" >> "$ALERT_FILE"',
    '        fi',
    '    done',
    '',
    'echo "" >> "$ALERT_FILE"',
    '',
    '# ── Successful logins ──',
    'echo "--- Successful Logins ---" >> "$ALERT_FILE"',
    'grep "Accepted" "$LOG_FILE" \\',
    '    | awk \'{for(i=1;i<=NF;i++) if($i=="from") print $(i-2), $i, $(i+1)}\' \\',
    '    >> "$ALERT_FILE"',
    '',
    'echo "" >> "$ALERT_FILE"',
    '',
    '# ── Sudo usage ──',
    'echo "--- Sudo Commands Executed ---" >> "$ALERT_FILE"',
    'grep "sudo:" "$LOG_FILE" >> "$ALERT_FILE" 2>/dev/null || echo "  No sudo activity found" >> "$ALERT_FILE"',
    '',
    'echo "" >> "$ALERT_FILE"',
    'echo "=== End of Report ===" >> "$ALERT_FILE"',
    '',
    'echo "Alert report saved to: $ALERT_FILE"',
    'cat "$ALERT_FILE"',
    'BASHEOF',
    '',
    'chmod +x ~/security-toolkit/bash/log_monitor.sh',
    ])

    db.h2('Step 2 — Run the Log Monitor')
    db.code_block([
    'bash ~/security-toolkit/bash/log_monitor.sh',
    ])
    db.para('You should see alerts for IP 203.0.113.42 which has 8 failed login attempts in the sample data.')

    db.h2('Step 3 — Schedule with Cron')
    db.para('Create a wrapper script that cron will execute:')
    db.code_block([
    'cat > ~/security-toolkit/bash/cron_log_check.sh << \'BASHEOF\'',
    '#!/usr/bin/env bash',
    '# Cron wrapper — runs log monitor against live auth log',
    'LOG_SOURCE="/var/log/auth.log"',
    '',
    '# Fall back to sample log if auth.log is not readable',
    'if [[ ! -r "$LOG_SOURCE" ]]; then',
    '    LOG_SOURCE="$HOME/security-toolkit/logs/sample_auth.log"',
    'fi',
    '',
    'bash "$HOME/security-toolkit/bash/log_monitor.sh" "$LOG_SOURCE"',
    'BASHEOF',
    '',
    'chmod +x ~/security-toolkit/bash/cron_log_check.sh',
    ])

    db.para('Add the cron job to run every 15 minutes:')
    db.code_block([
    '# Open the crontab editor',
    'crontab -e',
    '',
    '# Add this line (runs every 15 minutes):',
    '*/15 * * * * /bin/bash $HOME/security-toolkit/bash/cron_log_check.sh >> $HOME/security-toolkit/logs/cron_output.log 2>&1',
    ])

    db.h2('Step 4 — Verify Cron is Scheduled')
    db.code_block([
    'crontab -l',
    ])

    db.note('\U0001f4a1', 'Cron syntax: minute hour day-of-month month day-of-week command. The */15 means "every 15 minutes". In production, you would also add error notification (e.g., email or Slack webhook) when alerts are generated.')

    db.add_table(
    ['Cron Expression', 'Schedule'],
    [
    ['*/15 * * * *', 'Every 15 minutes'],
    ['0 * * * *', 'Every hour on the hour'],
    ['0 8 * * 1-5', 'Weekdays at 8:00 AM'],
    ['0 0 * * 0', 'Sundays at midnight'],
    ['0 6,18 * * *', 'Every day at 6 AM and 6 PM'],
    ],
    )

    db.summary_list([
    'Built a log monitor that detects brute-force SSH attacks by counting failed login attempts per IP',
    'Extracted successful logins and sudo activity from auth logs',
    'Scheduled the monitor to run automatically every 15 minutes via cron',
    'Learned cron syntax and how to redirect cron output to a log file',
    ])

    # ═══════════════════════════════════════════════════════════════════════
    # SECTION 4 — Python: File I/O, JSON/YAML Parsing
    # ═══════════════════════════════════════════════════════════════════════
    db.h1('4. Python Scripting — Log Parser & Data Processing')

    db.para(
    'Python is the most versatile scripting language in cybersecurity. Its rich standard library '
    'and third-party ecosystem make it ideal for log parsing, data analysis, API integration, and '
    'report generation. In this section you will build a structured log parser with JSON output.'
    )

    db.h2('Step 1 — Create the Log Parser')
    db.code_block([
    'cat > ~/security-toolkit/python/log_parser.py << \'PYEOF\'',
    '#!/usr/bin/env python3',
    '"""',
    'log_parser.py — Parse authentication logs and produce structured output.',
    'CyberNova Solutions — Security Automation Toolkit',
    '"""',
    '',
    'import re',
    'import json',
    'import sys',
    'from collections import Counter, defaultdict',
    'from datetime import datetime',
    'from pathlib import Path',
    '',
    '',
    'def parse_auth_log(log_path: str) -> dict:',
    '    """Parse an auth.log file and return structured findings."""',
    '',
    '    results = {',
    '        "scan_time": datetime.now().isoformat(),',
    '        "log_file": log_path,',
    '        "failed_logins": Counter(),',
    '        "successful_logins": [],',
    '        "sudo_commands": [],',
    '        "invalid_users": set(),',
    '    }',
    '',
    '    # Regex patterns for different log events',
    '    patterns = {',
    '        "failed": re.compile(',
    '            r"Failed password for (?:invalid user )?(\S+) from (\S+)"',
    '        ),',
    '        "accepted": re.compile(',
    '            r"Accepted (\S+) for (\S+) from (\S+)"',
    '        ),',
    '        "sudo": re.compile(',
    '            r"sudo:\s+(\S+)\s+:.*COMMAND=(.*)"',
    '        ),',
    '        "invalid_user": re.compile(',
    '            r"Failed password for invalid user (\S+)"',
    '        ),',
    '    }',
    '',
    '    log_file = Path(log_path)',
    '    if not log_file.exists():',
    '        print(f"Error: Log file not found: {log_path}", file=sys.stderr)',
    '        sys.exit(1)',
    '',
    '    with open(log_file, "r") as f:',
    '        for line in f:',
    '            line = line.strip()',
    '',
    '            # Check for failed logins',
    '            match = patterns["failed"].search(line)',
    '            if match:',
    '                user, ip = match.groups()',
    '                results["failed_logins"][ip] += 1',
    '',
    '            # Check for invalid user attempts',
    '            match = patterns["invalid_user"].search(line)',
    '            if match:',
    '                results["invalid_users"].add(match.group(1))',
    '',
    '            # Check for successful logins',
    '            match = patterns["accepted"].search(line)',
    '            if match:',
    '                method, user, ip = match.groups()',
    '                results["successful_logins"].append({',
    '                    "user": user,',
    '                    "ip": ip,',
    '                    "method": method,',
    '                })',
    '',
    '            # Check for sudo usage',
    '            match = patterns["sudo"].search(line)',
    '            if match:',
    '                user, command = match.groups()',
    '                results["sudo_commands"].append({',
    '                    "user": user,',
    '                    "command": command.strip(),',
    '                })',
    '',
    '    return results',
    '',
    '',
    'def generate_report(results: dict, output_path: str) -> None:',
    '    """Generate a JSON report from parsed results."""',
    '',
    '    # Convert Counter and set to serializable types',
    '    report = {',
    '        "scan_time": results["scan_time"],',
    '        "log_file": results["log_file"],',
    '        "summary": {',
    '            "total_failed_ips": len(results["failed_logins"]),',
    '            "total_failed_attempts": sum(results["failed_logins"].values()),',
    '            "total_successful_logins": len(results["successful_logins"]),',
    '            "total_sudo_commands": len(results["sudo_commands"]),',
    '            "invalid_usernames_attempted": sorted(results["invalid_users"]),',
    '        },',
    '        "failed_logins_by_ip": dict(results["failed_logins"].most_common()),',
    '        "successful_logins": results["successful_logins"],',
    '        "sudo_commands": results["sudo_commands"],',
    '        "alerts": [],',
    '    }',
    '',
    '    # Generate alerts for IPs with > 5 failed attempts',
    '    for ip, count in results["failed_logins"].most_common():',
    '        if count >= 5:',
    '            report["alerts"].append({',
    '                "severity": "HIGH",',
    '                "message": f"Possible brute-force from {ip}: {count} failed attempts",',
    '                "ip": ip,',
    '                "count": count,',
    '            })',
    '',
    '    # Write JSON report',
    '    output = Path(output_path)',
    '    output.parent.mkdir(parents=True, exist_ok=True)',
    '    with open(output, "w") as f:',
    '        json.dump(report, f, indent=2)',
    '',
    '    print(f"  Failed login IPs:     {report[\'summary\'][\'total_failed_ips\']}")',
    '    print(f"  Failed attempts:      {report[\'summary\'][\'total_failed_attempts\']}")',
    '    print(f"  Successful logins:    {report[\'summary\'][\'total_successful_logins\']}")',
    '    print(f"  Sudo commands:        {report[\'summary\'][\'total_sudo_commands\']}")',
    '    print(f"  Alerts generated:     {len(report[\'alerts\'])}")',
    '',
    '',
    'if __name__ == "__main__":',
    '    log_path = sys.argv[1] if len(sys.argv) > 1 else str(',
    '        Path.home() / "security-toolkit" / "logs" / "sample_auth.log"',
    '    )',
    '    output_path = str(',
    '        Path.home() / "security-toolkit" / "reports" / "log_analysis.json"',
    '    )',
    '',
    '    results = parse_auth_log(log_path)',
    '    generate_report(results, output_path)',
    'PYEOF',
    ])

    db.h2('Step 2 — Run the Log Parser')
    db.code_block([
    'cd ~/security-toolkit',
    'python3 python/log_parser.py',
    ])

    db.para('View the structured JSON output:')
    db.code_block([
    'cat ~/security-toolkit/reports/log_analysis.json | python3 -m json.tool',
    ])

    db.note('\U0001f4cc', 'The parser uses regex with named groups and Python\'s Counter class for efficient counting. In production, you would use a proper log parsing library like python-syslog-rfc5424 or feed logs into a SIEM.')

    db.h2('Step 3 — Python Concepts Reference')
    db.add_table(
    ['Concept', 'Module / Syntax', 'Use Case'],
    [
    ['File I/O', 'open(), Path()', 'Reading log files, writing reports'],
    ['Regex', 're.compile(), .search()', 'Pattern matching in log lines'],
    ['JSON', 'json.dump(), json.load()', 'Structured report output'],
    ['Collections', 'Counter, defaultdict', 'Counting occurrences efficiently'],
    ['f-strings', 'f"text {var}"', 'String formatting in reports'],
    ['Type hints', 'def func(x: str) -> dict', 'Self-documenting function signatures'],
    ['sys.argv', 'sys.argv[1]', 'Command-line argument handling'],
    ['pathlib', 'Path.home() / "dir"', 'Cross-platform file path handling'],
    ],
    )

    db.summary_list([
    'Built a Python log parser using regex to extract failed logins, successful logins, and sudo commands',
    'Used Counter and defaultdict for efficient data aggregation',
    'Generated structured JSON reports with alerts for brute-force detection',
    'Practiced file I/O with pathlib for cross-platform compatibility',
    ])

    # ═══════════════════════════════════════════════════════════════════════
    # SECTION 5 — Python: Compliance Checker with YAML & subprocess
    # ═══════════════════════════════════════════════════════════════════════
    db.h1('5. Python Scripting — Compliance Checker')

    db.para(
    'Now build a compliance checker that reads the YAML policy file, runs system checks '
    'using the subprocess module, and generates a pass/fail compliance report.'
    )

    db.h2('Step 1 — Create the Compliance Checker')
    db.code_block([
    'cat > ~/security-toolkit/python/compliance_checker.py << \'PYEOF\'',
    '#!/usr/bin/env python3',
    '"""',
    'compliance_checker.py — Check system against YAML-defined security policy.',
    'CyberNova Solutions — Security Automation Toolkit',
    '"""',
    '',
    'import subprocess',
    'import yaml',
    'import json',
    'import sys',
    'from datetime import datetime',
    'from pathlib import Path',
    '',
    '',
    'def run_command(cmd: str) -> tuple:',
    '    """Run a shell command and return (returncode, stdout, stderr)."""',
    '    try:',
    '        result = subprocess.run(',
    '            cmd, shell=True, capture_output=True, text=True, timeout=30',
    '        )',
    '        return result.returncode, result.stdout.strip(), result.stderr.strip()',
    '    except subprocess.TimeoutExpired:',
    '        return -1, "", "Command timed out"',
    '',
    '',
    'def check_password_set() -> dict:',
    '    """SEC-001: Check that no accounts have empty passwords."""',
    '    rc, out, _ = run_command(',
    '        "sudo awk -F: \'($2 == \"\" || $2 == \"!\") && $3 >= 1000 {print $1}\' /etc/shadow"',
    '    )',
    '    users_without_pw = [u for u in out.split("\\n") if u.strip()] if out else []',
    '    return {',
    '        "passed": len(users_without_pw) == 0,',
    '        "details": f"Users without passwords: {users_without_pw}" if users_without_pw',
    '                   else "All user accounts have passwords set",',
    '    }',
    '',
    '',
    'def check_root_ssh_disabled() -> dict:',
    '    """SEC-002: Verify root SSH login is disabled."""',
    '    rc, out, _ = run_command(',
    '        "grep -i \'^PermitRootLogin\' /etc/ssh/sshd_config 2>/dev/null || echo \'not_found\'"',
    '    )',
    '    if "not_found" in out:',
    '        return {"passed": False, "details": "PermitRootLogin not configured in sshd_config"}',
    '    disabled = any(x in out.lower() for x in ["no", "prohibit-password"])',
    '    return {',
    '        "passed": disabled,',
    '        "details": f"sshd_config: {out}",',
    '    }',
    '',
    '',
    'def check_suid_binaries(approved: list) -> dict:',
    '    """SEC-003: Find SUID binaries not in the approved list."""',
    '    rc, out, _ = run_command("find / -perm -4000 -type f 2>/dev/null")',
    '    found = [f for f in out.split("\\n") if f.strip()] if out else []',
    '    unauthorized = [f for f in found if f not in approved]',
    '    return {',
    '        "passed": len(unauthorized) == 0,',
    '        "details": f"Unauthorized SUID binaries: {unauthorized}" if unauthorized',
    '                   else f"All {len(found)} SUID binaries are approved",',
    '    }',
    '',
    '',
    'def check_firewall_active() -> dict:',
    '    """SEC-004: Verify UFW firewall is active."""',
    '    rc, out, _ = run_command("sudo ufw status 2>/dev/null")',
    '    active = "Status: active" in out',
    '    return {',
    '        "passed": active,',
    '        "details": out.split("\\n")[0] if out else "UFW not installed",',
    '    }',
    '',
    '',
    'def check_failed_login_threshold(threshold: int) -> dict:',
    '    """SEC-005: Check auth log for brute-force indicators."""',
    '    log_path = Path.home() / "security-toolkit" / "logs" / "sample_auth.log"',
    '    if not log_path.exists():',
    '        return {"passed": True, "details": "No auth log available to check"}',
    '',
    '    rc, out, _ = run_command(',
    '        f"grep \'Failed password\' {log_path} | grep -oP \'from \\\\K[0-9.]+\' | sort | uniq -c | sort -rn"',
    '    )',
    '    violations = []',
    '    for line in out.split("\\n"):',
    '        line = line.strip()',
    '        if line:',
    '            parts = line.split()',
    '            if len(parts) == 2 and int(parts[0]) >= threshold:',
    '                violations.append({"ip": parts[1], "count": int(parts[0])})',
    '',
    '    return {',
    '        "passed": len(violations) == 0,',
    '        "details": f"IPs exceeding threshold: {violations}" if violations',
    '                   else "No IPs exceed the failed login threshold",',
    '    }',
    '',
    '',
    '# Map rule IDs to check functions',
    'CHECK_MAP = {',
    '    "password_set": check_password_set,',
    '    "root_ssh_disabled": check_root_ssh_disabled,',
    '    "suid_binaries": check_suid_binaries,',
    '    "firewall_active": check_firewall_active,',
    '    "failed_login_threshold": check_failed_login_threshold,',
    '}',
    '',
    '',
    'def main():',
    '    policy_path = Path.home() / "security-toolkit" / "config" / "compliance_policy.yaml"',
    '',
    '    # Load YAML policy',
    '    with open(policy_path, "r") as f:',
    '        policy = yaml.safe_load(f)',
    '',
    '    print(f"\\n  Policy: {policy[\'policy_name\']} v{policy[\'version\']}")',
    '    print(f"  Running {len(policy[\'rules\'])} compliance checks...\\n")',
    '',
    '    report = {',
    '        "policy": policy["policy_name"],',
    '        "version": policy["version"],',
    '        "scan_time": datetime.now().isoformat(),',
    '        "hostname": subprocess.getoutput("hostname"),',
    '        "results": [],',
    '        "summary": {"passed": 0, "failed": 0, "total": len(policy["rules"])},',
    '    }',
    '',
    '    for rule in policy["rules"]:',
    '        check_fn = CHECK_MAP.get(rule["check"])',
    '        if not check_fn:',
    '            print(f"  [SKIP] {rule[\'id\']}: No check function for \'{rule[\'check\']}\'")',
    '            continue',
    '',
    '        # Pass extra args based on rule config',
    '        if rule["check"] == "suid_binaries":',
    '            result = check_fn(rule.get("approved_suid", []))',
    '        elif rule["check"] == "failed_login_threshold":',
    '            result = check_fn(rule.get("threshold", 5))',
    '        else:',
    '            result = check_fn()',
    '',
    '        status = "PASS" if result["passed"] else "FAIL"',
    '        icon = "+" if result["passed"] else "x"',
    '        report["results"].append({',
    '            "rule_id": rule["id"],',
    '            "name": rule["name"],',
    '            "severity": rule["severity"],',
    '            "status": status,',
    '            "details": result["details"],',
    '        })',
    '',
    '        if result["passed"]:',
    '            report["summary"]["passed"] += 1',
    '        else:',
    '            report["summary"]["failed"] += 1',
    '',
    '        print(f"  [{icon}] {rule[\'id\']} ({rule[\'severity\']}): {rule[\'name\']} — {status}")',
    '        print(f"      {result[\'details\']}")',
    '',
    '    # Save JSON report',
    '    output_path = Path.home() / "security-toolkit" / "reports" / "compliance_report.json"',
    '    with open(output_path, "w") as f:',
    '        json.dump(report, f, indent=2)',
    '',
    '    print(f"\\n  Results: {report[\'summary\'][\'passed\']}/{report[\'summary\'][\'total\']} passed")',
    '',
    '',
    'if __name__ == "__main__":',
    '    main()',
    'PYEOF',
    ])

    db.h2('Step 2 — Run the Compliance Checker')
    db.code_block([
    'cd ~/security-toolkit',
    'sudo python3 python/compliance_checker.py',
    ])

    db.note('\U0001f512', 'The compliance checker requires sudo for some checks (reading /etc/shadow, checking UFW status). In production, you would run compliance scanners under a dedicated service account with precisely scoped sudo permissions.')

    db.h2('Step 3 — Examine the JSON Report')
    db.code_block([
    'cat ~/security-toolkit/reports/compliance_report.json | python3 -m json.tool',
    ])

    db.para('The report contains:')
    db.bullet('Policy metadata (name, version, scan time)')
    db.bullet('Per-rule results with pass/fail status, severity, and details')
    db.bullet('Summary counts for quick dashboard integration')

    db.summary_list([
    'Built a Python compliance checker that reads security policy from YAML',
    'Used subprocess.run() to execute system commands and capture output',
    'Implemented 5 security checks: passwords, SSH config, SUID binaries, firewall, failed logins',
    'Generated structured JSON compliance reports with pass/fail results',
    ])

    # ═══════════════════════════════════════════════════════════════════════
    # SECTION 6 — Python: Threat Intel API Integration
    # ═══════════════════════════════════════════════════════════════════════
    db.h1('6. Python Scripting — Threat Intelligence API Lookup')

    db.para(
    'Security teams frequently query threat intelligence APIs to check whether an IP address '
    'or domain is known to be malicious. In this section you will use the requests library '
    'to query a free API and enrich your log analysis data.'
    )

    db.h2('Step 1 — Create the Threat Intel Script')
    db.code_block([
    'cat > ~/security-toolkit/python/threat_intel.py << \'PYEOF\'',
    '#!/usr/bin/env python3',
    '"""',
    'threat_intel.py — Query IP reputation using the AbuseIPDB-style free API.',
    'Uses ip-api.com (free, no key needed) for geolocation + basic info.',
    'CyberNova Solutions — Security Automation Toolkit',
    '"""',
    '',
    'import json',
    'import sys',
    'import time',
    'import csv',
    'from datetime import datetime',
    'from pathlib import Path',
    '',
    'try:',
    '    import requests',
    'except ImportError:',
    '    print("Error: requests library not installed. Run: pip install requests")',
    '    sys.exit(1)',
    '',
    '',
    'def lookup_ip(ip: str) -> dict:',
    '    """Query ip-api.com for geolocation and ISP info (free, no API key)."""',
    '    url = f"http://ip-api.com/json/{ip}?fields=status,message,country,regionName,city,isp,org,as,query"',
    '    try:',
    '        response = requests.get(url, timeout=10)',
    '        response.raise_for_status()',
    '        data = response.json()',
    '        if data.get("status") == "success":',
    '            return {',
    '                "ip": ip,',
    '                "country": data.get("country", "Unknown"),',
    '                "region": data.get("regionName", "Unknown"),',
    '                "city": data.get("city", "Unknown"),',
    '                "isp": data.get("isp", "Unknown"),',
    '                "org": data.get("org", "Unknown"),',
    '                "as_number": data.get("as", "Unknown"),',
    '                "lookup_status": "success",',
    '            }',
    '        else:',
    '            return {"ip": ip, "lookup_status": "failed", "error": data.get("message", "Unknown error")}',
    '    except requests.RequestException as e:',
    '        return {"ip": ip, "lookup_status": "error", "error": str(e)}',
    '',
    '',
    'def enrich_log_report(log_report_path: str, output_path: str) -> None:',
    '    """Read the JSON log report, look up flagged IPs, and write enriched report."""',
    '',
    '    with open(log_report_path, "r") as f:',
    '        report = json.load(f)',
    '',
    '    flagged_ips = list(report.get("failed_logins_by_ip", {}).keys())',
    '    print(f"  Found {len(flagged_ips)} IPs to investigate\\n")',
    '',
    '    enriched = []',
    '    for ip in flagged_ips:',
    '        print(f"  Looking up {ip}...", end=" ")',
    '        info = lookup_ip(ip)',
    '        info["failed_attempts"] = report["failed_logins_by_ip"].get(ip, 0)',
    '        enriched.append(info)',
    '        print(f"{info.get(\'country\', \'?\')} / {info.get(\'isp\', \'?\')}")',
    '        time.sleep(1.5)  # Rate limit: ip-api.com allows 45 requests/minute',
    '',
    '    # Save enriched JSON',
    '    enriched_report = {',
    '        "scan_time": datetime.now().isoformat(),',
    '        "source_report": log_report_path,',
    '        "enriched_ips": enriched,',
    '    }',
    '    with open(output_path, "w") as f:',
    '        json.dump(enriched_report, f, indent=2)',
    '',
    '    # Also save CSV for spreadsheet use',
    '    csv_path = output_path.replace(".json", ".csv")',
    '    if enriched:',
    '        with open(csv_path, "w", newline="") as f:',
    '            writer = csv.DictWriter(f, fieldnames=enriched[0].keys())',
    '            writer.writeheader()',
    '            writer.writerows(enriched)',
    '',
    '    print(f"\\n  Enriched report: {output_path}")',
    '    print(f"  CSV export:      {csv_path}")',
    '',
    '',
    'if __name__ == "__main__":',
    '    report_dir = Path.home() / "security-toolkit" / "reports"',
    '    log_report = str(report_dir / "log_analysis.json")',
    '    output = str(report_dir / "threat_intel_report.json")',
    '',
    '    if not Path(log_report).exists():',
    '        print("Error: Run log_parser.py first to generate log_analysis.json")',
    '        sys.exit(1)',
    '',
    '    print("\\n  === CyberNova Threat Intelligence Lookup ===\\n")',
    '    enrich_log_report(log_report, output)',
    'PYEOF',
    ])

    db.h2('Step 2 — Run the Threat Intel Lookup')
    db.para('First ensure the log parser has been run, then run the threat intel script:')
    db.code_block([
    'cd ~/security-toolkit',
    'python3 python/log_parser.py',
    'python3 python/threat_intel.py',
    ])

    db.h2('Step 3 — Review the Enriched Report')
    db.code_block([
    'cat ~/security-toolkit/reports/threat_intel_report.json | python3 -m json.tool',
    'cat ~/security-toolkit/reports/threat_intel_report.csv',
    ])

    db.note('\U0001f4a1', 'The ip-api.com service is free and requires no API key, making it ideal for learning. In production, you would use paid services like AbuseIPDB, VirusTotal, or Shodan that provide richer threat data and higher rate limits. Always store API keys in environment variables, never in source code.')

    db.add_table(
    ['requests Method', 'Purpose', 'Example'],
    [
    ['requests.get(url)', 'HTTP GET request', 'Fetch API data'],
    ['response.json()', 'Parse JSON response', 'Convert API response to dict'],
    ['response.raise_for_status()', 'Raise on HTTP errors', 'Error handling for 4xx/5xx'],
    ['requests.post(url, json=data)', 'HTTP POST with JSON body', 'Submit data to an API'],
    ['requests.get(url, headers=h)', 'Custom headers', 'Pass API keys in headers'],
    ],
    )

    db.summary_list([
    'Used the requests library to query a free IP geolocation API',
    'Enriched log analysis data with geographic and ISP information',
    'Generated both JSON and CSV output formats for flexibility',
    'Implemented rate limiting with time.sleep() to respect API limits',
    ])

    # ═══════════════════════════════════════════════════════════════════════
    # SECTION 7 — PowerShell: Cmdlets, Pipeline, and Remoting
    # ═══════════════════════════════════════════════════════════════════════
    db.h1('7. PowerShell Scripting — Windows Security Auditing')

    db.para(
    'PowerShell is essential for security operations in Windows and hybrid environments. '
    'It provides deep integration with Windows APIs, Active Directory, and event logs. '
    'In this section you will write PowerShell scripts that run on both Windows and Linux (via pwsh).'
    )

    db.h2('Step 1 — Create the System Audit Script')
    db.code_block([
    'cat > ~/security-toolkit/powershell/system_audit.ps1 << \'PS1EOF\'',
    '# ============================================================',
    '# system_audit.ps1 — Cross-platform system security audit',
    '# CyberNova Solutions — Security Automation Toolkit',
    '# ============================================================',
    '',
    '$ReportDir = Join-Path $HOME "security-toolkit/reports"',
    '$Timestamp = Get-Date -Format "yyyyMMdd_HHmmss"',
    '$ReportPath = Join-Path $ReportDir "ps_audit_${Timestamp}.json"',
    '',
    '# ── Gather System Info (cross-platform) ──',
    'Write-Host "`n=== CyberNova PowerShell System Audit ===" -ForegroundColor Cyan',
    '',
    '$SystemInfo = @{',
    '    Hostname     = $env:COMPUTERNAME ?? (hostname)',
    '    OS           = if ($IsWindows) { (Get-CimInstance Win32_OperatingSystem).Caption } ',
    '                   else { (uname -o) + " " + (uname -r) }',
    '    PowerShell   = $PSVersionTable.PSVersion.ToString()',
    '    ScanTime     = (Get-Date).ToString("o")',
    '    Platform     = if ($IsWindows) { "Windows" } elseif ($IsLinux) { "Linux" } else { "macOS" }',
    '}',
    '',
    'Write-Host "  Hostname: $($SystemInfo.Hostname)"',
    'Write-Host "  OS:       $($SystemInfo.OS)"',
    'Write-Host "  Platform: $($SystemInfo.Platform)"',
    'Write-Host ""',
    '',
    '# ── Check Running Services ──',
    'Write-Host "--- Checking Services ---" -ForegroundColor Yellow',
    '',
    '$Services = if ($IsWindows) {',
    '    Get-Service | Where-Object { $_.Status -eq "Running" } |',
    '        Select-Object Name, DisplayName, Status |',
    '        ForEach-Object { @{ Name = $_.Name; Display = $_.DisplayName; Status = $_.Status.ToString() } }',
    '} else {',
    '    # On Linux, parse systemctl output',
    '    $raw = systemctl list-units --type=service --state=running --no-pager --no-legend 2>/dev/null',
    '    if ($raw) {',
    '        $raw | ForEach-Object {',
    '            $parts = $_ -split "\\s+", 5',
    '            @{ Name = $parts[0]; Display = $parts[4]; Status = "Running" }',
    '        }',
    '    } else { @() }',
    '}',
    '',
    'Write-Host "  Running services: $($Services.Count)"',
    '',
    '# ── Check Open Ports ──',
    'Write-Host "--- Checking Open Ports ---" -ForegroundColor Yellow',
    '',
    '$Ports = if ($IsWindows) {',
    '    Get-NetTCPConnection -State Listen |',
    '        Select-Object LocalAddress, LocalPort, OwningProcess |',
    '        ForEach-Object {',
    '            $proc = Get-Process -Id $_.OwningProcess -ErrorAction SilentlyContinue',
    '            @{ Address = $_.LocalAddress; Port = $_.LocalPort; Process = $proc.ProcessName ?? "Unknown" }',
    '        }',
    '} else {',
    '    $raw = ss -tlnp 2>/dev/null',
    '    if ($raw) {',
    '        $raw | Select-Object -Skip 1 | ForEach-Object {',
    '            if ($_ -match ":(\d+)\s") {',
    '                @{ Port = [int]$Matches[1]; Address = "0.0.0.0"; Process = "N/A" }',
    '            }',
    '        } | Sort-Object { $_.Port } -Unique',
    '    } else { @() }',
    '}',
    '',
    'Write-Host "  Listening ports: $($Ports.Count)"',
    '',
    '# ── Check Users ──',
    'Write-Host "--- Checking User Accounts ---" -ForegroundColor Yellow',
    '',
    '$Users = if ($IsWindows) {',
    '    Get-LocalUser | Select-Object Name, Enabled, LastLogon |',
    '        ForEach-Object { @{ Name = $_.Name; Enabled = $_.Enabled; LastLogon = $_.LastLogon?.ToString("o") ?? "Never" } }',
    '} else {',
    '    Get-Content /etc/passwd | ForEach-Object {',
    '        $fields = $_ -split ":"',
    '        $uid = [int]$fields[2]',
    '        if ($uid -ge 1000 -or $uid -eq 0) {',
    '            @{ Name = $fields[0]; UID = $uid; Shell = $fields[6]; Home = $fields[5] }',
    '        }',
    '    } | Where-Object { $_ -ne $null }',
    '}',
    '',
    'Write-Host "  User accounts: $($Users.Count)"',
    '',
    '# ── Build and Save Report ──',
    '$Report = @{',
    '    SystemInfo = $SystemInfo',
    '    Services   = @($Services | Select-Object -First 20)',
    '    OpenPorts  = @($Ports | Select-Object -First 30)',
    '    Users      = @($Users)',
    '}',
    '',
    '$Report | ConvertTo-Json -Depth 5 | Set-Content $ReportPath',
    '',
    'Write-Host "`n  Report saved to: $ReportPath" -ForegroundColor Green',
    'Write-Host ""',
    'PS1EOF',
    ])

    db.h2('Step 2 — Run the PowerShell Audit')
    db.code_block([
    'pwsh ~/security-toolkit/powershell/system_audit.ps1',
    ])

    db.h2('Step 3 — Create a Pipeline-Based Event Log Analyzer')
    db.para('This script demonstrates PowerShell pipeline chaining and object manipulation:')
    db.code_block([
    'cat > ~/security-toolkit/powershell/analyze_events.ps1 << \'PS1EOF\'',
    '# ============================================================',
    '# analyze_events.ps1 — Analyze security events using pipelines',
    '# Demonstrates: cmdlets, pipeline, Where-Object, Group-Object,',
    '#               Select-Object, Sort-Object, Export-Csv',
    '# ============================================================',
    '',
    '$ReportDir = Join-Path $HOME "security-toolkit/reports"',
    '',
    'Write-Host "`n=== PowerShell Pipeline Event Analysis ===" -ForegroundColor Cyan',
    '',
    'if ($IsWindows) {',
    '    # ── Windows: Analyze Security Event Log ──',
    '    Write-Host "  Analyzing Windows Security Event Log..." -ForegroundColor Yellow',
    '',
    '    # Pipeline: Get events -> Filter -> Group -> Sort -> Export',
    '    $Events = Get-WinEvent -LogName "Security" -MaxEvents 1000 -ErrorAction SilentlyContinue |',
    '        Where-Object { $_.Id -in @(4624, 4625, 4634, 4672) } |  # Logon events',
    '        Group-Object Id |',
    '        Select-Object @{N="EventID";E={$_.Name}},',
    '                      @{N="Count";E={$_.Count}},',
    '                      @{N="Description";E={',
    '                          switch ($_.Name) {',
    '                              "4624" { "Successful Logon" }',
    '                              "4625" { "Failed Logon" }',
    '                              "4634" { "Logoff" }',
    '                              "4672" { "Special Privileges Assigned" }',
    '                              default { "Other" }',
    '                          }',
    '                      }} |',
    '        Sort-Object Count -Descending',
    '',
    '    $Events | Format-Table -AutoSize',
    '',
    '    # Export to CSV using pipeline',
    '    $CsvPath = Join-Path $ReportDir "windows_events.csv"',
    '    $Events | Export-Csv -Path $CsvPath -NoTypeInformation',
    '    Write-Host "  Exported to: $CsvPath" -ForegroundColor Green',
    '',
    '} else {',
    '    # ── Linux: Analyze auth.log with PowerShell pipelines ──',
    '    Write-Host "  Analyzing auth.log with PowerShell pipelines..." -ForegroundColor Yellow',
    '',
    '    $LogPath = Join-Path $HOME "security-toolkit/logs/sample_auth.log"',
    '    ',
    '    # Pipeline: Read file -> Parse -> Group -> Sort -> Format',
    '    $LogEntries = Get-Content $LogPath |',
    '        ForEach-Object {',
    '            if ($_ -match "(Failed|Accepted)\s+\w+\s+for\s+(?:invalid user\s+)?(\S+)\s+from\s+(\S+)") {',
    '                [PSCustomObject]@{',
    '                    Action  = $Matches[1]',
    '                    User    = $Matches[2]',
    '                    IP      = $Matches[3]',
    '                    RawLine = $_',
    '                }',
    '            }',
    '        } | Where-Object { $_ -ne $null }',
    '',
    '    Write-Host "`n  --- Events by Action ---"',
    '    $LogEntries | Group-Object Action |',
    '        Select-Object Name, Count |',
    '        Format-Table -AutoSize',
    '',
    '    Write-Host "  --- Failed Logins by IP ---"',
    '    $LogEntries | Where-Object { $_.Action -eq "Failed" } |',
    '        Group-Object IP |',
    '        Select-Object @{N="IP";E={$_.Name}}, Count |',
    '        Sort-Object Count -Descending |',
    '        Format-Table -AutoSize',
    '',
    '    # Export to CSV',
    '    $CsvPath = Join-Path $ReportDir "linux_auth_events.csv"',
    '    $LogEntries | Export-Csv -Path $CsvPath -NoTypeInformation',
    '    Write-Host "  Exported to: $CsvPath" -ForegroundColor Green',
    '}',
    '',
    'Write-Host ""',
    'PS1EOF',
    ])

    db.h2('Step 4 — Run the Event Analyzer')
    db.code_block([
    'pwsh ~/security-toolkit/powershell/analyze_events.ps1',
    ])

    db.h2('Step 5 — PowerShell Concepts Reference')
    db.add_table(
    ['Concept', 'Cmdlet / Syntax', 'Purpose'],
    [
    ['Pipeline', 'cmd1 | cmd2 | cmd3', 'Chain commands, passing objects between them'],
    ['Filtering', 'Where-Object { $_.Prop -eq "val" }', 'Filter objects in the pipeline'],
    ['Grouping', 'Group-Object PropertyName', 'Aggregate objects by a property'],
    ['Sorting', 'Sort-Object Prop -Descending', 'Order results by a property'],
    ['Selection', 'Select-Object Name, Count', 'Choose specific properties to output'],
    ['Calculated props', '@{N="Label";E={ expr }}', 'Create custom properties in Select-Object'],
    ['Export CSV', 'Export-Csv -Path file.csv', 'Write objects to CSV file'],
    ['ConvertTo-Json', 'obj | ConvertTo-Json -Depth 5', 'Serialize objects to JSON'],
    ['Platform check', '$IsWindows / $IsLinux', 'Write cross-platform scripts'],
    ],
    )

    db.note('\U0001f4cc', 'PowerShell passes objects through the pipeline, not text. This is fundamentally different from Bash. Where Bash pipes text and uses grep/awk/sed to parse it, PowerShell pipes .NET objects with typed properties you can directly access with $_.PropertyName.')

    db.summary_list([
    'Created a cross-platform system audit script that runs on both Windows and Linux',
    'Used PowerShell pipelines to chain cmdlets for event log analysis',
    'Demonstrated Where-Object, Group-Object, Sort-Object, and Select-Object',
    'Exported structured data to JSON and CSV formats',
    'Understood the key difference: PowerShell pipes objects, Bash pipes text',
    ])

    # ═══════════════════════════════════════════════════════════════════════
    # SECTION 8 — Integrated Report Generator
    # ═══════════════════════════════════════════════════════════════════════
    db.h1('8. Integrated Security Report Generator')

    db.para(
    'Now tie everything together by building a master script that runs all your tools '
    'and produces a consolidated security report. This demonstrates how security teams '
    'chain scripts together in real operations.'
    )

    db.h2('Step 1 — Create the Master Orchestration Script')
    db.code_block([
    'cat > ~/security-toolkit/bash/run_all_checks.sh << \'BASHEOF\'',
    '#!/usr/bin/env bash',
    '# ============================================================',
    '# run_all_checks.sh — Orchestrate all security checks',
    '# ============================================================',
    '',
    'set -euo pipefail',
    '',
    'TOOLKIT_DIR="$HOME/security-toolkit"',
    'VENV="$TOOLKIT_DIR/venv/bin/activate"',
    '',
    'echo ""',
    'echo "======================================================="',
    'echo "  CyberNova Security Automation Toolkit"',
    'echo "  Full Security Scan — $(date)"',
    'echo "======================================================="',
    'echo ""',
    '',
    '# Activate Python venv',
    'if [[ -f "$VENV" ]]; then',
    '    source "$VENV"',
    'fi',
    '',
    '# Step 1: User Audit (Bash)',
    'echo "[1/5] Running user audit..."',
    'sudo bash "$TOOLKIT_DIR/bash/user_audit.sh"',
    'echo ""',
    '',
    '# Step 2: Log Monitoring (Bash)',
    'echo "[2/5] Running log monitor..."',
    'bash "$TOOLKIT_DIR/bash/log_monitor.sh"',
    'echo ""',
    '',
    '# Step 3: Log Parser (Python)',
    'echo "[3/5] Running Python log parser..."',
    'python3 "$TOOLKIT_DIR/python/log_parser.py"',
    'echo ""',
    '',
    '# Step 4: Compliance Check (Python)',
    'echo "[4/5] Running compliance checker..."',
    'sudo python3 "$TOOLKIT_DIR/python/compliance_checker.py"',
    'echo ""',
    '',
    '# Step 5: PowerShell Audit',
    'echo "[5/5] Running PowerShell system audit..."',
    'if command -v pwsh &>/dev/null; then',
    '    pwsh "$TOOLKIT_DIR/powershell/system_audit.ps1"',
    'else',
    '    echo "  [SKIP] PowerShell not installed — skipping"',
    'fi',
    '',
    'echo ""',
    'echo "======================================================="',
    'echo "  All checks complete. Reports saved to:"',
    'echo "  $TOOLKIT_DIR/reports/"',
    'echo "======================================================="',
    'echo ""',
    'ls -la "$TOOLKIT_DIR/reports/"',
    'BASHEOF',
    '',
    'chmod +x ~/security-toolkit/bash/run_all_checks.sh',
    ])

    db.h2('Step 2 — Run the Full Security Scan')
    db.code_block([
    'sudo bash ~/security-toolkit/bash/run_all_checks.sh',
    ])

    db.h2('Step 3 — Review All Generated Reports')
    db.code_block([
    'ls -la ~/security-toolkit/reports/',
    'echo ""',
    'echo "=== JSON Report Files ==="',
    'for f in ~/security-toolkit/reports/*.json; do',
    '    echo ""',
    '    echo "--- $(basename $f) ---"',
    '    python3 -m json.tool "$f" | head -20',
    'done',
    ])

    db.summary_list([
    'Created a master orchestration script that chains all tools together',
    'Demonstrated how Bash, Python, and PowerShell scripts work together in a pipeline',
    'Produced a consolidated set of reports from a single command',
    'Mirrored real-world security operations workflows',
    ])

    # ═══════════════════════════════════════════════════════════════════════
    # SECTION 9 — Verification & Testing
    # ═══════════════════════════════════════════════════════════════════════
    db.h1('9. Verification & Testing')

    db.para('Run the following commands to verify your entire toolkit is working correctly.')

    db.h2('Step 1 — Verify All Scripts Exist and Are Executable')
    db.code_block([
    'echo "=== Bash Scripts ==="',
    'ls -la ~/security-toolkit/bash/',
    'echo ""',
    'echo "=== Python Scripts ==="',
    'ls -la ~/security-toolkit/python/',
    'echo ""',
    'echo "=== PowerShell Scripts ==="',
    'ls -la ~/security-toolkit/powershell/',
    ])

    db.h2('Step 2 — Verify Reports Were Generated')
    db.code_block([
    'echo "=== Generated Reports ==="',
    'ls -la ~/security-toolkit/reports/',
    'echo ""',
    'echo "Expected files:"',
    'echo "  - user_audit_*.txt         (Bash user audit)"',
    'echo "  - alerts_*.txt             (Bash log monitor)"',
    'echo "  - log_analysis.json        (Python log parser)"',
    'echo "  - compliance_report.json   (Python compliance checker)"',
    'echo "  - threat_intel_report.json (Python API lookup)"',
    'echo "  - threat_intel_report.csv  (Python CSV export)"',
    'echo "  - ps_audit_*.json          (PowerShell system audit)"',
    'echo "  - linux_auth_events.csv    (PowerShell event analysis)"',
    ])

    db.h2('Step 3 — Verify Cron Job')
    db.code_block([
    'crontab -l | grep security-toolkit',
    ])

    db.h2('Step 4 — Validate JSON Reports')
    db.code_block([
    '# Python one-liner to validate all JSON files',
    'python3 -c "',
    'import json, glob, sys',
    'files = glob.glob(str(__import__(\"pathlib\").Path.home() / \"security-toolkit/reports/*.json\"))',
    'for f in files:',
    '    try:',
    '        json.load(open(f))',
    '        print(f\"  [OK] {f}\")',
    '    except Exception as e:',
    '        print(f\"  [FAIL] {f}: {e}\")',
    '        sys.exit(1)',
    'print(f\"\\n  All {len(files)} JSON reports are valid.\")',
    '"',
    ])

    db.summary_list([
    'Verified all 7 scripts exist across Bash, Python, and PowerShell',
    'Confirmed 8+ report files were generated in the reports/ directory',
    'Validated all JSON reports parse correctly',
    'Confirmed cron job is scheduled for automated monitoring',
    ])

    # ═══════════════════════════════════════════════════════════════════════
    # CLEANUP
    # ═══════════════════════════════════════════════════════════════════════
    db.h1('Cleanup')

    db.para('This project runs entirely on your local VM with no cloud resources. To clean up:')

    db.h2('Remove the Cron Job')
    db.code_block([
    '# Edit crontab and remove the security-toolkit line',
    'crontab -e',
    '',
    '# Or remove all cron jobs (use with caution)',
    '# crontab -r',
    ])

    db.h2('Remove the Project Directory (Optional)')
    db.code_block([
    '# Only if you want to start fresh',
    'rm -rf ~/security-toolkit',
    ])

    db.note('\U0001f4a1', 'Keep the toolkit! These scripts form the foundation of a real security automation library. You will build on them in later modules when adding network scanning, vulnerability assessment, and incident response capabilities.')

    # ═══════════════════════════════════════════════════════════════════════
    # BEST PRACTICE NOTES
    # ═══════════════════════════════════════════════════════════════════════
    db.h1('Best Practice Notes')

    db.h2('Choosing the Right Scripting Language')
    db.add_table(
    ['Task', 'Best Language', 'Why'],
    [
    ['Quick file/log parsing', 'Bash', 'Native to Linux, fast for text processing with grep/awk/sed'],
    ['Cron automation', 'Bash', 'Direct shell integration, no interpreter overhead'],
    ['API integration', 'Python', 'requests library, JSON handling, error management'],
    ['Complex data processing', 'Python', 'Rich data structures, libraries, type safety'],
    ['Report generation', 'Python', 'csv, json, yaml modules for structured output'],
    ['Windows administration', 'PowerShell', 'Native Windows API access, AD integration'],
    ['Hybrid environments', 'PowerShell', 'Cross-platform with pwsh, consistent object model'],
    ['One-off system checks', 'Bash', 'Fastest to write, no dependencies needed'],
    ],
    )

    db.h2('Security Scripting Best Practices')
    db.numbered('Always use strict mode: set -euo pipefail (Bash), Set-StrictMode (PowerShell)')
    db.numbered('Never hardcode credentials — use environment variables or secret managers')
    db.numbered('Validate and sanitize all inputs, especially when building shell commands')
    db.numbered('Use subprocess.run() with shell=False when possible to prevent command injection')
    db.numbered('Add timeouts to all network requests and subprocess calls')
    db.numbered('Log script actions for audit trails — who ran what, when, and what changed')
    db.numbered('Use version control (git) for all scripts from day one')
    db.numbered('Test scripts in a safe environment before running on production systems')

    # ═══════════════════════════════════════════════════════════════════════
    # PROJECT COMPLETE
    # ═══════════════════════════════════════════════════════════════════════
    db.h1('Project Complete')

    db.para(
    'Congratulations! You have built the CyberNova Security Automation Toolkit — a collection '
    'of scripts across three languages that automate real security operations tasks.'
    )

    db.para('In this project you learned:')
    db.bullet('Bash: Variables, loops, conditionals, functions, file manipulation, grep/awk parsing, and cron scheduling')
    db.bullet('Python: File I/O, regex, subprocess, JSON/YAML parsing, the requests library, and structured report generation')
    db.bullet('PowerShell: Cmdlets, pipeline chaining, object manipulation, cross-platform scripting, and CSV/JSON export')
    db.bullet('Integration: How to orchestrate multi-language toolkits for security operations')

    db.para('')
    db.para('Key deliverables:')
    db.bullet('user_audit.sh — Automated user account security auditing')
    db.bullet('log_monitor.sh — SSH brute-force detection with cron scheduling')
    db.bullet('log_parser.py — Structured log analysis with JSON output')
    db.bullet('compliance_checker.py — YAML-driven security compliance verification')
    db.bullet('threat_intel.py — API-driven IP reputation enrichment')
    db.bullet('system_audit.ps1 — Cross-platform system security audit')
    db.bullet('analyze_events.ps1 — Pipeline-based event log analysis')
    db.bullet('run_all_checks.sh — Master orchestration script')

    db.para('')
    db.note('\U0001f512', 'Next module: Module 2.1 — Networking Fundamentals. You will use these scripting skills to build network scanning and monitoring tools.')

    # ═══════════════════════════════════════════════════════════════════════
    # SAVE
    # ═══════════════════════════════════════════════════════════════════════


    # Save
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    db.save(
        os.path.join(base, 'docx', '1.3_Scripting-Languages-Project.docx'),
        os.path.join(base, 'markdown', '1.3_Scripting-Languages-Project.md'),
    )


if __name__ == '__main__':
    generate()
