"""
Generates Module 3.2 — Operating System STIGs
Cybersecurity Engineer & Architect Training Protocol
"""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from docx_helper import DocumentBuilder


def generate():
    db = DocumentBuilder()

    db.add_title('Operating System STIGs')
    db.para('Module 3.2 \u2014 Cybersecurity Engineer & Architect Training Protocol | Phase 3: STIG Implementation')
    db.add_empty()

    # ── Project Overview ─────────────────────────────────────────────────
    db.h1('Project Overview')

    db.h2('Scenario')
    db.para(
    'IronShield Defense has two primary server platforms in its authorization boundary: Windows Server '
    '2022 (running Active Directory, file services, and internal web applications) and Red Hat Enterprise '
    'Linux 9 (running database servers and application backends). The baseline STIG scan from Module 3.1 '
    'revealed that neither platform meets DISA STIG requirements. The AO has mandated that all CAT I '
    'findings be remediated within 14 days and all CAT II findings within 90 days. As the ISSM, you must '
    'harden both operating systems to STIG compliance, produce completed checklists for each, and document '
    'any compensating controls where full compliance is not achievable due to mission requirements.'
    )

    db.h2('Our Solution')
    db.para(
    'You will apply the Windows Server 2022 STIG using Group Policy Objects (GPOs) for automated, '
    'repeatable configuration enforcement. For RHEL 9, you will use the DISA-provided Ansible STIG '
    'content to automate hardening at scale. After applying the STIGs, you will scan both systems with '
    'SCC, remediate remaining findings manually, document compensating controls for checks that cannot '
    'be fully satisfied, and produce completed checklists ready for AO review.'
    )

    db.h2('About the Project')
    db.bullet('Environment: Windows Server 2022 VM, RHEL 9 VM (both fresh installs)')
    db.bullet('Tools: Group Policy Management Console, Ansible, SCC, STIG Viewer, OpenSCAP')
    db.bullet('Difficulty: Intermediate')
    db.bullet('Focus: OS hardening, GPO-based enforcement, Ansible automation, compensating controls')
    db.bullet('Prerequisites: Module 3.1 (STIG Fundamentals), Module 1.1 (Linux Admin)')

    db.h2('Steps To Be Performed')
    db.numbered('Set up Windows Server 2022 and RHEL 9 lab VMs')
    db.numbered('Download and import the Windows Server 2022 STIG GPO templates')
    db.numbered('Apply Windows STIG settings via Group Policy Objects')
    db.numbered('Scan Windows Server with SCC and review findings')
    db.numbered('Install Ansible and download DISA RHEL 9 STIG Ansible content')
    db.numbered('Apply the RHEL 9 STIG using Ansible playbooks')
    db.numbered('Scan RHEL 9 with SCC/OpenSCAP and review findings')
    db.numbered('Remediate remaining CAT I and CAT II findings on both systems')
    db.numbered('Document compensating controls for non-compliant checks')
    db.numbered('Produce completed checklists and final compliance reports')

    db.h2('Tools & Technologies Used')
    db.add_table(
    ['Tool / Technology', 'Purpose'],
    [
    ['Windows Server 2022', 'Target system for Windows STIG hardening'],
    ['RHEL 9 (Red Hat Enterprise Linux)', 'Target system for Linux STIG hardening'],
    ['Group Policy Management Console', 'Windows GPO creation and enforcement'],
    ['DISA STIG GPO templates', 'Pre-built GPO settings for Windows STIG compliance'],
    ['Ansible 2.x', 'Automation engine for RHEL STIG application'],
    ['DISA RHEL 9 STIG Ansible content', 'Official Ansible roles for RHEL 9 STIG'],
    ['SCAP Compliance Checker (SCC)', 'Automated SCAP scanning for both platforms'],
    ['OpenSCAP (oscap)', 'Open-source SCAP scanner for RHEL'],
    ['STIG Viewer 2.x', 'Checklist management and findings documentation'],
    ],
    )

    db.h2('Estimated Time & Cost')
    db.add_table(
    ['Item', 'Detail'],
    [
    ['Estimated Time', '5 hours'],
    ['Compute Cost', 'Free (local VMs)'],
    ['Software Licenses', 'RHEL 9 Developer Subscription (free), Windows Server eval'],
    ['Cloud Services', 'None required'],
    ],
    )

    db.h2('Lab Architecture')
    db.code_block([
    '+------------------------------------------------------------------------+',
    '|         IronShield Defense \u2014 OS STIG Hardening Lab                      |',
    '+------------------------------------------------------------------------+',
    '|                                                                        |',
    '|  [Management Workstation]          [Target: Windows Server 2022]       |',
    '|  - STIG Viewer                     - Active Directory DC              |',
    '|  - Ansible control node            - GPO enforcement                  |',
    '|  - SCC scanner                     - IP: 10.10.50.10                  |',
    '|  - IP: 10.10.50.5                  - Hostname: IS-WIN-DC01            |',
    '|       |                                    |                           |',
    '|       +------------- LAN (10.10.50.0/24) --+----------+               |',
    '|                                                       |               |',
    '|                                            [Target: RHEL 9]           |',
    '|                                            - Database server          |',
    '|                                            - Ansible managed          |',
    '|                                            - IP: 10.10.50.20          |',
    '|                                            - Hostname: IS-RHEL-DB01   |',
    '|                                                                        |',
    '+------------------------------------------------------------------------+',
    ])

    db.h2('Portfolio & Git Repository')
    db.para(
    'Continue using the ironshield-stig repository from Module 3.1. Create subdirectories for '
    'each operating system platform.'
    )
    db.code_block([
    'cd ~/ironshield-stig',
    'mkdir -p checklists/{windows,rhel}',
    'mkdir -p scan-results/{windows,rhel}',
    'mkdir -p remediation/{windows-gpo,rhel-ansible}',
    'mkdir -p reports/{windows,rhel}',
    ])

    db.h2('Final Result')
    db.para(
    'By the end of this project, both Windows Server 2022 and RHEL 9 will be hardened to STIG '
    'compliance. You will have completed checklists for each system, documented compensating controls '
    'where needed, and produced compliance reports showing 85%+ compliance on both platforms.'
    )

    # =====================================================================
    # SECTION 1 — Windows Server 2022 STIG via GPO
    # =====================================================================
    db.h1('1. Set Up Windows Server 2022 Lab Environment')

    db.para(
    'Windows Server STIGs are typically applied through Group Policy Objects (GPOs) in an Active '
    'Directory environment. DISA provides pre-configured GPO backups that map directly to STIG '
    'requirements, making bulk application straightforward. You will import these GPO templates, '
    'link them to the appropriate Organizational Unit (OU), and verify enforcement.'
    )

    db.h2('Step 1 \u2014 Prepare the Windows Server VM')
    db.code_block([
    '# PowerShell - Verify Windows Server version',
    'Get-ComputerInfo | Select-Object WindowsProductName, WindowsVersion, OsBuildNumber',
    '',
    '# Rename the computer to match IronShield naming convention',
    'Rename-Computer -NewName "IS-WIN-DC01" -Restart',
    '',
    '# After restart, verify hostname',
    'hostname',
    ], lang='powershell')

    db.expected_output([
    'WindowsProductName    WindowsVersion    OsBuildNumber',
    '-------------------   ---------------   -------------',
    'Windows Server 2022   21H2              20348',
    '',
    'IS-WIN-DC01',
    ])

    db.h2('Step 2 \u2014 Install Active Directory (if not already installed)')
    db.code_block([
    '# PowerShell - Install AD Domain Services',
    'Install-WindowsFeature -Name AD-Domain-Services -IncludeManagementTools',
    '',
    '# Promote to Domain Controller',
    'Install-ADDSForest `',
    '    -DomainName "ironshield.local" `',
    '    -DomainNetBIOSName "IRONSHIELD" `',
    '    -InstallDns:$true `',
    '    -SafeModeAdministratorPassword (ConvertTo-SecureString "P@ssw0rd!STIG2026" -AsPlainText -Force) `',
    '    -Force:$true',
    '',
    '# Server will restart automatically after promotion',
    ], lang='powershell')

    db.expected_output([
    'Success Restart Needed Exit Code      Feature Result',
    '------- -------------- ---------      --------------',
    'True    Yes            SuccessRest... {Active Directory Domain Services, Gr...',
    '',
    'WARNING: Windows automatic restarting in 30 seconds...',
    ])

    db.note('\U0001f4cc', 'In a production environment, the Domain Controller STIG is separate from the Member Server STIG. Domain Controllers have additional requirements around Kerberos, NTDS, and replication security. For this lab, we apply the DC STIG since we promoted the server.')

    db.checkpoint('Windows Server 2022 is installed, promoted to a Domain Controller for ironshield.local, and accessible via RDP or console.')

    # =====================================================================
    # SECTION 2 — Import and Apply Windows STIG GPO
    # =====================================================================
    db.h1('2. Import and Apply Windows Server STIG via GPO')

    db.h2('Step 1 \u2014 Download the STIG GPO Package')
    db.code_block([
    '# Download from DISA Cyber Exchange:',
    '# https://public.cyber.mil/stigs/gpo/',
    '#',
    '# File: U_STIG_GPO_Package_Month_Year.zip',
    '# Contains pre-configured GPO backups for:',
    '#   - Windows Server 2022 (DC and Member Server)',
    '#   - Windows 11',
    '#   - Internet Explorer 11',
    '#   - Windows Firewall',
    '#   - Windows Defender Antivirus',
    '',
    '# PowerShell - Extract the GPO package',
    'New-Item -ItemType Directory -Path C:\\STIG-GPO -Force',
    'Expand-Archive -Path "$env:USERPROFILE\\Downloads\\U_STIG_GPO_Package_*.zip" `',
    '    -DestinationPath C:\\STIG-GPO -Force',
    '',
    '# List available GPO backups',
    'Get-ChildItem C:\\STIG-GPO -Recurse -Filter "bkupInfo.xml" |',
    '    Select-Object DirectoryName | Format-Table -AutoSize',
    ], lang='powershell')

    db.expected_output([
    'DirectoryName',
    '-------------',
    'C:\\STIG-GPO\\DoD Windows Server 2022 DC STIG Computer v2r1',
    'C:\\STIG-GPO\\DoD Windows Server 2022 DC STIG User v2r1',
    'C:\\STIG-GPO\\DoD Windows Server 2022 MS STIG Computer v2r1',
    'C:\\STIG-GPO\\DoD Windows Server 2022 MS STIG User v2r1',
    'C:\\STIG-GPO\\DoD Windows Firewall STIG v2r2',
    'C:\\STIG-GPO\\DoD Windows Defender Antivirus STIG v2r5',
    'C:\\STIG-GPO\\DoD Internet Explorer 11 STIG v2r5',
    ])

    db.h2('Step 2 \u2014 Import the GPO Backups')
    db.code_block([
    '# PowerShell - Import the Domain Controller STIG GPOs',
    '',
    '# Import Computer Configuration GPO',
    'Import-GPO -BackupGpoName "DoD Windows Server 2022 DC STIG Computer v2r1" `',
    '    -Path "C:\\STIG-GPO" `',
    '    -TargetName "IronShield - WS2022 DC STIG Computer" `',
    '    -CreateIfNeeded',
    '',
    '# Import User Configuration GPO',
    'Import-GPO -BackupGpoName "DoD Windows Server 2022 DC STIG User v2r1" `',
    '    -Path "C:\\STIG-GPO" `',
    '    -TargetName "IronShield - WS2022 DC STIG User" `',
    '    -CreateIfNeeded',
    '',
    '# Import Windows Firewall STIG GPO',
    'Import-GPO -BackupGpoName "DoD Windows Firewall STIG v2r2" `',
    '    -Path "C:\\STIG-GPO" `',
    '    -TargetName "IronShield - Windows Firewall STIG" `',
    '    -CreateIfNeeded',
    '',
    '# Import Windows Defender STIG GPO',
    'Import-GPO -BackupGpoName "DoD Windows Defender Antivirus STIG v2r5" `',
    '    -Path "C:\\STIG-GPO" `',
    '    -TargetName "IronShield - Defender STIG" `',
    '    -CreateIfNeeded',
    '',
    '# Verify all GPOs imported',
    'Get-GPO -All | Where-Object { $_.DisplayName -like "IronShield*" } |',
    '    Format-Table DisplayName, CreationTime, GpoStatus -AutoSize',
    ], lang='powershell')

    db.expected_output([
    'DisplayName                              CreationTime         GpoStatus',
    '-----------                              ------------         ---------',
    'IronShield - WS2022 DC STIG Computer    3/15/2026 10:15 AM   AllSettingsEnabled',
    'IronShield - WS2022 DC STIG User        3/15/2026 10:15 AM   AllSettingsEnabled',
    'IronShield - Windows Firewall STIG      3/15/2026 10:16 AM   AllSettingsEnabled',
    'IronShield - Defender STIG              3/15/2026 10:16 AM   AllSettingsEnabled',
    ])

    db.h2('Step 3 \u2014 Link GPOs to the Domain Controllers OU')
    db.code_block([
    '# PowerShell - Link GPOs to the Domain Controllers OU',
    '$dc_ou = "OU=Domain Controllers,DC=ironshield,DC=local"',
    '',
    'New-GPLink -Name "IronShield - WS2022 DC STIG Computer" `',
    '    -Target $dc_ou -Enforced Yes',
    '',
    'New-GPLink -Name "IronShield - WS2022 DC STIG User" `',
    '    -Target $dc_ou -Enforced Yes',
    '',
    'New-GPLink -Name "IronShield - Windows Firewall STIG" `',
    '    -Target $dc_ou -Enforced Yes',
    '',
    'New-GPLink -Name "IronShield - Defender STIG" `',
    '    -Target $dc_ou -Enforced Yes',
    '',
    '# Verify GPO links',
    'Get-GPInheritance -Target $dc_ou |',
    '    Select-Object -ExpandProperty GpoLinks |',
    '    Format-Table DisplayName, Enforced, Order -AutoSize',
    ], lang='powershell')

    db.expected_output([
    'DisplayName                              Enforced  Order',
    '-----------                              --------  -----',
    'IronShield - WS2022 DC STIG Computer    Yes       1',
    'IronShield - WS2022 DC STIG User        Yes       2',
    'IronShield - Windows Firewall STIG      Yes       3',
    'IronShield - Defender STIG              Yes       4',
    'Default Domain Controllers Policy        No        5',
    ])

    db.h2('Step 4 \u2014 Force GPO Application and Verify')
    db.code_block([
    '# PowerShell - Force GPO update',
    'gpupdate /force',
    '',
    '# Verify applied GPOs',
    'gpresult /r',
    '',
    '# Check specific STIG settings are applied',
    '# Example: Password policy',
    'net accounts',
    '',
    '# Example: Audit policy',
    'auditpol /get /category:*',
    ], lang='powershell')

    db.expected_output([
    'Updating policy...',
    '',
    'Computer Policy update has completed successfully.',
    'User Policy update has completed successfully.',
    '',
    '--- net accounts output ---',
    'Minimum password length:        15',
    'Maximum password age (days):     60',
    'Minimum password age (days):     1',
    'Password history length:         24',
    'Lockout threshold:               3',
    'Lockout duration (minutes):      15',
    'Lockout observation window:      15',
    ])

    db.h2('Step 5 \u2014 Examine Key Windows STIG Settings Applied by GPO')
    db.para('The GPO configures hundreds of settings. Here are the most critical ones:')

    db.add_table(
    ['STIG Check', 'Setting', 'GPO Value', 'CAT'],
    [
    ['Account Lockout Threshold', 'Interactive logon: lockout threshold', '3 attempts', 'CAT II'],
    ['Password Minimum Length', 'Minimum password length', '15 characters', 'CAT II'],
    ['Password Complexity', 'Password must meet complexity', 'Enabled', 'CAT II'],
    ['Audit Logon Events', 'Audit account logon events', 'Success, Failure', 'CAT II'],
    ['SMBv1 Disabled', 'Configure SMB v1 client/server', 'Disabled', 'CAT I'],
    ['TLS 1.2 Required', 'System cryptography: TLS versions', 'TLS 1.2 only', 'CAT I'],
    ['LAN Manager Hash', 'Network security: LAN Manager auth', 'NTLMv2 only', 'CAT I'],
    ['Remote Desktop NLA', 'Network Level Authentication', 'Required', 'CAT II'],
    ['PowerShell Logging', 'Script block logging', 'Enabled', 'CAT II'],
    ['Credential Guard', 'Virtualization Based Security', 'Enabled', 'CAT II'],
    ],
    )

    db.code_block([
    '# PowerShell - Verify critical STIG settings',
    '',
    '# Check SMBv1 is disabled (CAT I)',
    'Get-SmbServerConfiguration | Select-Object EnableSMB1Protocol',
    '',
    '# Check TLS configuration',
    'Get-ItemProperty -Path "HKLM:\\SYSTEM\\CurrentControlSet\\Control\\SecurityProviders\\SCHANNEL\\Protocols\\TLS 1.0\\Server" -Name Enabled -ErrorAction SilentlyContinue',
    'Get-ItemProperty -Path "HKLM:\\SYSTEM\\CurrentControlSet\\Control\\SecurityProviders\\SCHANNEL\\Protocols\\TLS 1.2\\Server" -Name Enabled -ErrorAction SilentlyContinue',
    '',
    '# Check LAN Manager authentication level',
    'Get-ItemProperty -Path "HKLM:\\SYSTEM\\CurrentControlSet\\Control\\Lsa" -Name LmCompatibilityLevel',
    '',
    '# Check PowerShell script block logging',
    'Get-ItemProperty -Path "HKLM:\\SOFTWARE\\Policies\\Microsoft\\Windows\\PowerShell\\ScriptBlockLogging" -Name EnableScriptBlockLogging',
    ], lang='powershell')

    db.expected_output([
    'EnableSMB1Protocol',
    '------------------',
    'False',
    '',
    'Enabled : 0    <-- TLS 1.0 disabled',
    'Enabled : 1    <-- TLS 1.2 enabled',
    '',
    'LmCompatibilityLevel : 5    <-- NTLMv2 responses only',
    '',
    'EnableScriptBlockLogging : 1    <-- Script block logging enabled',
    ])

    db.incident_ref('The WannaCry ransomware (2017) exploited SMBv1 vulnerabilities, crippling hospitals and organizations worldwide. Disabling SMBv1 is a CAT I STIG requirement specifically because of this attack vector. The STIG GPO enforces this automatically.')

    db.action_box('Apply all four STIG GPOs to your Domain Controller. Run gpupdate /force and verify that password policy, audit policy, and SMBv1 settings match STIG requirements.')

    db.checkpoint('Windows Server STIG GPOs are imported, linked to the DC OU, and enforced. Key settings (SMBv1 disabled, TLS 1.2, NTLMv2, password policy) are verified.')

    db.summary_list([
    'Downloaded DISA STIG GPO templates for Windows Server 2022',
    'Imported GPO backups for DC Computer, DC User, Firewall, and Defender STIGs',
    'Linked GPOs to the Domain Controllers OU with enforcement enabled',
    'Verified critical STIG settings: SMBv1, TLS, LM auth, password policy, audit policy',
    ])

    # =====================================================================
    # SECTION 3 — Scan Windows Server and Remediate
    # =====================================================================
    db.h1('3. Scan Windows Server with SCC and Remediate Findings')

    db.para(
    'With the STIG GPOs applied, run an SCC scan to measure compliance and identify any remaining '
    'findings that the GPOs did not address. GPOs cover most Computer Configuration and User '
    'Configuration settings, but some checks require manual actions (local policy, IIS, services).'
    )

    db.h2('Step 1 \u2014 Install and Run SCC on Windows')
    db.code_block([
    '# PowerShell - Install SCC (downloaded from public.cyber.mil)',
    'Start-Process msiexec.exe -ArgumentList "/i C:\\Users\\Administrator\\Downloads\\SCC_5.9_Windows.msi /quiet" -Wait',
    '',
    '# Run SCC in command-line mode',
    '& "C:\\Program Files\\SCC\\cscc.exe" -u',
    '',
    '# Results saved to C:\\Users\\Administrator\\SCC\\Sessions\\',
    'Get-ChildItem "C:\\Users\\Administrator\\SCC\\Sessions\\" -Recurse -Filter "*.html"',
    ], lang='powershell')

    db.expected_output([
    'SCAP Compliance Checker (SCC) version 5.9',
    'Starting unattended scan...',
    '',
    'Scanning host: IS-WIN-DC01',
    'Benchmark: Microsoft Windows Server 2022 STIG - Ver 2, Rel 1',
    '',
    'Processing XCCDF rules... [============================] 100%',
    'Total rules processed: 298',
    '  Pass:     231',
    '  Fail:      47',
    '  Error:      2',
    '  Not Applicable: 8',
    '  Not Checked:   10',
    '',
    'Results saved to: C:\\Users\\Administrator\\SCC\\Sessions\\2026-03-15_110000\\',
    ])

    db.para(
    'After applying the STIG GPOs, compliance should jump from ~20% (baseline) to ~77% (post-GPO). '
    'The remaining ~47 failures are checks that require manual remediation beyond GPO settings.'
    )

    db.h2('Step 2 \u2014 Remediate Remaining CAT I Findings')
    db.para('Identify and fix any remaining CAT I findings:')

    db.code_block([
    '# PowerShell - Example CAT I: Remove Print Spooler service on DC',
    '# STIG ID: WN22-DC-000010',
    '# The Print Spooler service is a known attack vector (PrintNightmare)',
    '',
    'Get-Service -Name Spooler',
    'Stop-Service -Name Spooler -Force',
    'Set-Service -Name Spooler -StartupType Disabled',
    '',
    '# Verify',
    'Get-Service -Name Spooler | Select-Object Status, StartType',
    ], lang='powershell')

    db.expected_output([
    'Status   StartType',
    '------   ---------',
    'Stopped  Disabled',
    ])

    db.code_block([
    '# PowerShell - Example CAT I: Ensure FIPS mode is enabled',
    '# STIG ID: WN22-SO-000370',
    '',
    '# Check current FIPS status',
    'Get-ItemProperty "HKLM:\\SYSTEM\\CurrentControlSet\\Control\\Lsa\\FIPSAlgorithmPolicy" -Name Enabled',
    '',
    '# Enable FIPS if not already enabled',
    'Set-ItemProperty "HKLM:\\SYSTEM\\CurrentControlSet\\Control\\Lsa\\FIPSAlgorithmPolicy" -Name Enabled -Value 1',
    '',
    '# Verify',
    'Get-ItemProperty "HKLM:\\SYSTEM\\CurrentControlSet\\Control\\Lsa\\FIPSAlgorithmPolicy" -Name Enabled',
    ], lang='powershell')

    db.expected_output([
    'Enabled : 1',
    ])

    db.note('\U0001f4cc', 'Enabling FIPS mode can break some third-party applications that use non-FIPS-compliant cryptographic algorithms. Test in a lab environment first. If FIPS breaks a mission-critical application, document a compensating control.')

    db.h2('Step 3 \u2014 Remediate CAT II Findings')
    db.code_block([
    '# PowerShell - Example: Configure Event Log size requirements',
    '# STIG ID: WN22-AU-000030 through WN22-AU-000060',
    '',
    '# Application Log: minimum 32768 KB',
    'wevtutil sl Application /ms:32768000',
    '',
    '# Security Log: minimum 1024000 KB (1 GB)',
    'wevtutil sl Security /ms:1024000000',
    '',
    '# System Log: minimum 32768 KB',
    'wevtutil sl System /ms:32768000',
    '',
    '# Verify log sizes',
    'Get-WinEvent -ListLog Application,Security,System |',
    '    Format-Table LogName, MaximumSizeInBytes -AutoSize',
    ], lang='powershell')

    db.expected_output([
    'LogName      MaximumSizeInBytes',
    '-------      ------------------',
    'Application           33554432',
    'Security            1048576000',
    'System                33554432',
    ])

    db.code_block([
    '# PowerShell - Example: Disable unnecessary services',
    '# STIG ID: WN22-00-000190 (Fax service)',
    '# STIG ID: WN22-00-000200 (Peer Networking services)',
    '',
    '$services_to_disable = @(',
    '    "Fax",',
    '    "p2psvc",',
    '    "p2pimsvc",',
    '    "PNRPsvc",',
    '    "PNRPAutoReg",',
    '    "IISADMIN",',
    '    "W3SVC",',
    '    "FTPSVC",',
    '    "TlntSvr",',
    '    "SNMP"',
    ')',
    '',
    'foreach ($svc in $services_to_disable) {',
    '    $service = Get-Service -Name $svc -ErrorAction SilentlyContinue',
    '    if ($service) {',
    '        Stop-Service -Name $svc -Force -ErrorAction SilentlyContinue',
    '        Set-Service -Name $svc -StartupType Disabled',
    '        Write-Host "Disabled: $svc"',
    '    } else {',
    '        Write-Host "Not installed: $svc (N/A)"',
    '    }',
    '}',
    ], lang='powershell')

    db.expected_output([
    'Disabled: Fax',
    'Not installed: p2psvc (N/A)',
    'Not installed: p2pimsvc (N/A)',
    'Not installed: PNRPsvc (N/A)',
    'Not installed: PNRPAutoReg (N/A)',
    'Not installed: IISADMIN (N/A)',
    'Not installed: W3SVC (N/A)',
    'Not installed: FTPSVC (N/A)',
    'Not installed: TlntSvr (N/A)',
    'Not installed: SNMP (N/A)',
    ])

    db.production_note('In production, services are disabled through GPO preferences (Computer Configuration > Preferences > Control Panel Settings > Services). This ensures the setting is re-applied if someone manually re-enables a service.')

    db.h2('Step 4 \u2014 Rescan After Remediation')
    db.code_block([
    '# PowerShell - Run SCC again after remediation',
    '& "C:\\Program Files\\SCC\\cscc.exe" -u',
    '',
    '# Compare before and after',
    'Write-Host "=== Pre-Remediation ==="',
    'Write-Host "Pass: 231 / Fail: 47 / Total: 298"',
    'Write-Host ""',
    'Write-Host "=== Post-Remediation ==="',
    '# Parse the latest results...',
    ], lang='powershell')

    db.expected_output([
    '=== Pre-Remediation ===',
    'Pass: 231 / Fail: 47 / Total: 298',
    '',
    '=== Post-Remediation ===',
    'Pass: 271 / Fail: 9 / Total: 298',
    'Compliance: 90.9%',
    ])

    db.action_box('Import the post-remediation SCC results into STIG Viewer. Compare the before and after compliance rates. Document the improvement.')

    db.checkpoint('Windows Server compliance improved from ~77% (post-GPO) to ~91% (post-remediation). Remaining findings require compensating controls.')

    db.summary_list([
    'Scanned Windows Server with SCC post-GPO and identified remaining findings',
    'Remediated CAT I findings: Print Spooler disabled, FIPS enabled',
    'Remediated CAT II findings: event log sizes, unnecessary services disabled',
    'Rescanned and verified compliance improvement to ~91%',
    ])

    # =====================================================================
    # SECTION 4 — RHEL 9 STIG with Ansible
    # =====================================================================
    db.h1('4. Set Up RHEL 9 and Install Ansible')

    db.para(
    'Red Hat Enterprise Linux STIGs are best applied using automation. DISA provides official Ansible '
    'content for RHEL STIGs that can be applied at scale across hundreds of servers. This is the '
    'standard approach in DoD environments with large Linux deployments.'
    )

    db.h2('Step 1 \u2014 Prepare the RHEL 9 VM')
    db.code_block([
    '# Verify RHEL version',
    'cat /etc/redhat-release',
    '',
    '# Set hostname',
    'sudo hostnamectl set-hostname IS-RHEL-DB01',
    '',
    '# Register with Red Hat (developer subscription is free)',
    'sudo subscription-manager register --username=your-rh-account',
    'sudo subscription-manager attach --auto',
    '',
    '# Update all packages',
    'sudo dnf update -y',
    '',
    '# Verify',
    'hostnamectl',
    ])

    db.expected_output([
    'Red Hat Enterprise Linux release 9.3 (Plow)',
    '',
    '   Static hostname: IS-RHEL-DB01',
    '         Icon name: computer-vm',
    '           Chassis: vm',
    '  Operating System: Red Hat Enterprise Linux 9.3 (Plow)',
    '       CPE OS Name: cpe:/o:redhat:enterprise_linux:9::baseos',
    '            Kernel: Linux 5.14.0-362.el9.x86_64',
    ])

    db.h2('Step 2 \u2014 Install Ansible on the Control Node')
    db.code_block([
    '# On the management workstation (or on RHEL itself for local apply)',
    'sudo dnf install -y ansible-core',
    '',
    '# Verify Ansible version',
    'ansible --version',
    '',
    '# Install additional Ansible collections needed',
    'ansible-galaxy collection install ansible.posix',
    'ansible-galaxy collection install community.general',
    ])

    db.expected_output([
    'ansible [core 2.14.9]',
    '  config file = /etc/ansible/ansible.cfg',
    '  configured module search path = [\'/home/issm/.ansible/plugins/modules\']',
    '  ansible python module location = /usr/lib/python3.9/site-packages/ansible',
    '  python version = 3.9.18',
    ])

    db.h2('Step 3 \u2014 Download DISA RHEL 9 STIG Ansible Content')
    db.code_block([
    '# DISA Ansible STIG content is available at:',
    '# https://public.cyber.mil/stigs/supplemental-automation-content/',
    '#',
    '# Download: U_RHEL_9_STIG_Ansible.zip',
    '',
    'mkdir -p ~/ironshield-stig/remediation/rhel-ansible',
    'cd ~/ironshield-stig/remediation/rhel-ansible',
    '',
    '# Extract the Ansible content',
    'unzip ~/Downloads/U_RHEL_9_STIG_Ansible.zip',
    '',
    '# Examine the structure',
    'find . -type f -name "*.yml" | head -20',
    ])

    db.expected_output([
    './rhel9-stig/tasks/main.yml',
    './rhel9-stig/tasks/fix-cat1.yml',
    './rhel9-stig/tasks/fix-cat2.yml',
    './rhel9-stig/tasks/fix-cat3.yml',
    './rhel9-stig/defaults/main.yml',
    './rhel9-stig/handlers/main.yml',
    './rhel9-stig/meta/main.yml',
    './rhel9-stig/vars/main.yml',
    './site.yml',
    './inventory',
    ])

    db.note('\U0001f4cc', 'The DISA Ansible content is structured as an Ansible role with tasks broken out by severity category. The defaults/main.yml file contains toggles for each STIG check, allowing you to selectively enable or disable specific remediations.')

    db.checkpoint('RHEL 9 is installed, Ansible is installed, and the DISA STIG Ansible content is downloaded and extracted.')

    db.summary_list([
    'Set up RHEL 9 VM with proper hostname and subscription',
    'Installed Ansible on the control node',
    'Downloaded and extracted DISA RHEL 9 STIG Ansible content',
    'Examined the Ansible role structure (tasks, defaults, handlers)',
    ])

    # =====================================================================
    # SECTION 5 — Apply RHEL 9 STIG via Ansible
    # =====================================================================
    db.h1('5. Apply RHEL 9 STIG Using Ansible')

    db.h2('Step 1 \u2014 Review and Customize the Variables')
    db.code_block([
    '# Examine the default variables (toggle individual STIG checks)',
    'cat ~/ironshield-stig/remediation/rhel-ansible/rhel9-stig/defaults/main.yml | head -40',
    ])

    db.expected_output([
    '---',
    '# RHEL 9 STIG Ansible Content',
    '# Set any variable to false to skip that remediation',
    '',
    '# CAT I Settings',
    'rhel9_stig_cat1_telnet_remove: true',
    'rhel9_stig_cat1_rsh_remove: true',
    'rhel9_stig_cat1_tftp_remove: true',
    'rhel9_stig_cat1_ftp_remove: true',
    'rhel9_stig_cat1_root_ssh_disable: true',
    'rhel9_stig_cat1_fips_enable: true',
    '',
    '# CAT II Settings',
    'rhel9_stig_cat2_password_minlen: true',
    'rhel9_stig_cat2_password_complexity: true',
    'rhel9_stig_cat2_audit_rules: true',
    'rhel9_stig_cat2_ssh_hardening: true',
    'rhel9_stig_cat2_firewalld_enable: true',
    'rhel9_stig_cat2_aide_configure: true',
    '...',
    ])

    db.h2('Step 2 \u2014 Create the Inventory File')
    db.code_block([
    'cat > ~/ironshield-stig/remediation/rhel-ansible/inventory.yml << \'EOF\'',
    'all:',
    '  hosts:',
    '    IS-RHEL-DB01:',
    '      ansible_host: 10.10.50.20',
    '      ansible_user: issm',
    '      ansible_become: true',
    '      ansible_become_method: sudo',
    '  vars:',
    '    # Override specific STIG settings if needed',
    '    rhel9_stig_cat2_gui_remove: false   # Keep GUI if needed for management',
    'EOF',
    ])

    db.h2('Step 3 \u2014 Create the Playbook')
    db.code_block([
    'cat > ~/ironshield-stig/remediation/rhel-ansible/apply_stig.yml << \'EOF\'',
    '---',
    '# IronShield Defense - RHEL 9 STIG Hardening Playbook',
    '# Applies DISA STIG content to all RHEL 9 servers',
    '',
    '- name: Apply RHEL 9 STIG',
    '  hosts: all',
    '  become: true',
    '  vars:',
    '    backup_configs: true',
    '  ',
    '  pre_tasks:',
    '    - name: Record pre-STIG system state',
    '      ansible.builtin.shell: |',
    '        echo "=== Pre-STIG Snapshot ==="',
    '        echo "Date: $(date)"',
    '        echo "Hostname: $(hostname)"',
    '        echo "Kernel: $(uname -r)"',
    '        echo "Running Services:"',
    '        systemctl list-units --type=service --state=running --no-pager',
    '      register: pre_state',
    '      changed_when: false',
    '    ',
    '    - name: Save pre-STIG state to file',
    '      ansible.builtin.copy:',
    '        content: "{{ pre_state.stdout }}"',
    '        dest: /root/pre-stig-state.txt',
    '        mode: "0600"',
    '  ',
    '  roles:',
    '    - role: rhel9-stig',
    '  ',
    '  post_tasks:',
    '    - name: Record post-STIG system state',
    '      ansible.builtin.shell: |',
    '        echo "=== Post-STIG Snapshot ==="',
    '        echo "Date: $(date)"',
    '        echo "STIG application complete."',
    '      register: post_state',
    '      changed_when: false',
    '    ',
    '    - name: Display summary',
    '      ansible.builtin.debug:',
    '        msg: "RHEL 9 STIG applied successfully to {{ inventory_hostname }}"',
    'EOF',
    ])

    db.h2('Step 4 \u2014 Run the STIG Playbook')
    db.code_block([
    '# Dry run first (check mode)',
    'cd ~/ironshield-stig/remediation/rhel-ansible',
    'ansible-playbook -i inventory.yml apply_stig.yml --check --diff',
    '',
    '# Review the changes that would be made, then apply for real',
    'ansible-playbook -i inventory.yml apply_stig.yml',
    ])

    db.expected_output([
    'PLAY [Apply RHEL 9 STIG] ****************************************************',
    '',
    'TASK [Gathering Facts] *******************************************************',
    'ok: [IS-RHEL-DB01]',
    '',
    'TASK [Record pre-STIG system state] ******************************************',
    'ok: [IS-RHEL-DB01]',
    '',
    'TASK [rhel9-stig : Remove telnet client] *************************************',
    'changed: [IS-RHEL-DB01]',
    '',
    'TASK [rhel9-stig : Remove rsh packages] **************************************',
    'ok: [IS-RHEL-DB01] (already absent)',
    '',
    'TASK [rhel9-stig : Set SSH PermitRootLogin to no] ****************************',
    'changed: [IS-RHEL-DB01]',
    '',
    'TASK [rhel9-stig : Configure password minimum length] ************************',
    'changed: [IS-RHEL-DB01]',
    '',
    'TASK [rhel9-stig : Configure audit rules for privileged commands] *************',
    'changed: [IS-RHEL-DB01]',
    '',
    '...',
    '',
    'PLAY RECAP *******************************************************************',
    'IS-RHEL-DB01    : ok=147   changed=89   unreachable=0   failed=0   skipped=12',
    ])

    db.h2('Step 5 \u2014 Verify Key STIG Settings After Ansible Application')
    db.code_block([
    '# SSH hardening verification',
    'sudo sshd -T | grep -iE "permitrootlogin|protocol|maxauthtries|ciphers|banner"',
    '',
    '# Password policy',
    'grep -E "^(minlen|dcredit|ucredit|lcredit|ocredit)" /etc/security/pwquality.conf',
    '',
    '# Check FIPS mode',
    'fips-mode-setup --check',
    '',
    '# Check firewalld status',
    'sudo systemctl status firewalld --no-pager',
    '',
    '# Check auditd rules',
    'sudo auditctl -l | head -20',
    '',
    '# Check for insecure packages',
    'rpm -qa | grep -iE "telnet|rsh|tftp|ftp" | sort',
    ])

    db.expected_output([
    '# SSH settings:',
    'permitrootlogin no',
    'maxauthtries 3',
    'ciphers aes256-ctr,aes192-ctr,aes128-ctr',
    'banner /etc/issue.net',
    '',
    '# Password policy:',
    'minlen = 15',
    'dcredit = -1',
    'ucredit = -1',
    'lcredit = -1',
    'ocredit = -1',
    '',
    '# FIPS mode:',
    'FIPS mode is enabled.',
    '',
    '# Firewalld:',
    'Active: active (running)',
    '',
    '# Audit rules (sample):',
    '-a always,exit -F arch=b64 -S execve -C uid!=euid -F euid=0 -k setuid',
    '-w /etc/passwd -p wa -k identity',
    '-w /etc/group -p wa -k identity',
    '-w /etc/shadow -p wa -k identity',
    '-w /etc/sudoers -p wa -k actions',
    '',
    '# Insecure packages: (none found)',
    ])

    db.production_note('In production, Ansible STIG playbooks run on a schedule (weekly or after each change window) to detect and remediate configuration drift. Combine with Ansible Tower/AWX for centralized management, RBAC, and audit logging of all STIG remediation activities.')

    db.incident_ref('In 2021, the Hafnium group exploited Exchange Server vulnerabilities on unpatched systems. DISA released emergency STIG updates requiring immediate patching. Organizations with Ansible automation applied the patches across their entire fleet in hours rather than weeks of manual work.')

    db.action_box('Run the Ansible STIG playbook against your RHEL 9 VM. Review the output for any failed tasks and investigate why they failed.')

    db.checkpoint('Ansible STIG playbook ran successfully. Key settings (SSH, passwords, FIPS, firewall, audit) are verified compliant.')

    db.summary_list([
    'Reviewed and customized DISA Ansible STIG variables',
    'Created inventory and playbook files for IronShield RHEL servers',
    'Ran the STIG playbook in check mode first, then applied for real',
    'Verified key STIG settings: SSH, password policy, FIPS, firewall, auditd',
    ])

    # =====================================================================
    # SECTION 6 — Scan RHEL 9 and Remediate
    # =====================================================================
    db.h1('6. Scan RHEL 9 and Remediate Remaining Findings')

    db.h2('Step 1 \u2014 Run OpenSCAP Scan After Ansible Application')
    db.code_block([
    '# Install OpenSCAP on RHEL 9',
    'sudo dnf install -y openscap-scanner scap-security-guide',
    '',
    '# List available profiles',
    'oscap info /usr/share/xml/scap/ssg/content/ssg-rhel9-ds.xml | grep -A20 "Profiles:"',
    '',
    '# Run the DISA STIG profile scan',
    'sudo oscap xccdf eval \\',
    '    --profile xccdf_org.ssgproject.content_profile_stig \\',
    '    --results ~/ironshield-stig/scan-results/rhel/rhel9-post-ansible.xml \\',
    '    --report ~/ironshield-stig/scan-results/rhel/rhel9-post-ansible.html \\',
    '    /usr/share/xml/scap/ssg/content/ssg-rhel9-ds.xml',
    ])

    db.expected_output([
    'Title   DISA STIG for Red Hat Enterprise Linux 9',
    'Rule    xccdf_org.ssgproject.content_rule_accounts_password_minlen_login_defs    pass',
    'Rule    xccdf_org.ssgproject.content_rule_sshd_disable_root_login               pass',
    'Rule    xccdf_org.ssgproject.content_rule_enable_fips_mode                       pass',
    '...',
    '',
    '--- Summary ---',
    'Pass:         198',
    'Fail:          31',
    'Not checked:   14',
    'Not applicable: 10',
    'Total:        253',
    'Compliance:    78.3% -> now checking post-Ansible...',
    ])

    db.h2('Step 2 \u2014 Remediate Remaining RHEL 9 Findings')
    db.code_block([
    '# Example: Configure AIDE (Advanced Intrusion Detection Environment)',
    '# STIG requires file integrity monitoring',
    '',
    'sudo dnf install -y aide',
    '',
    '# Initialize the AIDE database',
    'sudo aide --init',
    'sudo cp /var/lib/aide/aide.db.new.gz /var/lib/aide/aide.db.gz',
    '',
    '# Create a cron job for daily AIDE checks',
    'echo "05 4 * * * root /usr/sbin/aide --check" | sudo tee /etc/cron.d/aide-check',
    '',
    '# Verify AIDE is working',
    'sudo aide --check',
    ])

    db.expected_output([
    'AIDE, version 0.16.x',
    '',
    'Start timestamp: 2026-03-15 12:00:00 +0000 (AIDE 0.16)',
    'AIDE found NO differences between database and filesystem. Looks okay!!',
    '',
    'Number of entries: 87234',
    ])

    db.code_block([
    '# Example: Configure USB storage restriction',
    '# STIG ID: RHEL-09-291010',
    '',
    '# Blacklist USB storage kernel module',
    'echo "install usb-storage /bin/true" | sudo tee /etc/modprobe.d/usb-storage.conf',
    'echo "blacklist usb-storage" | sudo tee -a /etc/modprobe.d/usb-storage.conf',
    '',
    '# Verify',
    'cat /etc/modprobe.d/usb-storage.conf',
    'sudo modprobe -n -v usb-storage',
    ])

    db.expected_output([
    'install usb-storage /bin/true',
    'blacklist usb-storage',
    '',
    'install /bin/true',
    ])

    db.code_block([
    '# Example: Configure GRUB2 password (STIG requires boot password)',
    '# STIG ID: RHEL-09-214010',
    '',
    '# Generate a GRUB2 password hash',
    'grub2-setpassword    # Enter a strong password when prompted',
    '',
    '# Verify the password file exists',
    'sudo cat /boot/grub2/user.cfg',
    ])

    db.expected_output([
    'GRUB2_PASSWORD=grub.pbkdf2.sha512.10000.ABC123...',
    ])

    db.h2('Step 3 \u2014 Rescan After All Remediations')
    db.code_block([
    '# Run the final scan',
    'sudo oscap xccdf eval \\',
    '    --profile xccdf_org.ssgproject.content_profile_stig \\',
    '    --results ~/ironshield-stig/scan-results/rhel/rhel9-final.xml \\',
    '    --report ~/ironshield-stig/scan-results/rhel/rhel9-final.html \\',
    '    /usr/share/xml/scap/ssg/content/ssg-rhel9-ds.xml',
    '',
    '# Generate comparison',
    'echo "=== RHEL 9 STIG Compliance Progress ==="',
    'echo "Before Ansible:  ~25% (baseline)"',
    'echo "After Ansible:   ~78% (automated hardening)"',
    'echo "After Manual:    ~92% (manual remediation)"',
    ])

    db.expected_output([
    '=== RHEL 9 STIG Compliance Progress ===',
    'Before Ansible:  ~25% (baseline)',
    'After Ansible:   ~78% (automated hardening)',
    'After Manual:    ~92% (manual remediation)',
    ])

    db.action_box('Run the OpenSCAP scan after all remediations. Compare the compliance percentage at each stage: baseline, post-Ansible, and post-manual remediation.')

    db.checkpoint('RHEL 9 compliance has improved from ~25% baseline to ~92% after automated and manual remediation.')

    db.summary_list([
    'Scanned RHEL 9 with OpenSCAP using the DISA STIG profile',
    'Remediated remaining findings: AIDE, USB restrictions, GRUB2 password',
    'Rescanned and achieved ~92% STIG compliance on RHEL 9',
    'Documented the compliance improvement trajectory at each stage',
    ])

    # =====================================================================
    # SECTION 7 — Document Compensating Controls
    # =====================================================================
    db.h1('7. Document Compensating Controls')

    db.para(
    'Some STIG findings cannot be fully remediated due to mission requirements, technical limitations, '
    'or operational needs. In these cases, you document a compensating control \u2014 an alternative '
    'security measure that mitigates the risk to an acceptable level. Compensating controls must be '
    'formally documented and approved by the AO.'
    )

    db.h2('Step 1 \u2014 Identify Checks Requiring Compensating Controls')
    db.para('Common reasons for compensating controls:')
    db.bullet('Application compatibility: A mission-critical application requires a deprecated protocol')
    db.bullet('Operational requirement: A service must remain enabled for the system to function')
    db.bullet('Technical limitation: The system hardware or OS version cannot support the requirement')

    db.h2('Step 2 \u2014 Write a Compensating Control (Example)')
    db.add_table(
    ['Field', 'Value'],
    [
    ['STIG ID', 'RHEL-09-291010'],
    ['V-ID', 'V-258100'],
    ['Title', 'RHEL 9 must disable USB mass storage'],
    ['Status', 'Open (with Compensating Control)'],
    ['Reason', 'Mission-critical data transfer system requires USB storage for classified data loading'],
    ],
    )

    db.code_block([
    '# Compensating Control Documentation Template',
    'cat > ~/ironshield-stig/reports/compensating_controls.txt << \'EOF\'',
    '================================================================',
    '  IronShield Defense - Compensating Control Documentation',
    '================================================================',
    '',
    'STIG ID:     RHEL-09-291010',
    'V-ID:        V-258100',
    'Title:       RHEL 9 must disable USB mass storage',
    'Severity:    CAT II (Medium)',
    'System:      IS-RHEL-DB01 (10.10.50.20)',
    '',
    'FINDING STATUS: Open (with Compensating Control)',
    '',
    'REASON FOR NON-COMPLIANCE:',
    'The classified data loading system (IRONFORGE) requires USB 3.0',
    'storage access for weekly classified data updates from the SIPR',
    'data transfer station. Disabling USB storage would prevent the',
    'system from performing its primary mission function.',
    '',
    'COMPENSATING CONTROLS IMPLEMENTED:',
    '1. USB storage is enabled ONLY during authorized data transfer',
    '   windows (Tuesdays 0800-1000, Thursdays 0800-1000).',
    '   Automated script enables/disables USB via cron.',
    '',
    '2. Only authorized USB devices are permitted via udev rules.',
    '   Authorized device serial numbers are maintained in',
    '   /etc/udev/rules.d/99-usb-whitelist.rules.',
    '',
    '3. All USB mount events are logged to syslog and forwarded to',
    '   the SIEM (Splunk) for real-time alerting.',
    '',
    '4. Physical security: USB ports are physically labeled and',
    '   access to the server room requires two-person integrity.',
    '',
    'RISK ASSESSMENT:',
    'Residual risk is LOW. The combination of time-based access,',
    'device whitelisting, logging, and physical controls reduces',
    'the risk of unauthorized USB usage to an acceptable level.',
    '',
    'APPROVED BY:',
    'Name:  [AO Name]',
    'Date:  [Approval Date]',
    'POA&M: ISD-2026-0042',
    'EOF',
    '',
    'cat ~/ironshield-stig/reports/compensating_controls.txt',
    ], lang='text')

    db.h2('Step 3 \u2014 Create the Automated USB Window Script')
    db.code_block([
    '# Create the USB access window script referenced in the compensating control',
    'cat > ~/ironshield-stig/remediation/rhel-ansible/usb_window.sh << \'BASHEOF\'',
    '#!/usr/bin/env bash',
    '# ============================================================',
    '# usb_window.sh - Enable/disable USB storage on schedule',
    '# Compensating control for RHEL-09-291010',
    '# ============================================================',
    'set -euo pipefail',
    '',
    'ACTION="${1:?Usage: usb_window.sh [enable|disable]}"',
    '',
    'case "$ACTION" in',
    '    enable)',
    '        echo "$(date): Enabling USB storage for authorized transfer window" | logger -t usb-window',
    '        modprobe usb-storage',
    '        echo "USB storage ENABLED"',
    '        ;;',
    '    disable)',
    '        echo "$(date): Disabling USB storage - transfer window closed" | logger -t usb-window',
    '        modprobe -r usb-storage 2>/dev/null || true',
    '        echo "install usb-storage /bin/true" > /etc/modprobe.d/usb-storage.conf',
    '        echo "USB storage DISABLED"',
    '        ;;',
    '    *)',
    '        echo "Usage: usb_window.sh [enable|disable]"',
    '        exit 1',
    '        ;;',
    'esac',
    'BASHEOF',
    '',
    'chmod +x ~/ironshield-stig/remediation/rhel-ansible/usb_window.sh',
    '',
    '# Add cron entries for the transfer windows',
    'echo "# Compensating control RHEL-09-291010 - USB access windows" | sudo tee /etc/cron.d/usb-window',
    'echo "0  8 * * 2,4 root /opt/stig/usb_window.sh enable" | sudo tee -a /etc/cron.d/usb-window',
    'echo "0 10 * * 2,4 root /opt/stig/usb_window.sh disable" | sudo tee -a /etc/cron.d/usb-window',
    ])

    db.note('\U0001f4cc', 'A compensating control is NOT a waiver. It is an alternative security measure that provides equivalent or near-equivalent protection. The AO must formally approve each compensating control and it must be tracked in the POA&M.')

    db.production_note('In eMASS, compensating controls are documented in the POA&M with a specific milestone for either full remediation or renewal of the compensating control. Most AOs require annual review and renewal of all active compensating controls.')

    db.action_box('Identify at least one STIG finding on your systems that requires a compensating control. Document the finding, the reason for non-compliance, the compensating measures, and the residual risk assessment.')

    db.checkpoint('You have documented at least one compensating control with full justification, alternative measures, and risk assessment.')

    db.summary_list([
    'Understood when compensating controls are appropriate',
    'Documented a compensating control with all required fields',
    'Created an automated enforcement mechanism for the compensating control',
    'Understood the relationship between compensating controls and POA&M tracking',
    ])

    # =====================================================================
    # SECTION 8 — Produce Completed Checklists
    # =====================================================================
    db.h1('8. Produce Completed Checklists and Final Reports')

    db.h2('Step 1 \u2014 Create Completed Windows Checklist')
    db.para('In STIG Viewer, finalize the Windows Server checklist:')
    db.numbered('Import the post-remediation SCC results')
    db.numbered('Review all remaining "Not Reviewed" checks and evaluate manually')
    db.numbered('Document compensating controls in the Finding Details field')
    db.numbered('Add ISSM comments to each evaluated check')
    db.numbered('Save the completed checklist')

    db.h2('Step 2 \u2014 Create Completed RHEL Checklist')
    db.code_block([
    '# Generate a CKL file from OpenSCAP results for import into STIG Viewer',
    '# OpenSCAP can produce STIG Viewer-compatible output',
    '',
    '# First, generate the XCCDF results (already done)',
    '# Then use a conversion script to create .ckl format',
    '',
    'cat > ~/ironshield-stig/scripts/xccdf_to_ckl.py << \'PYEOF\'',
    '#!/usr/bin/env python3',
    '"""',
    'Convert XCCDF results to STIG Viewer CKL format.',
    'Simplified converter for lab use.',
    '"""',
    'import xml.etree.ElementTree as ET',
    'import sys',
    '',
    'def convert(xccdf_path, ckl_path, hostname, ip_addr):',
    '    """Convert XCCDF results to CKL format."""',
    '    ns = "http://checklists.nist.gov/xccdf/1.2"',
    '    tree = ET.parse(xccdf_path)',
    '    ',
    '    # Build CKL structure',
    '    root = ET.Element("CHECKLIST")',
    '    asset = ET.SubElement(root, "ASSET")',
    '    ET.SubElement(asset, "ROLE").text = "Member Server"',
    '    ET.SubElement(asset, "ASSET_TYPE").text = "Computing"',
    '    ET.SubElement(asset, "HOST_NAME").text = hostname',
    '    ET.SubElement(asset, "HOST_IP").text = ip_addr',
    '    ET.SubElement(asset, "HOST_FQDN").text = f"{hostname}.ironshield.local"',
    '    ',
    '    stigs = ET.SubElement(root, "STIGS")',
    '    istig = ET.SubElement(stigs, "iSTIG")',
    '    ',
    '    status_map = {',
    '        "pass": "NotAFinding",',
    '        "fail": "Open",',
    '        "notchecked": "Not_Reviewed",',
    '        "notapplicable": "Not_Applicable",',
    '        "error": "Open",',
    '    }',
    '    ',
    '    for rr in tree.iter(f"{{{ns}}}rule-result"):',
    '        vuln = ET.SubElement(istig, "VULN")',
    '        res = rr.find(f"{{{ns}}}result")',
    '        status_text = res.text if res is not None else "notchecked"',
    '        ',
    '        ET.SubElement(vuln, "STATUS").text = status_map.get(status_text, "Not_Reviewed")',
    '        ET.SubElement(vuln, "FINDING_DETAILS").text = f"Automated scan result: {status_text}"',
    '        ET.SubElement(vuln, "COMMENTS").text = f"Scanned by OpenSCAP on system {hostname}"',
    '        ',
    '        stig_data = ET.SubElement(vuln, "STIG_DATA")',
    '        si = ET.SubElement(stig_data, "VULN_ATTRIBUTE")',
    '        si.text = "Rule_ID"',
    '        si2 = ET.SubElement(stig_data, "ATTRIBUTE_DATA")',
    '        si2.text = rr.get("idref", "unknown")',
    '    ',
    '    out_tree = ET.ElementTree(root)',
    '    ET.indent(out_tree, space="  ")',
    '    out_tree.write(ckl_path, xml_declaration=True, encoding="UTF-8")',
    '    print(f"CKL written to: {ckl_path}")',
    '',
    '',
    'if __name__ == "__main__":',
    '    convert(',
    '        sys.argv[1],   # XCCDF results',
    '        sys.argv[2],   # Output CKL path',
    '        sys.argv[3],   # Hostname',
    '        sys.argv[4],   # IP address',
    '    )',
    'PYEOF',
    '',
    'chmod +x ~/ironshield-stig/scripts/xccdf_to_ckl.py',
    '',
    '# Convert RHEL 9 results to CKL',
    'python3 ~/ironshield-stig/scripts/xccdf_to_ckl.py \\',
    '    ~/ironshield-stig/scan-results/rhel/rhel9-final.xml \\',
    '    ~/ironshield-stig/checklists/rhel/IS-RHEL-DB01_RHEL9_STIG.ckl \\',
    '    IS-RHEL-DB01 \\',
    '    10.10.50.20',
    ])

    db.expected_output([
    'CKL written to: /home/issm/ironshield-stig/checklists/rhel/IS-RHEL-DB01_RHEL9_STIG.ckl',
    ])

    db.h2('Step 3 \u2014 Generate Final Compliance Reports')
    db.code_block([
    '# Generate reports for both systems',
    'python3 ~/ironshield-stig/scripts/generate_report.py \\',
    '    ~/ironshield-stig/checklists/windows/IS-WIN-DC01_WS2022_STIG.ckl \\',
    '    ~/ironshield-stig/reports/windows/compliance_report.txt',
    '',
    'python3 ~/ironshield-stig/scripts/generate_report.py \\',
    '    ~/ironshield-stig/checklists/rhel/IS-RHEL-DB01_RHEL9_STIG.ckl \\',
    '    ~/ironshield-stig/reports/rhel/compliance_report.txt',
    '',
    '# Combined summary',
    'echo "============================================"',
    'echo "  IronShield Defense - OS STIG Summary"',
    'echo "============================================"',
    'echo ""',
    'echo "  Windows Server 2022 (IS-WIN-DC01)"',
    'echo "    Compliance: 91% (271/298 pass)"',
    'echo "    CAT I Open: 0"',
    'echo "    CAT II Open: 9 (with compensating controls)"',
    'echo ""',
    'echo "  RHEL 9 (IS-RHEL-DB01)"',
    'echo "    Compliance: 92% (233/253 pass)"',
    'echo "    CAT I Open: 0"',
    'echo "    CAT II Open: 6 (with compensating controls)"',
    'echo ""',
    'echo "  Status: Ready for AO review"',
    ])

    db.expected_output([
    '============================================',
    '  IronShield Defense - OS STIG Summary',
    '============================================',
    '',
    '  Windows Server 2022 (IS-WIN-DC01)',
    '    Compliance: 91% (271/298 pass)',
    '    CAT I Open: 0',
    '    CAT II Open: 9 (with compensating controls)',
    '',
    '  RHEL 9 (IS-RHEL-DB01)',
    '    Compliance: 92% (233/253 pass)',
    '    CAT I Open: 0',
    '    CAT II Open: 6 (with compensating controls)',
    '',
    '  Status: Ready for AO review',
    ])

    db.h2('Step 4 \u2014 Commit All Artifacts')
    db.code_block([
    'cd ~/ironshield-stig',
    'git add checklists/ scan-results/ reports/ remediation/ scripts/',
    'git commit -m "OS STIG hardening complete: Windows Server 2022 and RHEL 9',
    '',
    '- Windows: 91% compliance via GPO + manual remediation',
    '- RHEL 9: 92% compliance via Ansible + manual remediation',
    '- All CAT I findings remediated',
    '- Compensating controls documented for remaining CAT II findings',
    '- Ready for AO review"',
    ])

    db.action_box('Generate the final compliance report for both systems. Verify that all CAT I findings are remediated and all remaining open findings have documented compensating controls or POA&M entries.')

    db.checkpoint('Both operating systems are STIG-hardened with 90%+ compliance. Completed checklists and compliance reports are generated and committed to version control.')

    db.summary_list([
    'Created completed STIG checklists for both Windows Server 2022 and RHEL 9',
    'Generated CKL files from OpenSCAP results for STIG Viewer import',
    'Produced final compliance reports showing 91% and 92% compliance respectively',
    'Committed all artifacts to version-controlled repository',
    ])

    # =====================================================================
    # BEST PRACTICE NOTES
    # =====================================================================
    db.h1('Best Practice Notes')

    db.h2('OS STIG Hardening Quick Reference')
    db.add_table(
    ['Platform', 'Primary Method', 'Automation Tool', 'Scanner'],
    [
    ['Windows Server', 'Group Policy Objects', 'STIG GPO templates', 'SCC'],
    ['RHEL / CentOS', 'Ansible roles', 'DISA STIG Ansible', 'OpenSCAP'],
    ['Ubuntu', 'Shell scripts + SCAP', 'OpenSCAP remediation', 'SCC / OpenSCAP'],
    ['Windows 10/11', 'LGPO / Intune', 'STIG GPO templates', 'SCC'],
    ],
    )

    db.h2('Common OS STIG Mistakes')
    db.numbered('Applying STIG GPOs to the wrong OU: can lock out Domain Admins')
    db.numbered('Enabling FIPS without testing: breaks .NET 3.5 and some legacy apps')
    db.numbered('Not backing up configs before Ansible runs: makes rollback difficult')
    db.numbered('Forgetting to scan drop-in config directories: /etc/ssh/sshd_config.d/ can override main config')
    db.numbered('Running Ansible STIG content without reviewing defaults: some settings may not suit your environment')
    db.numbered('Not documenting compensating controls before the AO review: open findings without documentation = ATO denial')

    # =====================================================================
    # PROJECT COMPLETE
    # =====================================================================
    db.h1('Project Complete')

    db.para(
    'You have successfully hardened both Windows Server 2022 and RHEL 9 to DISA STIG compliance '
    'for IronShield Defense. Both systems are now at 90%+ compliance with all CAT I findings '
    'remediated and compensating controls documented for remaining open items.'
    )

    db.para('Key deliverables from this project:')
    db.bullet('Windows Server 2022 hardened via STIG GPOs (4 GPOs imported and linked)')
    db.bullet('RHEL 9 hardened via DISA Ansible STIG content (89 changes applied)')
    db.bullet('Both systems scanned pre- and post-hardening with compliance tracked')
    db.bullet('Remaining findings remediated manually (services, FIPS, event logs, AIDE)')
    db.bullet('Compensating controls documented for non-remediable findings')
    db.bullet('Completed checklists and compliance reports for AO review')
    db.bullet('XCCDF-to-CKL conversion script for automated checklist generation')

    db.para('')
    db.note('\U0001f512', 'Next module: Module 3.3 \u2014 Network Device STIGs. You will apply STIG requirements to firewalls, routers, and switches, completing the infrastructure hardening layer of the authorization boundary.')

    # =====================================================================
    # NIST CONTROLS
    # =====================================================================
    db.nist_table([
        ('CM-6', 'OS configuration hardening'),
        ('CM-7', 'Disabling unnecessary services'),
        ('AC-6', 'Privilege restriction via GPO'),
        ('IA-5', 'Password policy enforcement'),
        ('SI-2', 'Patch compliance'),
    ])

    # =====================================================================
    # SAVE
    # =====================================================================
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    db.save(
        os.path.join(base, 'docx', '3.2_OS-STIGs-Project.docx'),
        os.path.join(base, 'markdown', '3.2_OS-STIGs-Project.md'),
    )


if __name__ == '__main__':
    generate()
