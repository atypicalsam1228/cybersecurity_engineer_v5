"""
Generates Module 3.1 — STIG Fundamentals & STIG Viewer
Cybersecurity Engineer & Architect Training Protocol
"""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from docx_helper import DocumentBuilder


def generate():
    db = DocumentBuilder()

    db.add_title('STIG Fundamentals & STIG Viewer')
    db.para('Module 3.1 \u2014 Cybersecurity Engineer & Architect Training Protocol | Phase 3: STIG Implementation')
    db.add_empty()

    # ── Project Overview ─────────────────────────────────────────────────
    db.h1('Project Overview')

    db.h2('Scenario')
    db.para(
    'You have just been hired as the new Information System Security Manager (ISSM) at IronShield Defense, '
    'a DoD contractor specializing in classified weapons systems integration. The previous ISSM left '
    'abruptly, and you discover that STIG compliance tooling was never properly set up. The authorizing '
    'official (AO) has given IronShield 30 days to demonstrate STIG compliance for all systems in the '
    'authorization boundary, or the Interim Authority to Operate (IATO) will not be renewed. Your first '
    'task is to install and configure the STIG tooling ecosystem, download the current STIG library, '
    'create your first checklist, run an automated scan against a fresh Ubuntu VM, interpret the results, '
    'and reconcile automated findings with manual verification. This project establishes the foundation '
    'for all subsequent STIG work in Phase 3.'
    )

    db.h2('Our Solution')
    db.para(
    'You will install DISA STIG Viewer (the Java-based checklist tool), download and install SCAP '
    'Compliance Checker (SCC) for automated scanning, obtain the current STIG library from DISA, and '
    'systematically work through the STIG compliance workflow. You will create a blank checklist for '
    'Ubuntu, run your first automated SCAP scan, import the results into STIG Viewer, and then manually '
    'verify a subset of findings to understand the difference between automated and manual checks. By '
    'the end, you will have a working STIG compliance pipeline and a completed checklist ready for '
    'review by the AO.'
    )

    db.h2('About the Project')
    db.bullet('Environment: Ubuntu 22.04 LTS VM (target system), Windows or Linux host (STIG Viewer)')
    db.bullet('Tools: DISA STIG Viewer 2.x, SCAP Compliance Checker (SCC) 5.x, OpenSCAP, STIG Library')
    db.bullet('Difficulty: Beginner-Intermediate')
    db.bullet('Focus: STIG fundamentals, checklist creation, automated scanning, finding interpretation')
    db.bullet('Prerequisites: Module 1.1 (Linux Admin), Module 1.2 (Linux Hardening)')

    db.h2('Steps To Be Performed')
    db.numbered('Download and install DISA STIG Viewer on the management workstation')
    db.numbered('Download and install SCAP Compliance Checker (SCC) on the target Ubuntu VM')
    db.numbered('Download the current STIG Library from DISA Cyber Exchange')
    db.numbered('Explore STIG structure: understanding Vulnerability IDs, Group IDs, Rule IDs, and severity categories')
    db.numbered('Create a blank checklist for Canonical Ubuntu 22.04 LTS in STIG Viewer')
    db.numbered('Run the first automated SCAP scan against the Ubuntu VM using SCC')
    db.numbered('Import SCC results into STIG Viewer and analyze findings')
    db.numbered('Interpret CAT I, CAT II, and CAT III findings and understand risk prioritization')
    db.numbered('Manually verify a subset of automated findings to understand reconciliation')
    db.numbered('Generate a findings report and document the compliance posture')

    db.h2('Tools & Technologies Used')
    db.add_table(
    ['Tool / Technology', 'Purpose'],
    [
    ['DISA STIG Viewer 2.x', 'Java-based checklist creation and management tool'],
    ['SCAP Compliance Checker (SCC) 5.x', 'DISA-provided automated SCAP scanner'],
    ['OpenSCAP (oscap)', 'Open-source SCAP scanner and remediation engine'],
    ['STIG Library (quarterly release)', 'Collection of all current STIGs from DISA'],
    ['XCCDF / OVAL', 'SCAP data formats for checklists and vulnerability definitions'],
    ['Ubuntu 22.04 LTS', 'Target system for STIG compliance scanning'],
    ['Java Runtime Environment', 'Required dependency for STIG Viewer'],
    ],
    )

    db.h2('Estimated Time & Cost')
    db.add_table(
    ['Item', 'Detail'],
    [
    ['Estimated Time', '3 hours'],
    ['Compute Cost', 'Free (local VM)'],
    ['Cloud Services', 'None required'],
    ['Software', 'All free (DISA-provided or open-source)'],
    ['DISA Cyber Exchange', 'Requires CAC or public access account'],
    ],
    )

    db.h2('STIG Compliance Workflow Architecture')
    db.code_block([
    '+------------------------------------------------------------------------+',
    '|              IronShield Defense \u2014 STIG Compliance Pipeline              |',
    '+------------------------------------------------------------------------+',
    '|                                                                        |',
    '|  [DISA Cyber Exchange]                                                 |',
    '|       |                                                                |',
    '|       v                                                                |',
    '|  +------------------+    +------------------+    +-----------------+   |',
    '|  | STIG Library     | -> | STIG Viewer      | -> | Blank Checklist |   |',
    '|  | (ZIP download)   |    | (Import STIGs)   |    | (.ckl file)    |   |',
    '|  +------------------+    +------------------+    +-----------------+   |',
    '|                                                         |              |',
    '|  +------------------+    +------------------+           |              |',
    '|  | Target System    | -> | SCC / OpenSCAP   | ----------+              |',
    '|  | (Ubuntu 22.04)   |    | (Automated Scan) |           |              |',
    '|  +------------------+    +------------------+           v              |',
    '|                               |               +-----------------+     |',
    '|                               +-------------> | Populated CKL   |     |',
    '|                                               | (findings)      |     |',
    '|                                               +-----------------+     |',
    '|                                                         |              |',
    '|                               +-------------------------+              |',
    '|                               v                                        |',
    '|                     +------------------+    +-----------------+        |',
    '|                     | Manual Review    | -> | Completed CKL   |        |',
    '|                     | (reconcile)      |    | (for AO review) |        |',
    '|                     +------------------+    +-----------------+        |',
    '|                                                                        |',
    '+------------------------------------------------------------------------+',
    ])

    db.h2('Portfolio & Git Repository')
    db.para(
    'Create a project directory to store all STIG artifacts. In a real environment, STIG checklists '
    'and scan results are controlled documents that must be stored in an access-controlled repository. '
    'For this lab, a Git repository simulates that controlled storage.'
    )
    db.code_block([
    'mkdir -p ~/ironshield-stig/{checklists,scan-results,reports,scripts,stig-library}',
    'cd ~/ironshield-stig',
    'git init',
    'echo "# IronShield Defense - STIG Compliance" > README.md',
    'echo "ISSM: $(whoami)" >> README.md',
    'echo "Date Initialized: $(date +%Y-%m-%d)" >> README.md',
    'git add README.md && git commit -m "Initialize STIG compliance repository"',
    ])

    db.h2('Final Result')
    db.para(
    'By the end of this project you will have a fully operational STIG compliance toolchain: STIG Viewer '
    'for checklist management, SCC for automated scanning, and a documented workflow for interpreting '
    'and reconciling findings. You will produce a completed STIG checklist for Ubuntu 22.04 with '
    'automated and manual findings, understand CAT I/II/III severity classifications, and have a '
    'findings report suitable for AO review.'
    )

    # =====================================================================
    # SECTION 1 — Understanding STIG Fundamentals
    # =====================================================================
    db.h1('1. Understanding STIG Fundamentals')

    db.para(
    'Before touching any tools, you need to understand what a STIG actually is. A Security Technical '
    'Implementation Guide (STIG) is a configuration standard developed by the Defense Information '
    'Systems Agency (DISA) that provides prescriptive guidance for hardening information systems. '
    'STIGs are mandatory for all DoD information systems and are increasingly adopted by federal '
    'civilian agencies and defense contractors.'
    )

    db.h2('Step 1 \u2014 STIG Terminology')
    db.para('Every STIG uses a consistent structure. Understanding this terminology is essential:')

    db.add_table(
    ['Term', 'Description', 'Example'],
    [
    ['STIG', 'Security Technical Implementation Guide for a specific technology', 'Canonical Ubuntu 22.04 LTS STIG'],
    ['Vulnerability ID (V-ID)', 'Unique identifier for each STIG check', 'V-238196'],
    ['Group ID (Gid)', 'Grouping identifier, same as V-ID for most STIGs', 'V-238196'],
    ['Rule ID (Rid)', 'Specific rule version within a vulnerability', 'SV-238196r858527_rule'],
    ['STIG ID', 'Short identifier used in checklists', 'UBTU-22-010001'],
    ['CAT I (High)', 'Vulnerability allowing direct system compromise', 'No root SSH login allowed'],
    ['CAT II (Medium)', 'Vulnerability degrading security posture', 'Password minimum length < 15'],
    ['CAT III (Low)', 'Vulnerability creating minor security weakness', 'Missing warning banner'],
    ['CCI', 'Control Correlation Identifier \u2014 links STIG to NIST 800-53', 'CCI-000366 maps to CM-6'],
    ['Fix Text', 'Step-by-step remediation instructions', 'Edit /etc/ssh/sshd_config...'],
    ['Check Text', 'Verification procedure to determine compliance', 'Run: grep PermitRootLogin...'],
    ],
    )

    db.note('\U0001f4cc', 'The CCI is the critical link between STIGs and NIST 800-53 controls. When you satisfy a STIG check, you are providing evidence for the corresponding NIST control. This is how STIGs feed directly into the RMF process.')

    db.h2('Step 2 \u2014 STIG Severity Categories Explained')
    db.para(
    'DISA classifies each STIG finding into one of three severity categories. Understanding these '
    'categories is critical because they determine remediation priority and can affect your ATO decision.'
    )

    db.add_table(
    ['Category', 'Severity', 'CVSS Equivalent', 'Impact', 'Remediation Timeline'],
    [
    ['CAT I', 'High', 'CVSS 7.0-10.0', 'Direct compromise, data exfiltration, DoS', 'Immediate (before ATO)'],
    ['CAT II', 'Medium', 'CVSS 4.0-6.9', 'Degrades security posture significantly', 'Within 90 days'],
    ['CAT III', 'Low', 'CVSS 0.1-3.9', 'Minor weakness, defense in depth gap', 'Within 180 days or accept risk'],
    ],
    )

    db.incident_ref('In 2020, DISA published Emergency STIG updates for the SolarWinds Orion compromise. CAT I findings were added requiring immediate verification that SolarWinds binaries had not been tampered with. Organizations that maintained current STIG compliance detected anomalies faster.')

    db.h2('Step 3 \u2014 STIG Status Values')
    db.para('Each STIG check in a checklist has one of four status values:')

    db.add_table(
    ['Status', 'Meaning', 'Action Required'],
    [
    ['Not Reviewed', 'Check has not been evaluated yet', 'Must be assessed'],
    ['Not a Finding', 'System is compliant with this check', 'Document evidence'],
    ['Open', 'System is non-compliant (finding exists)', 'Remediate or document risk acceptance'],
    ['Not Applicable', 'Check does not apply to this system', 'Document justification'],
    ],
    )

    db.note('\U0001f4cc', 'Never mark a finding as "Not Applicable" without a documented justification. AOs and validators will reject checklists with unexplained N/A entries. A legitimate N/A example: a check for wireless interfaces on a system with no wireless hardware.')

    db.action_box('Review the STIG terminology table above. Write down the definitions of V-ID, Rule ID, STIG ID, CCI, and the three CAT levels from memory before proceeding.')

    db.checkpoint('You can explain the difference between a V-ID, Rule ID, and STIG ID, and you understand the three severity categories.')

    db.summary_list([
    'Learned STIG terminology: V-ID, Gid, Rid, STIG ID, CCI, Fix Text, Check Text',
    'Understood the three severity categories (CAT I, II, III) and their remediation timelines',
    'Learned the four status values for STIG checks',
    'Understood the CCI linkage between STIGs and NIST 800-53 controls',
    ])

    # =====================================================================
    # SECTION 2 — Install STIG Viewer
    # =====================================================================
    db.h1('2. Download and Install STIG Viewer')

    db.para(
    'STIG Viewer is the official DISA tool for creating, viewing, and managing STIG checklists (.ckl files). '
    'It is a Java-based desktop application that runs on Windows, macOS, and Linux. You will use it '
    'to create blank checklists, import automated scan results, and manage the manual review process.'
    )

    db.h2('Step 1 \u2014 Download STIG Viewer from DISA Cyber Exchange')
    db.para('Navigate to the DISA Cyber Exchange and download STIG Viewer:')
    db.code_block([
    '# STIG Viewer is available at:',
    '# https://public.cyber.mil/stigs/srg-stig-tools/',
    '#',
    '# Download: STIG Viewer 2.x (latest version)',
    '# File: U_STIGViewer_2-x.zip (approximately 50 MB)',
    '#',
    '# Note: Public access does not require a CAC. Click "STIG Viewer 2.x"',
    '# under the STIG Tools section.',
    '',
    '# Create a tools directory',
    'mkdir -p ~/ironshield-stig/tools',
    'cd ~/ironshield-stig/tools',
    '',
    '# After downloading, unzip STIG Viewer',
    'unzip ~/Downloads/U_STIGViewer_2-*.zip -d ~/ironshield-stig/tools/stig-viewer/',
    ])

    db.expected_output([
    'Archive:  U_STIGViewer_2-18.zip',
    '  inflating: stig-viewer/STIGViewer-2.18.jar',
    '  inflating: stig-viewer/STIGViewer.sh',
    '  inflating: stig-viewer/STIGViewer.bat',
    '  inflating: stig-viewer/README.txt',
    ])

    db.h2('Step 2 \u2014 Install Java Runtime (if not already installed)')
    db.code_block([
    '# Check if Java is installed',
    'java -version',
    '',
    '# If Java is not installed, install OpenJDK:',
    'sudo apt update',
    'sudo apt install -y openjdk-17-jre',
    '',
    '# Verify installation',
    'java -version',
    ])

    db.expected_output([
    'openjdk version "17.0.10" 2024-01-16',
    'OpenJDK Runtime Environment (build 17.0.10+7-Ubuntu-122.04.1)',
    'OpenJDK 64-Bit Server VM (build 17.0.10+7-Ubuntu-122.04.1, mixed mode, sharing)',
    ])

    db.h2('Step 3 \u2014 Launch STIG Viewer')
    db.code_block([
    '# Launch STIG Viewer',
    'cd ~/ironshield-stig/tools/stig-viewer',
    'java -jar STIGViewer-2.18.jar &',
    '',
    '# Or on Windows:',
    '# Double-click STIGViewer.bat',
    '',
    '# Or use the shell script on Linux:',
    '# chmod +x STIGViewer.sh && ./STIGViewer.sh',
    ])

    db.note('\U0001f4cc', 'STIG Viewer requires at least 512 MB of RAM. For large checklists or multiple STIGs loaded simultaneously, allocate more memory: java -Xmx2g -jar STIGViewer-2.18.jar')

    db.production_note('In production environments, STIG Viewer is typically installed on ISSM/ISSO workstations that are themselves STIG-compliant. The tool itself does not require administrative privileges to run, but the checklists it produces are controlled documents under the system security plan.')

    db.checkpoint('STIG Viewer is installed and launches successfully. You see the main STIG Viewer window with an empty workspace.')

    db.summary_list([
    'Downloaded STIG Viewer from DISA Cyber Exchange (public access)',
    'Installed Java Runtime Environment as a prerequisite',
    'Launched STIG Viewer and verified it opens correctly',
    ])

    # =====================================================================
    # SECTION 3 — Download STIG Library and SCC
    # =====================================================================
    db.h1('3. Download STIG Library and Install SCC')

    db.para(
    'The STIG Library is a quarterly release containing all current STIGs in XCCDF format. SCAP '
    'Compliance Checker (SCC) is the DISA-provided automated scanner that evaluates systems against '
    'STIG benchmarks. Together, these tools form the automated scanning component of your compliance pipeline.'
    )

    db.h2('Step 1 \u2014 Download the STIG Library')
    db.code_block([
    '# STIG Library is available at:',
    '# https://public.cyber.mil/stigs/compilations/',
    '#',
    '# Download: U_SRG-STIG_Library_YYYY_MM.zip',
    '# Size: approximately 500 MB (contains ALL current STIGs)',
    '',
    'cd ~/ironshield-stig/stig-library',
    '',
    '# After downloading, extract the library',
    'unzip ~/Downloads/U_SRG-STIG_Library_*.zip -d ~/ironshield-stig/stig-library/',
    '',
    '# List the contents to see available STIGs',
    'ls ~/ironshield-stig/stig-library/ | head -30',
    ])

    db.expected_output([
    'U_ASD_STIG_V5R3.zip',
    'U_Apache_Server_2-4_STIG_V3R1.zip',
    'U_CAN_Ubuntu_22-04_LTS_STIG_V2R1.zip',
    'U_Docker_Enterprise_STIG_V2R2.zip',
    'U_General_Purpose_OS_SRG_V2R7.zip',
    'U_MS_DotNet_Framework_4-0_STIG_V2R4.zip',
    'U_MS_SQL_Server_2019_STIG_V3R1.zip',
    'U_MS_Windows_Server_2022_STIG_V2R1.zip',
    'U_Network_Device_Management_SRG_V4R3.zip',
    'U_PostgreSQL_9-x_STIG_V2R4.zip',
    'U_RHEL_9_STIG_V2R1.zip',
    '...',
    ])

    db.h2('Step 2 \u2014 Extract the Ubuntu 22.04 STIG')
    db.code_block([
    '# Extract the specific STIG we need for our Ubuntu target',
    'mkdir -p ~/ironshield-stig/stig-library/ubuntu-22',
    'unzip ~/ironshield-stig/stig-library/U_CAN_Ubuntu_22-04_LTS_STIG_V2R1.zip \\',
    '    -d ~/ironshield-stig/stig-library/ubuntu-22/',
    '',
    '# Examine the contents',
    'find ~/ironshield-stig/stig-library/ubuntu-22/ -type f | sort',
    ])

    db.expected_output([
    'ubuntu-22/U_CAN_Ubuntu_22-04_LTS_STIG_V2R1_Manual-xccdf.xml',
    'ubuntu-22/U_CAN_Ubuntu_22-04_LTS_STIG_V2R1_Overview.pdf',
    'ubuntu-22/U_CAN_Ubuntu_22-04_LTS_STIG_V2R1_STIG.zip',
    'ubuntu-22/readme.txt',
    ])

    db.para(
    'The key file is the XCCDF XML file. XCCDF (Extensible Configuration Checklist Description Format) '
    'is the standard format that STIG Viewer and SCC both understand. The Manual-xccdf.xml file contains '
    'all the checks, fix text, and metadata for the Ubuntu 22.04 STIG.'
    )

    db.h2('Step 3 \u2014 Install SCAP Compliance Checker (SCC)')
    db.code_block([
    '# SCC is available at:',
    '# https://public.cyber.mil/stigs/scap/',
    '#',
    '# Download: SCC 5.x for Ubuntu/Debian (.deb package)',
    '# Requires public.cyber.mil account (free registration)',
    '',
    '# Install SCC on the Ubuntu target system',
    'sudo dpkg -i ~/Downloads/scc-5.*.ubuntu20_amd64.deb',
    '',
    '# If dependencies are missing:',
    'sudo apt --fix-broken install -y',
    '',
    '# Verify SCC is installed',
    '/opt/scc/cscc --version',
    ])

    db.expected_output([
    'SCAP Compliance Checker (SCC) version 5.9',
    'Build date: 2024-10-15',
    'Java version: 17.0.10',
    ])

    db.h2('Step 4 \u2014 Install OpenSCAP as an Alternative Scanner')
    db.code_block([
    '# OpenSCAP is open-source and useful when SCC is not available',
    'sudo apt update',
    'sudo apt install -y libopenscap8 openscap-scanner openscap-utils',
    '',
    '# Verify installation',
    'oscap --version',
    '',
    '# List available SCAP content types OpenSCAP can process',
    'oscap info ~/ironshield-stig/stig-library/ubuntu-22/U_CAN_Ubuntu_22-04_LTS_STIG_V2R1_Manual-xccdf.xml',
    ])

    db.expected_output([
    'OpenSCAP command line tool (oscap) 1.3.7',
    'Copyright 2009--2021 Red Hat Inc., Durham, North Carolina.',
    '',
    'Document type: XCCDF Checklist',
    'Checklist version: 1.2',
    'Imported: 2024-10-01T00:00:00',
    'Status: draft',
    'Generated: 2024-10-01',
    'Resolved: false',
    'Profiles:',
    '    MAC-1_Classified',
    '    MAC-1_Public',
    '    MAC-1_Sensitive',
    '    MAC-2_Classified',
    '    MAC-2_Public',
    '    MAC-2_Sensitive',
    '    MAC-3_Classified',
    '    MAC-3_Public',
    '    MAC-3_Sensitive',
    ])

    db.note('\U0001f4cc', 'The MAC (Mission Assurance Category) profiles correspond to the system impact level. MAC-1 is the most restrictive (high-impact systems), MAC-3 is the least. For DoD systems, your ISSM or AO will specify which profile to use based on the system categorization.')

    db.action_box('Load the Ubuntu 22.04 STIG into STIG Viewer: File > Import STIG > select the Manual-xccdf.xml file. Count the total number of checks in the STIG and note how many are CAT I, CAT II, and CAT III.')

    db.checkpoint('SCC is installed and operational. OpenSCAP is installed as a backup scanner. The Ubuntu 22.04 STIG is loaded in STIG Viewer.')

    db.summary_list([
    'Downloaded the STIG Library (quarterly compilation of all STIGs)',
    'Extracted and examined the Ubuntu 22.04 LTS STIG XCCDF file',
    'Installed SCC (DISA automated scanner) on the target Ubuntu system',
    'Installed OpenSCAP as an alternative open-source scanner',
    'Loaded the STIG into STIG Viewer and explored the check structure',
    ])

    # =====================================================================
    # SECTION 4 — Create a Blank Checklist
    # =====================================================================
    db.h1('4. Create a Blank Checklist in STIG Viewer')

    db.para(
    'A STIG checklist (.ckl file) is the working document that tracks the compliance status of every '
    'STIG check for a specific system. Each system in your authorization boundary needs its own checklist. '
    'The checklist records the status (Open, Not a Finding, Not Applicable, Not Reviewed), the finding '
    'details, comments, and any compensating control information.'
    )

    db.h2('Step 1 \u2014 Create a New Checklist')
    db.para('In STIG Viewer, create a new checklist:')
    db.numbered('Click "Checklist" in the menu bar, then "Create Checklist"')
    db.numbered('Select the Ubuntu 22.04 LTS STIG from the loaded STIGs')
    db.numbered('Click "OK" to create a blank checklist')
    db.numbered('You will see all checks listed with status "Not Reviewed"')

    db.h2('Step 2 \u2014 Fill in System Information')
    db.para('Click on the "System" tab and fill in the host information:')

    db.add_table(
    ['Field', 'Value'],
    [
    ['Host Name', 'ironshield-ubuntu-01'],
    ['IP Address', '10.10.50.101'],
    ['MAC Address', '00:50:56:XX:XX:XX'],
    ['FQDN', 'ironshield-ubuntu-01.ironshield.local'],
    ['Comments', 'Ubuntu 22.04 LTS - Application Server - IronShield Production'],
    ['Role', 'Member Server'],
    ['Technology Area', 'UNIX OS'],
    ['Asset Type', 'Computing'],
    ],
    )

    db.code_block([
    '# Gather system information from the target Ubuntu system',
    'echo "=== System Information for STIG Checklist ==="',
    'echo "Hostname: $(hostname)"',
    'echo "FQDN: $(hostname -f)"',
    'echo "IP Address: $(ip -4 addr show eth0 | grep -oP "(?<=inet\\s)\\d+(\\.\\d+){3}")"',
    'echo "MAC Address: $(ip link show eth0 | grep -oP "(?<=ether\\s)[0-9a-f:]+")"',
    'echo "OS Version: $(lsb_release -ds)"',
    'echo "Kernel: $(uname -r)"',
    'echo "Serial Number: $(sudo dmidecode -s system-serial-number 2>/dev/null || echo N/A)"',
    ])

    db.expected_output([
    '=== System Information for STIG Checklist ===',
    'Hostname: ironshield-ubuntu-01',
    'FQDN: ironshield-ubuntu-01.ironshield.local',
    'IP Address: 10.10.50.101',
    'MAC Address: 00:50:56:a1:b2:c3',
    'OS Version: Ubuntu 22.04.4 LTS',
    'Kernel: 5.15.0-100-generic',
    'Serial Number: VMware-42 0a b1 c2 d3 e4 f5 ...',
    ])

    db.h2('Step 3 \u2014 Save the Blank Checklist')
    db.para('Save the checklist as a .ckl file:')
    db.numbered('File > Save Checklist As...')
    db.numbered('Save to: ~/ironshield-stig/checklists/ironshield-ubuntu-01_Ubuntu22-04_STIG.ckl')
    db.numbered('Verify the file was created')

    db.code_block([
    '# Verify the checklist file exists',
    'ls -la ~/ironshield-stig/checklists/',
    '',
    '# Examine the CKL file format (it is XML)',
    'head -30 ~/ironshield-stig/checklists/ironshield-ubuntu-01_Ubuntu22-04_STIG.ckl',
    ])

    db.expected_output([
    '-rw-r--r-- 1 issm issm 2.1M Mar 15 10:30 ironshield-ubuntu-01_Ubuntu22-04_STIG.ckl',
    '',
    '<?xml version="1.0" encoding="UTF-8"?>',
    '<!--DISA STIG Viewer :: 2.18-->',
    '<CHECKLIST>',
    '  <ASSET>',
    '    <ROLE>Member Server</ROLE>',
    '    <ASSET_TYPE>Computing</ASSET_TYPE>',
    '    <HOST_NAME>ironshield-ubuntu-01</HOST_NAME>',
    '    <HOST_IP>10.10.50.101</HOST_IP>',
    '    ...',
    ])

    db.note('\U0001f4cc', 'The .ckl file is XML under the hood. This means it can be parsed, modified, and generated programmatically. In Module 3.5, you will build scripts that create and update checklists without STIG Viewer.')

    db.production_note('In production, each system in the authorization boundary has its own checklist. For a boundary with 50 servers, you maintain 50 checklists. Enterprise solutions like eMASS automate this at scale, but the fundamental workflow is the same.')

    db.checkpoint('A blank checklist has been created for ironshield-ubuntu-01 with accurate system information. All checks show "Not Reviewed" status.')

    db.summary_list([
    'Created a blank STIG checklist for Ubuntu 22.04 LTS',
    'Populated system identification information (hostname, IP, MAC, FQDN)',
    'Saved the checklist as a .ckl file for ongoing use',
    'Understood the .ckl file format (XML) and its structure',
    ])

    # =====================================================================
    # SECTION 5 — Run First Automated Scan
    # =====================================================================
    db.h1('5. Run the First Automated SCAP Scan')

    db.para(
    'Now you will run your first automated STIG compliance scan against the Ubuntu VM. Automated '
    'scanning evaluates machine-readable checks (OVAL definitions) and produces results that can be '
    'imported directly into STIG Viewer. Not all STIG checks can be automated \u2014 some require manual '
    'verification (interviews, physical inspection, documentation review).'
    )

    db.h2('Step 1 \u2014 Run SCC Scan')
    db.code_block([
    '# Navigate to SCC directory',
    'cd /opt/scc',
    '',
    '# List available SCAP content',
    'ls /opt/scc/Resources/Content/',
    '',
    '# Run SCC in command-line mode against local system',
    '# -u = unattended mode (no GUI)',
    '# The scan will use the installed SCAP content for Ubuntu',
    'sudo /opt/scc/cscc -u',
    '',
    '# SCC stores results in ~/SCC/Sessions/',
    'ls -la ~/SCC/Sessions/',
    ])

    db.expected_output([
    'SCAP Compliance Checker (SCC) version 5.9',
    'Starting unattended scan...',
    '',
    'Scanning host: ironshield-ubuntu-01',
    'Benchmark: Canonical Ubuntu 22.04 LTS STIG - Ver 2, Rel 1',
    'Profile: MAC-1_Sensitive',
    '',
    'Processing XCCDF rules... [============================] 100%',
    'Total rules processed: 267',
    '  Pass:     42',
    '  Fail:    189',
    '  Error:     3',
    '  Not Applicable: 12',
    '  Not Checked:    21',
    '',
    'Results saved to: ~/SCC/Sessions/2026-03-15_103500/',
    'XCCDF Results: SCC_Results_XCCDF.xml',
    'CKL Results:   SCC_Results.ckl',
    'HTML Report:   SCC_Results.html',
    ])

    db.note('\U0001f4cc', 'A fresh, unhardened Ubuntu system will fail the majority of STIG checks. This is expected and normal. The scan establishes your compliance baseline \u2014 the starting point from which you will remediate.')

    db.h2('Step 2 \u2014 Run OpenSCAP Scan (Alternative Method)')
    db.code_block([
    '# OpenSCAP can also scan against the STIG XCCDF',
    'STIG_XML=~/ironshield-stig/stig-library/ubuntu-22/U_CAN_Ubuntu_22-04_LTS_STIG_V2R1_Manual-xccdf.xml',
    '',
    '# Run the scan with the MAC-1_Sensitive profile',
    'sudo oscap xccdf eval \\',
    '    --profile MAC-1_Sensitive \\',
    '    --results ~/ironshield-stig/scan-results/oscap-results.xml \\',
    '    --report ~/ironshield-stig/scan-results/oscap-report.html \\',
    '    "$STIG_XML"',
    '',
    '# View the summary',
    'oscap xccdf generate report \\',
    '    ~/ironshield-stig/scan-results/oscap-results.xml \\',
    '    > ~/ironshield-stig/scan-results/oscap-summary.html',
    ])

    db.expected_output([
    'Title   Canonical Ubuntu 22.04 LTS Security Technical Implementation Guide',
    'Rule    UBTU-22-010001    fail',
    'Rule    UBTU-22-010002    fail',
    'Rule    UBTU-22-010003    pass',
    'Rule    UBTU-22-010004    fail',
    '...',
    'Rule    UBTU-22-040300    notchecked',
    '',
    '--- Summary ---',
    'Pass:          42',
    'Fail:         189',
    'Error:          3',
    'Not checked:   21',
    'Not applicable: 12',
    'Total:        267',
    ])

    db.h2('Step 3 \u2014 Examine the Scan Results')
    db.code_block([
    '# List the output files',
    'ls -la ~/SCC/Sessions/2026-03-15_103500/',
    '',
    '# Or if using OpenSCAP:',
    'ls -la ~/ironshield-stig/scan-results/',
    '',
    '# Open the HTML report in a browser for visual review',
    'firefox ~/ironshield-stig/scan-results/oscap-report.html &',
    '',
    '# Parse results with oscap to get a quick summary',
    'oscap xccdf generate report \\',
    '    ~/ironshield-stig/scan-results/oscap-results.xml | head -50',
    ])

    db.h2('Step 4 \u2014 Create a Quick Compliance Summary Script')
    db.code_block([
    'cat > ~/ironshield-stig/scripts/scan_summary.sh << \'BASHEOF\'',
    '#!/usr/bin/env bash',
    '# ============================================================',
    '# scan_summary.sh - Parse SCAP results and generate summary',
    '# ============================================================',
    'set -euo pipefail',
    '',
    'RESULTS_FILE="${1:?Usage: scan_summary.sh <xccdf-results.xml>}"',
    '',
    'echo "============================================"',
    'echo "  IronShield Defense - STIG Scan Summary"',
    'echo "============================================"',
    'echo "Results File: $RESULTS_FILE"',
    'echo "Scan Date:    $(date)"',
    'echo ""',
    '',
    '# Count results by status',
    'PASS=$(grep -c \'result">pass\' "$RESULTS_FILE" 2>/dev/null || echo 0)',
    'FAIL=$(grep -c \'result">fail\' "$RESULTS_FILE" 2>/dev/null || echo 0)',
    'ERROR=$(grep -c \'result">error\' "$RESULTS_FILE" 2>/dev/null || echo 0)',
    'NOTCHK=$(grep -c \'result">notchecked\' "$RESULTS_FILE" 2>/dev/null || echo 0)',
    'NOTAPP=$(grep -c \'result">notapplicable\' "$RESULTS_FILE" 2>/dev/null || echo 0)',
    '',
    'TOTAL=$((PASS + FAIL + ERROR + NOTCHK + NOTAPP))',
    'if [ "$TOTAL" -gt 0 ]; then',
    '    PCT=$(( (PASS * 100) / TOTAL ))',
    'else',
    '    PCT=0',
    'fi',
    '',
    'echo "--- Results ---"',
    'echo "  Pass:           $PASS"',
    'echo "  Fail:           $FAIL"',
    'echo "  Error:          $ERROR"',
    'echo "  Not Checked:    $NOTCHK"',
    'echo "  Not Applicable: $NOTAPP"',
    'echo "  --------------------------------"',
    'echo "  Total Checks:   $TOTAL"',
    'echo "  Compliance:     ${PCT}%"',
    'echo ""',
    '',
    'if [ "$FAIL" -gt 0 ]; then',
    '    echo "--- Failed Checks (first 20) ---"',
    '    grep -B2 \'result">fail\' "$RESULTS_FILE" | \\',
    '        grep \'idref=\' | \\',
    '        sed \'s/.*idref="//;s/".*//" | \\',
    '        head -20',
    'fi',
    'BASHEOF',
    '',
    'chmod +x ~/ironshield-stig/scripts/scan_summary.sh',
    '',
    '# Run the summary script',
    'bash ~/ironshield-stig/scripts/scan_summary.sh \\',
    '    ~/ironshield-stig/scan-results/oscap-results.xml',
    ])

    db.expected_output([
    '============================================',
    '  IronShield Defense - STIG Scan Summary',
    '============================================',
    'Results File: /home/issm/ironshield-stig/scan-results/oscap-results.xml',
    'Scan Date:    Sat Mar 15 10:45:00 UTC 2026',
    '',
    '--- Results ---',
    '  Pass:           42',
    '  Fail:           189',
    '  Error:          3',
    '  Not Checked:    21',
    '  Not Applicable: 12',
    '  --------------------------------',
    '  Total Checks:   267',
    '  Compliance:     15%',
    '',
    '--- Failed Checks (first 20) ---',
    'UBTU-22-010001',
    'UBTU-22-010002',
    'UBTU-22-010004',
    'UBTU-22-010005',
    '...',
    ])

    db.incident_ref('During a 2019 DoD Inspector General audit, multiple systems were found operating without current STIG scans. The IG cited DODI 8510.01 requiring continuous monitoring and recommended revoking ATOs for systems without quarterly scan evidence. Automated scanning is not optional.')

    db.action_box('Run the SCC or OpenSCAP scan against your Ubuntu VM. Record the total number of Pass, Fail, and Not Checked results. Calculate the initial compliance percentage.')

    db.checkpoint('You have completed your first automated STIG scan. You can see the total number of findings and the initial compliance percentage (expected: 10-20% on an unhardened system).')

    db.summary_list([
    'Ran the first automated STIG scan using SCC and/or OpenSCAP',
    'Generated XCCDF results and HTML reports',
    'Created a scan summary script for quick compliance percentage calculation',
    'Established the compliance baseline for the Ubuntu system',
    ])

    # =====================================================================
    # SECTION 6 — Import Results into STIG Viewer
    # =====================================================================
    db.h1('6. Import Scan Results into STIG Viewer')

    db.para(
    'The automated scan produces machine-readable results, but you need to merge those results into '
    'your STIG Viewer checklist. This step populates the checklist with automated findings, changing '
    'statuses from "Not Reviewed" to either "Not a Finding" (pass) or "Open" (fail) for checks that '
    'SCC was able to evaluate automatically.'
    )

    db.h2('Step 1 \u2014 Import XCCDF Results')
    db.para('In STIG Viewer, import the SCC results into your existing checklist:')
    db.numbered('Open your existing checklist in STIG Viewer')
    db.numbered('Click "Import" > "XCCDF Results"')
    db.numbered('Select the SCC XCCDF results file (SCC_Results_XCCDF.xml)')
    db.numbered('STIG Viewer will map each result to the corresponding check')
    db.numbered('Checks that SCC evaluated will change from "Not Reviewed" to "Open" or "Not a Finding"')

    db.h2('Step 2 \u2014 Review the Import Summary')
    db.para('After import, examine the checklist statistics:')

    db.add_table(
    ['Status', 'Count', 'Meaning'],
    [
    ['Not a Finding (NF)', '42', 'System passes these checks (automated verification)'],
    ['Open (O)', '189', 'System fails these checks (requires remediation)'],
    ['Not Reviewed (NR)', '24', 'Could not be evaluated automatically (manual review needed)'],
    ['Not Applicable (NA)', '12', 'Check does not apply to this system configuration'],
    ],
    )

    db.h2('Step 3 \u2014 Filter and Sort by Severity')
    db.para('In STIG Viewer, use the filter controls to prioritize your review:')
    db.numbered('Click the "Severity" column header to sort by CAT level')
    db.numbered('Filter to show only "Open" findings')
    db.numbered('Further filter to show only "CAT I" (High) Open findings')

    db.code_block([
    '# Use oscap to extract only CAT I (high) failures from the results',
    'oscap xccdf generate report \\',
    '    --output ~/ironshield-stig/reports/cat1-findings.html \\',
    '    ~/ironshield-stig/scan-results/oscap-results.xml',
    '',
    '# Parse CAT I findings from the XCCDF results',
    'cat > ~/ironshield-stig/scripts/extract_cat1.sh << \'BASHEOF\'',
    '#!/usr/bin/env bash',
    '# Extract CAT I (High severity) findings from XCCDF results',
    'set -euo pipefail',
    '',
    'RESULTS="${1:?Usage: extract_cat1.sh <xccdf-results.xml>}"',
    'STIG_XML="${2:?Usage: extract_cat1.sh <xccdf-results.xml> <stig-xccdf.xml>}"',
    '',
    'echo "=== CAT I (HIGH) Open Findings ==="',
    'echo ""',
    '',
    '# Extract rule IDs with severity="high" that failed',
    'python3 << PYEOF',
    'import xml.etree.ElementTree as ET',
    '',
    'ns = {',
    '    "xccdf": "http://checklists.nist.gov/xccdf/1.2",',
    '    "dc": "http://purl.org/dc/elements/1.1/"',
    '}',
    '',
    'results_tree = ET.parse("$RESULTS")',
    'results_root = results_tree.getroot()',
    '',
    'count = 0',
    'for result in results_root.iter("{http://checklists.nist.gov/xccdf/1.2}rule-result"):',
    '    severity = result.get("severity", "")',
    '    status_el = result.find("{http://checklists.nist.gov/xccdf/1.2}result")',
    '    status = status_el.text if status_el is not None else "unknown"',
    '    rule_id = result.get("idref", "unknown")',
    '    ',
    '    if severity == "high" and status == "fail":',
    '        count += 1',
    '        print(f"  [{count}] {rule_id}")',
    '        print(f"      Severity: CAT I (HIGH)")',
    '        print(f"      Status:   OPEN")',
    '        print()',
    '',
    'print(f"Total CAT I Open Findings: {count}")',
    'PYEOF',
    'BASHEOF',
    '',
    'chmod +x ~/ironshield-stig/scripts/extract_cat1.sh',
    'bash ~/ironshield-stig/scripts/extract_cat1.sh \\',
    '    ~/ironshield-stig/scan-results/oscap-results.xml \\',
    '    ~/ironshield-stig/stig-library/ubuntu-22/U_CAN_Ubuntu_22-04_LTS_STIG_V2R1_Manual-xccdf.xml',
    ])

    db.expected_output([
    '=== CAT I (HIGH) Open Findings ===',
    '',
    '  [1] UBTU-22-010010',
    '      Severity: CAT I (HIGH)',
    '      Status:   OPEN',
    '',
    '  [2] UBTU-22-010020',
    '      Severity: CAT I (HIGH)',
    '      Status:   OPEN',
    '',
    '  [3] UBTU-22-010030',
    '      Severity: CAT I (HIGH)',
    '      Status:   OPEN',
    '',
    '  ...',
    'Total CAT I Open Findings: 12',
    ])

    db.note('\U0001f4cc', 'CAT I findings are show-stoppers for an ATO. All CAT I findings must be remediated or have an approved Plan of Action and Milestones (POA&M) with AO acceptance before an ATO can be granted. There is no "accept risk" shortcut for CAT I.')

    db.action_box('Import the SCC/OpenSCAP results into STIG Viewer. Count the CAT I Open findings. These are your highest priority items.')

    db.checkpoint('Scan results are imported into STIG Viewer. You can filter by severity and status to see CAT I, CAT II, and CAT III findings separately.')

    db.summary_list([
    'Imported automated scan results (XCCDF) into STIG Viewer checklist',
    'Reviewed the import summary showing pass, fail, and not-reviewed counts',
    'Filtered findings by severity to identify CAT I priorities',
    'Created a script to extract CAT I (high severity) open findings',
    ])

    # =====================================================================
    # SECTION 7 — Interpret CAT I/II/III Findings
    # =====================================================================
    db.h1('7. Interpret CAT I, CAT II, and CAT III Findings')

    db.para(
    'Now that you have your scan results imported, you need to understand what each finding means, '
    'why it matters, and what remediation looks like. This section walks through representative '
    'findings from each severity category.'
    )

    db.h2('Step 1 \u2014 Examine a CAT I Finding in Detail')
    db.para('Select a CAT I finding in STIG Viewer and examine all fields:')

    db.add_table(
    ['Field', 'Example Value'],
    [
    ['STIG ID', 'UBTU-22-010010'],
    ['V-ID', 'V-260473'],
    ['Rule ID', 'SV-260473r958388_rule'],
    ['Severity', 'CAT I (high)'],
    ['Title', 'Ubuntu 22.04 LTS must not have the telnet package installed'],
    ['Discussion', 'Telnet transmits data (including credentials) in cleartext...'],
    ['Check Text', 'Verify telnet is not installed: dpkg -l | grep telnetd'],
    ['Fix Text', 'Remove the telnet package: sudo apt-get remove telnetd'],
    ['CCI', 'CCI-000197'],
    ['NIST Control', 'IA-5(1)(c)'],
    ],
    )

    db.code_block([
    '# Verify the CAT I finding: Is telnet installed?',
    'dpkg -l | grep -i telnet',
    '',
    '# If telnet is installed, this is a legitimate CAT I finding',
    '# Remediate immediately:',
    'sudo apt-get remove --purge telnetd telnet -y',
    '',
    '# Verify remediation:',
    'dpkg -l | grep -i telnet',
    'echo $?  # Should return 1 (no match found)',
    ])

    db.expected_output([
    '# Before remediation:',
    'ii  telnetd  0.17-44build1  amd64  The telnet server',
    '',
    '# After remediation:',
    '(no output - telnet is removed)',
    '1',
    ])

    db.h2('Step 2 \u2014 Examine a CAT II Finding in Detail')

    db.add_table(
    ['Field', 'Example Value'],
    [
    ['STIG ID', 'UBTU-22-010100'],
    ['Severity', 'CAT II (medium)'],
    ['Title', 'Ubuntu 22.04 LTS must enforce a minimum 15-character password length'],
    ['Check Text', 'Verify the pwquality.conf minlen setting...'],
    ['Fix Text', 'Edit /etc/security/pwquality.conf and set minlen = 15'],
    ['CCI', 'CCI-000205'],
    ['NIST Control', 'IA-5(1)(a)'],
    ],
    )

    db.code_block([
    '# Check current password length policy',
    'grep -i "minlen" /etc/security/pwquality.conf',
    '',
    '# If minlen is less than 15, remediate:',
    'sudo sed -i "s/^# minlen.*/minlen = 15/" /etc/security/pwquality.conf',
    'sudo sed -i "s/^minlen.*/minlen = 15/" /etc/security/pwquality.conf',
    '',
    '# Verify the fix:',
    'grep "minlen" /etc/security/pwquality.conf',
    ])

    db.expected_output([
    '# Before:',
    '# minlen = 8',
    '',
    '# After:',
    'minlen = 15',
    ])

    db.h2('Step 3 \u2014 Examine a CAT III Finding in Detail')

    db.add_table(
    ['Field', 'Example Value'],
    [
    ['STIG ID', 'UBTU-22-010300'],
    ['Severity', 'CAT III (low)'],
    ['Title', 'Ubuntu 22.04 LTS must display the Standard Mandatory DoD Notice and Consent Banner'],
    ['Check Text', 'Verify /etc/issue contains the DoD banner text...'],
    ['Fix Text', 'Edit /etc/issue and add the Standard Mandatory DoD Notice...'],
    ['CCI', 'CCI-000048'],
    ['NIST Control', 'AC-8(a)'],
    ],
    )

    db.code_block([
    '# Check current banner',
    'cat /etc/issue',
    '',
    '# The standard DoD banner:',
    'sudo tee /etc/issue << \'BANNER\'',
    'You are accessing a U.S. Government (USG) Information System (IS) that is',
    'provided for USG-authorized use only.',
    '',
    'By using this IS (which includes any device attached to this IS), you consent',
    'to the following conditions:',
    '',
    '-The USG routinely intercepts and monitors communications on this IS for',
    'purposes including, but not limited to, penetration testing, COMSEC monitoring,',
    'network operations and defense, personnel misconduct (PM), law enforcement',
    '(LE), and counterintelligence (CI) investigations.',
    '',
    '-At any time, the USG may inspect and seize data stored on this IS.',
    '',
    '-Communications using, or data stored on, this IS are not private, are subject',
    'to routine monitoring, interception, and search, and may be disclosed or used',
    'for any USG-authorized purpose.',
    '',
    '-This IS includes security measures (e.g., authentication and access controls)',
    'to protect USG interests--not for your personal benefit or privacy.',
    '',
    '-Notwithstanding the above, using this IS does not constitute consent to PM, LE',
    'or CI investigative searching or monitoring of the content of privileged',
    'communications, or work product, related to personal representation or services',
    'by attorneys, psychotherapists, or clergy, and their assistants. Such',
    'communications and work product are private and confidential. See User',
    'Agreement for details.',
    'BANNER',
    '',
    '# Also apply to SSH banner',
    'sudo cp /etc/issue /etc/issue.net',
    'grep -q "^Banner" /etc/ssh/sshd_config || \\',
    '    echo "Banner /etc/issue.net" | sudo tee -a /etc/ssh/sshd_config',
    'sudo systemctl reload sshd',
    ])

    db.note('\U0001f4cc', 'The DoD banner is required verbatim. Do not modify, abbreviate, or paraphrase it. The exact text is specified in the STIG check and any deviation will be flagged as a finding during validation.')

    db.h2('Step 4 \u2014 Findings Summary Dashboard')
    db.code_block([
    'cat > ~/ironshield-stig/scripts/findings_dashboard.sh << \'BASHEOF\'',
    '#!/usr/bin/env bash',
    '# ============================================================',
    '# findings_dashboard.sh - CAT I/II/III breakdown from XCCDF',
    '# ============================================================',
    'set -euo pipefail',
    '',
    'RESULTS="${1:?Usage: findings_dashboard.sh <xccdf-results.xml>}"',
    '',
    'echo "+====================================================+"',
    'echo "|   IronShield Defense - Findings Dashboard           |"',
    'echo "+====================================================+"',
    'echo ""',
    '',
    '# Parse with Python for accurate XML handling',
    'python3 << PYEOF',
    'import xml.etree.ElementTree as ET',
    'from collections import defaultdict',
    '',
    'ns = "http://checklists.nist.gov/xccdf/1.2"',
    'tree = ET.parse("$RESULTS")',
    '',
    'stats = defaultdict(lambda: defaultdict(int))',
    'for rr in tree.iter(f"{{{ns}}}rule-result"):',
    '    sev = rr.get("severity", "unknown")',
    '    res = rr.find(f"{{{ns}}}result")',
    '    status = res.text if res is not None else "unknown"',
    '    stats[sev][status] += 1',
    '',
    'sev_map = {"high": "CAT I ", "medium": "CAT II", "low": "CAT III"}',
    'for sev in ["high", "medium", "low"]:',
    '    label = sev_map.get(sev, sev)',
    '    data = stats[sev]',
    '    total = sum(data.values())',
    '    fails = data.get("fail", 0)',
    '    passes = data.get("pass", 0)',
    '    pct = (passes * 100 // total) if total > 0 else 0',
    '    print(f"  {label}:  {passes:3d} pass / {fails:3d} fail / {total:3d} total  ({pct}% compliant)")',
    '',
    'grand = sum(sum(d.values()) for d in stats.values())',
    'grand_pass = sum(d.get("pass", 0) for d in stats.values())',
    'grand_pct = (grand_pass * 100 // grand) if grand > 0 else 0',
    'print(f"")',
    'print(f"  OVERALL: {grand_pass} / {grand} checks passing ({grand_pct}% compliant)")',
    'PYEOF',
    'BASHEOF',
    '',
    'chmod +x ~/ironshield-stig/scripts/findings_dashboard.sh',
    'bash ~/ironshield-stig/scripts/findings_dashboard.sh \\',
    '    ~/ironshield-stig/scan-results/oscap-results.xml',
    ])

    db.expected_output([
    '+====================================================+',
    '|   IronShield Defense - Findings Dashboard           |',
    '+====================================================+',
    '',
    '  CAT I :   3 pass /  12 fail /  15 total  (20% compliant)',
    '  CAT II:  31 pass / 156 fail / 196 total  (15% compliant)',
    '  CAT III:  8 pass /  21 fail /  56 total  (14% compliant)',
    '',
    '  OVERALL: 42 / 267 checks passing (15% compliant)',
    ])

    db.production_note('In production, this dashboard feeds into the POA&M (Plan of Action and Milestones) which is a formal document tracking all open findings, planned remediation dates, and responsible parties. The POA&M is a required artifact for any ATO package.')

    db.action_box('Walk through one finding from each CAT level in STIG Viewer. For each, read the Discussion, Check Text, and Fix Text. Note the CCI and corresponding NIST 800-53 control.')

    db.checkpoint('You can explain what a CAT I, CAT II, and CAT III finding means, describe the remediation timeline for each, and identify the NIST 800-53 control linked to each finding via CCI.')

    db.summary_list([
    'Examined representative findings from each severity category (CAT I, II, III)',
    'Understood the anatomy of a STIG finding: V-ID, Rule ID, Check Text, Fix Text, CCI',
    'Remediated one finding from each category as examples',
    'Created a findings dashboard script showing compliance by severity category',
    ])

    # =====================================================================
    # SECTION 8 — Reconcile Automated vs Manual Checks
    # =====================================================================
    db.h1('8. Reconcile Automated vs Manual Checks')

    db.para(
    'Not every STIG check can be evaluated by an automated scanner. Checks that require human judgment, '
    'physical inspection, or documentation review remain "Not Reviewed" after an automated scan. As the '
    'ISSM, you must manually evaluate these checks and record your findings in the checklist. This '
    'reconciliation process is a critical skill.'
    )

    db.h2('Step 1 \u2014 Identify Manual-Only Checks')
    db.code_block([
    '# Count checks by automation status',
    'python3 << \'PYEOF\'',
    'import xml.etree.ElementTree as ET',
    '',
    'ns = "http://checklists.nist.gov/xccdf/1.2"',
    'results = ET.parse("/home/issm/ironshield-stig/scan-results/oscap-results.xml")',
    '',
    'auto_pass = 0',
    'auto_fail = 0',
    'manual = 0',
    'na = 0',
    '',
    'for rr in results.iter(f"{{{ns}}}rule-result"):',
    '    res = rr.find(f"{{{ns}}}result")',
    '    status = res.text if res is not None else "unknown"',
    '    if status == "pass":',
    '        auto_pass += 1',
    '    elif status == "fail":',
    '        auto_fail += 1',
    '    elif status == "notchecked":',
    '        manual += 1',
    '    elif status == "notapplicable":',
    '        na += 1',
    '',
    'print(f"Automated Pass:       {auto_pass}")',
    'print(f"Automated Fail:       {auto_fail}")',
    'print(f"Manual Review Needed: {manual}")',
    'print(f"Not Applicable:       {na}")',
    'print(f"")',
    'print(f"You must manually review {manual} checks.")',
    'PYEOF',
    ])

    db.expected_output([
    'Automated Pass:       42',
    'Automated Fail:       189',
    'Manual Review Needed: 24',
    'Not Applicable:       12',
    '',
    'You must manually review 24 checks.',
    ])

    db.h2('Step 2 \u2014 Manually Evaluate a Check (Example: Backup Policy)')
    db.para(
    'Some checks cannot be automated because they require reviewing organizational policy or '
    'interviewing system administrators. Here is an example of a manual check:'
    )

    db.add_table(
    ['Field', 'Value'],
    [
    ['STIG ID', 'UBTU-22-040200'],
    ['Title', 'Ubuntu 22.04 LTS must have a backup policy configured'],
    ['Check Text', 'Interview the system administrator and verify backup procedures exist...'],
    ['Severity', 'CAT II'],
    ],
    )

    db.para('To evaluate this check manually:')
    db.numbered('Interview the system administrator (or review documentation) about backup procedures')
    db.numbered('Verify that backups are actually running (check cron jobs, backup logs)')
    db.numbered('Confirm backup storage is in a separate location')
    db.numbered('Record your finding in STIG Viewer with evidence')

    db.code_block([
    '# Check for backup-related cron jobs',
    'sudo crontab -l 2>/dev/null | grep -i backup',
    'for user in $(cut -d: -f1 /etc/passwd); do',
    '    crontab -u "$user" -l 2>/dev/null | grep -i backup',
    'done',
    '',
    '# Check for backup tools',
    'dpkg -l | grep -iE "rsync|bacula|borg|restic|duplicity"',
    '',
    '# Check if any backup scripts exist',
    'find /etc/cron* /var/spool/cron -name "*backup*" -o -name "*bak*" 2>/dev/null',
    ])

    db.expected_output([
    '# If no backup procedures are found:',
    '(no output)',
    '',
    '# This would be marked as "Open" with the following Finding Details:',
    '# "No automated backup procedures were found on the system.',
    '#  No backup cron jobs configured. No backup software installed.',
    '#  Recommend implementing rsync or borgbackup with offsite storage."',
    ])

    db.h2('Step 3 \u2014 Document the Manual Finding in STIG Viewer')
    db.para('In STIG Viewer, select the check and update these fields:')
    db.numbered('Status: Set to "Open" (finding exists)')
    db.numbered('Finding Details: Document exactly what you found (or did not find)')
    db.numbered('Comments: Add the date, your name, and method of evaluation')

    db.para('Example Finding Details entry:')
    db.code_block([
    'Finding Details:',
    'Evaluated on 2026-03-15 by ISSM Samuel McQueen.',
    '',
    'No automated backup procedures were found on this system:',
    '- No backup-related cron jobs configured',
    '- No backup software (rsync, bacula, borg, restic) installed',
    '- No backup scripts found in /etc/cron* directories',
    '',
    'Recommendation: Implement automated backup using borgbackup with',
    'offsite replication to ironshield-backup-01 (10.10.50.200).',
    'Target remediation date: 2026-04-15.',
    ], lang='text')

    db.h2('Step 4 \u2014 Verify an Automated Finding Manually')
    db.para(
    'Sometimes automated scanners produce false positives or false negatives. Good practice is to '
    'spot-check a sample of automated results manually.'
    )

    db.code_block([
    '# Automated scan says this is a finding (Open): SSH root login enabled',
    '# STIG ID: UBTU-22-010010',
    '# Check Text: Verify PermitRootLogin is set to "no"',
    '',
    '# Manual verification:',
    'grep -i "PermitRootLogin" /etc/ssh/sshd_config',
    '',
    '# Check all SSH config files (drop-in configs can override)',
    'grep -ri "PermitRootLogin" /etc/ssh/sshd_config.d/',
    '',
    '# Check the effective configuration',
    'sudo sshd -T | grep -i permitrootlogin',
    ])

    db.expected_output([
    '# If the automated finding is correct (Open):',
    '#PermitRootLogin prohibit-password',
    '',
    '# The line is commented out, so the default applies.',
    '# The default for PermitRootLogin is "prohibit-password" (not "no").',
    '# This is a valid finding - the STIG requires explicitly setting it to "no".',
    '',
    '# Effective configuration:',
    'permitrootlogin prohibit-password',
    ])

    db.note('\U0001f4cc', 'This is a common area of confusion. "prohibit-password" is NOT the same as "no" for STIG purposes. The STIG explicitly requires PermitRootLogin to be set to "no". The automated scanner correctly flagged this.')

    db.h2('Step 5 \u2014 Document Not Applicable Justifications')
    db.code_block([
    '# Example: Check for wireless interfaces',
    '# STIG ID: UBTU-22-030100',
    '# Title: Ubuntu 22.04 LTS must disable all wireless network adapters',
    '',
    '# Check if any wireless interfaces exist',
    'ip link show | grep -i wl',
    'iwconfig 2>/dev/null || echo "wireless-tools not installed"',
    'ls /sys/class/net/ | grep -i wl',
    '',
    '# If no wireless hardware exists, this check is Not Applicable',
    ])

    db.expected_output([
    '# On a VM with no wireless hardware:',
    'wireless-tools not installed',
    '',
    '# No wireless interfaces found in /sys/class/net/',
    '# This check can be marked Not Applicable with justification:',
    '# "System is a VMware virtual machine with no wireless network adapters.',
    '#  Verified: no wl* interfaces in ip link show, no wireless hardware',
    '#  detected in /sys/class/net/. N/A confirmed 2026-03-15 by ISSM."',
    ])

    db.action_box('Manually evaluate at least 3 "Not Reviewed" checks from your checklist. For each, document your finding with the date, evaluation method, and evidence in the Finding Details field.')

    db.checkpoint('You have reconciled automated and manual findings. Your checklist has zero "Not Reviewed" items for at least 3 manual checks, with documented evidence for each.')

    db.summary_list([
    'Identified checks that require manual review (not automatable)',
    'Manually evaluated a policy-based check (backup procedures)',
    'Documented manual findings with date, method, and evidence',
    'Spot-checked automated findings to verify accuracy',
    'Documented Not Applicable justifications with evidence',
    ])

    # =====================================================================
    # SECTION 9 — Generate Findings Report
    # =====================================================================
    db.h1('9. Generate the Findings Report')

    db.para(
    'With your checklist populated (automated + manual results), you now generate a formal findings '
    'report suitable for AO review. This report summarizes the compliance posture and highlights '
    'areas requiring remediation or risk acceptance.'
    )

    db.h2('Step 1 \u2014 Export the Checklist Report from STIG Viewer')
    db.para('STIG Viewer can generate several report formats:')
    db.numbered('Reports > Detailed Findings Report')
    db.numbered('Select output format: HTML or CSV')
    db.numbered('Save to ~/ironshield-stig/reports/')

    db.h2('Step 2 \u2014 Create a Comprehensive Report Script')
    db.code_block([
    'cat > ~/ironshield-stig/scripts/generate_report.py << \'PYEOF\'',
    '#!/usr/bin/env python3',
    '"""',
    'IronShield Defense - STIG Compliance Report Generator',
    'Parses CKL files and generates an executive summary report.',
    '"""',
    'import xml.etree.ElementTree as ET',
    'import sys',
    'import os',
    'from datetime import datetime',
    '',
    'def parse_ckl(ckl_path):',
    '    """Parse a .ckl file and extract findings."""',
    '    tree = ET.parse(ckl_path)',
    '    root = tree.getroot()',
    '    ',
    '    # Extract system info',
    '    asset = root.find(".//ASSET")',
    '    hostname = asset.find("HOST_NAME").text if asset.find("HOST_NAME") is not None else "Unknown"',
    '    host_ip = asset.find("HOST_IP").text if asset.find("HOST_IP") is not None else "Unknown"',
    '    ',
    '    # Extract findings',
    '    findings = {"Open": [], "NotAFinding": [], "Not_Reviewed": [], "Not_Applicable": []}',
    '    ',
    '    for vuln in root.iter("VULN"):',
    '        stig_data = {}',
    '        for si in vuln.findall("STIG_DATA"):',
    '            attr = si.find("VULN_ATTRIBUTE").text',
    '            val = si.find("ATTRIBUTE_DATA").text or ""',
    '            stig_data[attr] = val',
    '        ',
    '        status = vuln.find("STATUS").text if vuln.find("STATUS") is not None else "Not_Reviewed"',
    '        severity = stig_data.get("Severity", "unknown")',
    '        ',
    '        finding = {',
    '            "vuln_id": stig_data.get("Vuln_Num", ""),',
    '            "rule_id": stig_data.get("Rule_ID", ""),',
    '            "stig_id": stig_data.get("Rule_Ver", ""),',
    '            "severity": severity,',
    '            "title": stig_data.get("Rule_Title", ""),',
    '            "status": status,',
    '            "finding_details": vuln.find("FINDING_DETAILS").text or "",',
    '            "comments": vuln.find("COMMENTS").text or "",',
    '        }',
    '        findings[status].append(finding)',
    '    ',
    '    return hostname, host_ip, findings',
    '',
    '',
    'def generate_report(ckl_path, output_path):',
    '    """Generate executive summary report."""',
    '    hostname, host_ip, findings = parse_ckl(ckl_path)',
    '    ',
    '    total = sum(len(v) for v in findings.values())',
    '    open_count = len(findings["Open"])',
    '    naf_count = len(findings["NotAFinding"])',
    '    nr_count = len(findings["Not_Reviewed"])',
    '    na_count = len(findings["Not_Applicable"])',
    '    ',
    '    # Count by severity',
    '    cat1_open = len([f for f in findings["Open"] if f["severity"] == "high"])',
    '    cat2_open = len([f for f in findings["Open"] if f["severity"] == "medium"])',
    '    cat3_open = len([f for f in findings["Open"] if f["severity"] == "low"])',
    '    ',
    '    compliance_pct = (naf_count * 100 // total) if total > 0 else 0',
    '    ',
    '    report = []',
    '    report.append("=" * 60)',
    '    report.append("  IronShield Defense - STIG Compliance Report")',
    '    report.append("=" * 60)',
    '    report.append(f"  Generated: {datetime.now().strftime(\\"%Y-%m-%d %H:%M:%S\\")}")',
    '    report.append(f"  System:    {hostname} ({host_ip})")',
    '    report.append(f"  Checklist: {os.path.basename(ckl_path)}")',
    '    report.append("")',
    '    report.append("  --- Executive Summary ---")',
    '    report.append(f"  Total Checks:      {total}")',
    '    report.append(f"  Not a Finding:     {naf_count}")',
    '    report.append(f"  Open (Findings):   {open_count}")',
    '    report.append(f"  Not Reviewed:      {nr_count}")',
    '    report.append(f"  Not Applicable:    {na_count}")',
    '    report.append(f"  Compliance Rate:   {compliance_pct}%")',
    '    report.append("")',
    '    report.append("  --- Open Findings by Severity ---")',
    '    report.append(f"  CAT I  (High):   {cat1_open}")',
    '    report.append(f"  CAT II (Medium): {cat2_open}")',
    '    report.append(f"  CAT III (Low):   {cat3_open}")',
    '    report.append("")',
    '    ',
    '    if cat1_open > 0:',
    '        report.append("  !!! WARNING: CAT I findings exist !!!")',
    '        report.append("  ATO cannot be granted with open CAT I findings.")',
    '        report.append("  Immediate remediation required.")',
    '        report.append("")',
    '        report.append("  --- CAT I Open Findings ---")',
    '        for f in findings["Open"]:',
    '            if f["severity"] == "high":',
    '                report.append(f"    {f[\\\"stig_id\\\"]:20s} {f[\\\"title\\\"][:60]}")',
    '        report.append("")',
    '    ',
    '    report.append("=" * 60)',
    '    ',
    '    report_text = "\\n".join(report)',
    '    print(report_text)',
    '    ',
    '    with open(output_path, "w") as f:',
    '        f.write(report_text)',
    '    print(f"\\nReport saved to: {output_path}")',
    '',
    '',
    'if __name__ == "__main__":',
    '    if len(sys.argv) < 2:',
    '        print("Usage: generate_report.py <checklist.ckl> [output.txt]")',
    '        sys.exit(1)',
    '    ',
    '    ckl = sys.argv[1]',
    '    out = sys.argv[2] if len(sys.argv) > 2 else ckl.replace(".ckl", "_report.txt")',
    '    generate_report(ckl, out)',
    'PYEOF',
    '',
    'chmod +x ~/ironshield-stig/scripts/generate_report.py',
    '',
    '# Generate the report',
    'python3 ~/ironshield-stig/scripts/generate_report.py \\',
    '    ~/ironshield-stig/checklists/ironshield-ubuntu-01_Ubuntu22-04_STIG.ckl \\',
    '    ~/ironshield-stig/reports/compliance_report.txt',
    ])

    db.expected_output([
    '============================================================',
    '  IronShield Defense - STIG Compliance Report',
    '============================================================',
    '  Generated: 2026-03-15 11:00:00',
    '  System:    ironshield-ubuntu-01 (10.10.50.101)',
    '  Checklist: ironshield-ubuntu-01_Ubuntu22-04_STIG.ckl',
    '',
    '  --- Executive Summary ---',
    '  Total Checks:      267',
    '  Not a Finding:     42',
    '  Open (Findings):   189',
    '  Not Reviewed:      24',
    '  Not Applicable:    12',
    '  Compliance Rate:   15%',
    '',
    '  --- Open Findings by Severity ---',
    '  CAT I  (High):   12',
    '  CAT II (Medium): 156',
    '  CAT III (Low):   21',
    '',
    '  !!! WARNING: CAT I findings exist !!!',
    '  ATO cannot be granted with open CAT I findings.',
    '  Immediate remediation required.',
    '',
    '  --- CAT I Open Findings ---',
    '    UBTU-22-010010       Ubuntu 22.04 LTS must not have the telnet package i',
    '    UBTU-22-010020       Ubuntu 22.04 LTS must use strong authenticators in e',
    '    ...',
    '',
    '============================================================',
    '',
    'Report saved to: /home/issm/ironshield-stig/reports/compliance_report.txt',
    ])

    db.action_box('Generate the compliance report from your checklist. Review the CAT I findings list and plan your remediation priority order.')

    db.checkpoint('You have generated a formal compliance report showing the system compliance posture with breakdowns by severity category.')

    db.summary_list([
    'Exported a findings report from STIG Viewer',
    'Created a Python script to parse CKL files and generate executive summaries',
    'Generated a compliance report with severity breakdowns',
    'Identified CAT I findings requiring immediate remediation',
    ])

    # =====================================================================
    # SECTION 10 — Commit Artifacts and Review
    # =====================================================================
    db.h1('10. Commit Artifacts and Final Review')

    db.para(
    'With the initial assessment complete, commit all artifacts to version control and perform a '
    'final review of the STIG compliance workflow you have established.'
    )

    db.h2('Step 1 \u2014 Commit All STIG Artifacts')
    db.code_block([
    'cd ~/ironshield-stig',
    '',
    '# Add all artifacts (excluding large binary files)',
    'echo "stig-library/*.zip" >> .gitignore',
    'echo "tools/" >> .gitignore',
    'echo "*.jar" >> .gitignore',
    '',
    'git add .gitignore',
    'git add checklists/',
    'git add scan-results/',
    'git add reports/',
    'git add scripts/',
    '',
    'git commit -m "Initial STIG assessment: Ubuntu 22.04 baseline scan',
    '',
    '- Created blank checklist for ironshield-ubuntu-01',
    '- Ran initial SCC/OpenSCAP automated scan',
    '- Imported results into STIG Viewer',
    '- Generated compliance report (15% baseline)',
    '- 12 CAT I findings identified for immediate remediation"',
    ])

    db.expected_output([
    '[main abc1234] Initial STIG assessment: Ubuntu 22.04 baseline scan',
    ' 8 files changed, 2450 insertions(+)',
    ' create mode 100644 .gitignore',
    ' create mode 100644 checklists/ironshield-ubuntu-01_Ubuntu22-04_STIG.ckl',
    ' create mode 100644 reports/compliance_report.txt',
    ' create mode 100755 scripts/extract_cat1.sh',
    ' create mode 100755 scripts/findings_dashboard.sh',
    ' create mode 100755 scripts/generate_report.py',
    ' create mode 100755 scripts/scan_summary.sh',
    ])

    db.h2('Step 2 \u2014 Final Review: STIG Compliance Workflow')
    db.para('Review the end-to-end workflow you established in this project:')

    db.add_table(
    ['Step', 'Tool', 'Output'],
    [
    ['1. Download STIGs', 'DISA Cyber Exchange', 'STIG Library (XCCDF files)'],
    ['2. Create Checklist', 'STIG Viewer', 'Blank .ckl file with system info'],
    ['3. Automated Scan', 'SCC / OpenSCAP', 'XCCDF results + HTML report'],
    ['4. Import Results', 'STIG Viewer', 'Populated checklist (auto findings)'],
    ['5. Manual Review', 'ISSM evaluation', 'Completed checklist (all findings)'],
    ['6. Generate Report', 'STIG Viewer / Script', 'Compliance report for AO'],
    ['7. Remediate', 'System admin work', 'Updated system configuration'],
    ['8. Rescan', 'SCC / OpenSCAP', 'Verify remediation success'],
    ],
    )

    db.incident_ref('In 2022, CISA issued Binding Operational Directive 23-01 requiring federal agencies to maintain asset inventories with vulnerability enumeration. STIG scanning directly satisfies this requirement by providing structured, machine-readable vulnerability data for every system in the boundary.')

    db.production_note('In enterprise environments, this workflow runs continuously (not just once). Quarterly STIG updates from DISA require re-scanning with the latest benchmarks. The continuous monitoring plan in the system security plan (SSP) defines the scanning frequency and reporting cadence.')

    # =====================================================================
    # BEST PRACTICE NOTES
    # =====================================================================
    db.h1('Best Practice Notes')

    db.h2('Common STIG Mistakes to Avoid')
    db.numbered('Marking findings as "Not Applicable" without documented justification')
    db.numbered('Running automated scans only \u2014 manual checks are equally important')
    db.numbered('Using outdated STIG versions (quarterly updates add and modify checks)')
    db.numbered('Not tracking checklist versions in version control')
    db.numbered('Confusing "prohibit-password" with "no" for SSH root login')
    db.numbered('Failing to document compensating controls when full compliance is not possible')

    db.h2('STIG Workflow Quick Reference')
    db.add_table(
    ['Phase', 'Frequency', 'Owner', 'Deliverable'],
    [
    ['STIG Library Update', 'Quarterly', 'ISSM', 'Updated XCCDF benchmarks'],
    ['Automated Scan', 'Monthly minimum', 'ISSO/Admin', 'Scan results (XCCDF)'],
    ['Manual Review', 'Quarterly', 'ISSM', 'Completed checklist (.ckl)'],
    ['Compliance Report', 'Quarterly', 'ISSM', 'AO briefing / POA&M update'],
    ['Remediation', 'Ongoing', 'System Admin', 'Configuration changes'],
    ['Re-scan (verification)', 'After remediation', 'ISSO', 'Updated scan results'],
    ],
    )

    # =====================================================================
    # PROJECT COMPLETE
    # =====================================================================
    db.h1('Project Complete')

    db.para(
    'Congratulations! You have established the STIG compliance foundation for IronShield Defense. '
    'You now have a working toolchain (STIG Viewer, SCC, OpenSCAP), understand the STIG structure '
    'and severity classifications, and can execute the full assessment workflow from scan to report.'
    )

    db.para('Key deliverables from this project:')
    db.bullet('STIG Viewer installed and configured for checklist management')
    db.bullet('SCC and OpenSCAP installed for automated SCAP scanning')
    db.bullet('Blank checklist created with accurate system information')
    db.bullet('First automated scan completed establishing 15% compliance baseline')
    db.bullet('Scan results imported and reconciled with manual verification')
    db.bullet('Findings dashboard and compliance report scripts created')
    db.bullet('All artifacts committed to version-controlled repository')

    db.para('')
    db.note('\U0001f512', 'Next module: Module 3.2 \u2014 Operating System STIGs. You will take the findings from this baseline scan and systematically remediate them by applying the Windows Server and RHEL 9 STIGs using GPOs and Ansible automation.')

    # =====================================================================
    # NIST CONTROLS
    # =====================================================================
    db.nist_table([
        ('CM-6', 'Configuration baseline validation'),
        ('CM-2', 'STIG baseline documentation'),
        ('RA-5', 'Automated vulnerability scanning'),
        ('CA-7', 'Continuous monitoring setup'),
    ])

    # =====================================================================
    # SAVE
    # =====================================================================
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    db.save(
        os.path.join(base, 'docx', '3.1_STIG-Fundamentals-Project.docx'),
        os.path.join(base, 'markdown', '3.1_STIG-Fundamentals-Project.md'),
    )


if __name__ == '__main__':
    generate()
