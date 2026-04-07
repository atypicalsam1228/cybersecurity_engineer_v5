"""
Generates Module 3.5 — STIG Compliance Workflows & Continuous Monitoring
Cybersecurity Engineer & Architect Training Protocol
"""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from docx_helper import DocumentBuilder


def generate():
    db = DocumentBuilder()

    db.add_title('STIG Compliance Workflows & Continuous Monitoring')
    db.para('Module 3.5 \u2014 Cybersecurity Engineer & Architect Training Protocol | Phase 3: STIG Implementation')
    db.add_empty()

    # ── Project Overview ─────────────────────────────────────────────────
    db.h1('Project Overview')

    db.h2('Scenario')
    db.para(
    'IronShield Defense has completed initial STIG hardening across all systems in the authorization '
    'boundary (OS, network devices, and applications in Modules 3.1-3.4). However, the AO has emphasized '
    'that STIG compliance is not a one-time activity \u2014 it must be continuously monitored. Configuration '
    'drift, system updates, and new STIG releases (quarterly) all threaten compliance. The ISSO has '
    'been tasked with building an automated STIG compliance pipeline that can scan all systems on a '
    'schedule, remediate known drift automatically, generate updated checklists, produce compliance '
    'dashboards, and prepare artifacts for eMASS integration. Your job is to build this pipeline '
    'using Ansible, OpenSCAP, Python scripting, and cron scheduling.'
    )

    db.h2('Our Solution')
    db.para(
    'You will build a complete STIG compliance automation pipeline: an Ansible playbook that runs '
    'OpenSCAP scans across all hosts, a remediation playbook that fixes known drift, a Python script '
    'that generates STIG checklists programmatically from scan results, a compliance dashboard that '
    'tracks trends over time, a deviation request template for the AO, and documentation connecting '
    'the pipeline to eMASS concepts. The pipeline follows a scan-remediate-rescan cycle that runs '
    'automatically on a weekly schedule.'
    )

    db.h2('About the Project')
    db.bullet('Environment: Ansible control node, RHEL 9 targets, Ubuntu targets from previous modules')
    db.bullet('Tools: Ansible, OpenSCAP, Python 3, cron, Jinja2 templates, STIG Viewer')
    db.bullet('Difficulty: Advanced')
    db.bullet('Focus: Automation, continuous monitoring, compliance pipeline, eMASS integration')
    db.bullet('Prerequisites: Modules 3.1-3.4 (all STIG modules)')

    db.h2('Steps To Be Performed')
    db.numbered('Design the STIG compliance pipeline architecture')
    db.numbered('Create an Ansible playbook for automated OpenSCAP scanning')
    db.numbered('Build a remediation playbook for automated drift correction')
    db.numbered('Implement the scan-remediate-rescan pipeline')
    db.numbered('Generate STIG checklists programmatically from scan results')
    db.numbered('Build a compliance dashboard script with trend tracking')
    db.numbered('Create a deviation request template for AO review')
    db.numbered('Connect the pipeline to eMASS concepts')
    db.numbered('Schedule the pipeline for continuous monitoring')
    db.numbered('Document the complete workflow and commit all artifacts')

    db.h2('Tools & Technologies Used')
    db.add_table(
    ['Tool / Technology', 'Purpose'],
    [
    ['Ansible 2.x', 'Orchestration engine for scanning and remediation'],
    ['OpenSCAP (oscap)', 'SCAP scanner for STIG compliance evaluation'],
    ['Python 3', 'Checklist generation, dashboard, and reporting scripts'],
    ['cron / systemd timers', 'Scheduled pipeline execution'],
    ['Jinja2', 'Template engine for reports and deviation requests'],
    ['STIG Viewer 2.x', 'Validation of generated checklists'],
    ['Git', 'Version control for compliance artifacts'],
    ['rsync / scp', 'Secure file transfer for scan results'],
    ],
    )

    db.h2('Estimated Time & Cost')
    db.add_table(
    ['Item', 'Detail'],
    [
    ['Estimated Time', '5 hours'],
    ['Compute Cost', 'Free (existing lab VMs)'],
    ['Software', 'All free / open-source'],
    ],
    )

    db.h2('Pipeline Architecture')
    db.code_block([
    '+------------------------------------------------------------------------+',
    '|     IronShield Defense \u2014 STIG Continuous Monitoring Pipeline            |',
    '+------------------------------------------------------------------------+',
    '|                                                                        |',
    '|  [Cron / Systemd Timer]                                                |',
    '|       | (weekly trigger)                                               |',
    '|       v                                                                |',
    '|  +------------------+                                                  |',
    '|  | 1. SCAN          |  Ansible + OpenSCAP                              |',
    '|  | scan_all.yml     |  -> XCCDF results per host                      |',
    '|  +--------+---------+                                                  |',
    '|           |                                                            |',
    '|           v                                                            |',
    '|  +------------------+                                                  |',
    '|  | 2. REMEDIATE     |  Ansible STIG roles                             |',
    '|  | remediate.yml    |  -> Fix known drift items                       |',
    '|  +--------+---------+                                                  |',
    '|           |                                                            |',
    '|           v                                                            |',
    '|  +------------------+                                                  |',
    '|  | 3. RESCAN        |  Ansible + OpenSCAP                              |',
    '|  | scan_all.yml     |  -> Updated XCCDF results                       |',
    '|  +--------+---------+                                                  |',
    '|           |                                                            |',
    '|           v                                                            |',
    '|  +------------------+    +------------------+    +------------------+  |',
    '|  | 4. GENERATE CKL  | -> | 5. DASHBOARD     | -> | 6. REPORT        |  |',
    '|  | gen_checklists.py|    | dashboard.py     |    | deviation_req.py |  |',
    '|  +------------------+    +------------------+    +------------------+  |',
    '|           |                       |                       |            |',
    '|           v                       v                       v            |',
    '|  +------------------+    +------------------+    +------------------+  |',
    '|  | .ckl files       |    | HTML dashboard   |    | Deviation reqs   |  |',
    '|  | (STIG Viewer)    |    | (trend charts)   |    | (AO review)      |  |',
    '|  +------------------+    +------------------+    +------------------+  |',
    '|                                                                        |',
    '|  All artifacts committed to Git -> ready for eMASS upload              |',
    '+------------------------------------------------------------------------+',
    ])

    db.h2('Portfolio & Git Repository')
    db.para('Continue using the ironshield-stig repository. Create the pipeline directory structure.')
    db.code_block([
    'cd ~/ironshield-stig',
    'mkdir -p pipeline/{playbooks,scripts,templates,schedules,dashboards}',
    'mkdir -p pipeline/results/{scans,checklists,reports}',
    'mkdir -p pipeline/history',
    ])

    db.h2('Final Result')
    db.para(
    'By the end of this project, IronShield Defense will have a fully automated STIG compliance '
    'pipeline that scans all systems weekly, remediates drift, generates updated checklists, '
    'produces compliance dashboards with trend tracking, and prepares deviation requests for the AO. '
    'The pipeline runs unattended and produces all artifacts needed for eMASS reporting.'
    )

    # =====================================================================
    # SECTION 1 — Ansible Scanning Playbook
    # =====================================================================
    db.h1('1. Create the Automated Scanning Playbook')

    db.para(
    'The first component of the pipeline is an Ansible playbook that runs OpenSCAP scans across all '
    'systems in the authorization boundary. The playbook connects to each host, runs the appropriate '
    'STIG benchmark, and collects the results centrally.'
    )

    db.h2('Step 1 \u2014 Create the Inventory')
    db.code_block([
    'cat > ~/ironshield-stig/pipeline/playbooks/inventory.yml << \'EOF\'',
    '---',
    '# IronShield Defense - STIG Compliance Pipeline Inventory',
    '# All systems in the authorization boundary',
    '',
    'all:',
    '  children:',
    '    rhel_servers:',
    '      hosts:',
    '        IS-RHEL-DB01:',
    '          ansible_host: 10.10.50.20',
    '          stig_profile: xccdf_org.ssgproject.content_profile_stig',
    '          stig_content: /usr/share/xml/scap/ssg/content/ssg-rhel9-ds.xml',
    '          os_type: rhel9',
    '    ubuntu_servers:',
    '      hosts:',
    '        IS-UBUNTU-APP01:',
    '          ansible_host: 10.10.50.30',
    '          stig_profile: MAC-1_Sensitive',
    '          stig_content: /opt/stig/U_CAN_Ubuntu_22-04_LTS_STIG_V2R1_Manual-xccdf.xml',
    '          os_type: ubuntu22',
    '  vars:',
    '    ansible_user: issm',
    '    ansible_become: true',
    '    ansible_become_method: sudo',
    '    results_dir: /tmp/stig-results',
    '    central_results: ~/ironshield-stig/pipeline/results/scans',
    'EOF',
    ])

    db.h2('Step 2 \u2014 Create the Scanning Playbook')
    db.code_block([
    'cat > ~/ironshield-stig/pipeline/playbooks/scan_all.yml << \'EOF\'',
    '---',
    '# ============================================================',
    '# IronShield Defense - STIG Compliance Scanning Playbook',
    '# Runs OpenSCAP STIG scans against all hosts',
    '# ============================================================',
    '',
    '- name: STIG Compliance Scan - All Systems',
    '  hosts: all',
    '  become: true',
    '  vars:',
    '    scan_date: "{{ lookup(\'pipe\', \'date +%Y-%m-%d\') }}"',
    '    scan_timestamp: "{{ lookup(\'pipe\', \'date +%Y%m%d_%H%M%S\') }}"',
    '',
    '  tasks:',
    '    - name: Ensure OpenSCAP is installed',
    '      ansible.builtin.package:',
    '        name:',
    '          - openscap-scanner',
    '          - scap-security-guide',
    '        state: present',
    '      when: os_type == "rhel9"',
    '',
    '    - name: Ensure OpenSCAP is installed (Ubuntu)',
    '      ansible.builtin.apt:',
    '        name:',
    '          - libopenscap8',
    '          - openscap-scanner',
    '        state: present',
    '      when: os_type == "ubuntu22"',
    '',
    '    - name: Create results directory',
    '      ansible.builtin.file:',
    '        path: "{{ results_dir }}"',
    '        state: directory',
    '        mode: "0755"',
    '',
    '    - name: Run OpenSCAP STIG scan',
    '      ansible.builtin.command: >',
    '        oscap xccdf eval',
    '        --profile {{ stig_profile }}',
    '        --results {{ results_dir }}/{{ inventory_hostname }}_{{ scan_timestamp }}.xml',
    '        --report {{ results_dir }}/{{ inventory_hostname }}_{{ scan_timestamp }}.html',
    '        {{ stig_content }}',
    '      register: scan_result',
    '      failed_when: scan_result.rc not in [0, 2]',
    '      changed_when: false',
    '',
    '    - name: Display scan summary',
    '      ansible.builtin.debug:',
    '        msg: |',
    '          Scan completed for {{ inventory_hostname }}',
    '          Return code: {{ scan_result.rc }}',
    '          (0 = all pass, 2 = some failures)',
    '',
    '    - name: Fetch results to control node',
    '      ansible.builtin.fetch:',
    '        src: "{{ results_dir }}/{{ inventory_hostname }}_{{ scan_timestamp }}.{{ item }}"',
    '        dest: "{{ central_results }}/{{ scan_date }}/"',
    '        flat: true',
    '      loop:',
    '        - xml',
    '        - html',
    '',
    '    - name: Clean up remote results',
    '      ansible.builtin.file:',
    '        path: "{{ results_dir }}"',
    '        state: absent',
    '',
    '',
    '- name: Generate scan summary',
    '  hosts: localhost',
    '  connection: local',
    '  gather_facts: false',
    '  vars:',
    '    scan_date: "{{ lookup(\'pipe\', \'date +%Y-%m-%d\') }}"',
    '',
    '  tasks:',
    '    - name: Generate summary report',
    '      ansible.builtin.shell: |',
    '        echo "============================================"',
    '        echo "  IronShield STIG Scan Summary"',
    '        echo "  Date: {{ scan_date }}"',
    '        echo "============================================"',
    '        for f in {{ central_results }}/{{ scan_date }}/*.xml; do',
    '          host=$(basename "$f" | cut -d_ -f1-2)',
    '          pass=$(grep -c \'result">pass\' "$f" 2>/dev/null || echo 0)',
    '          fail=$(grep -c \'result">fail\' "$f" 2>/dev/null || echo 0)',
    '          total=$((pass + fail))',
    '          pct=$((total > 0 ? pass * 100 / total : 0))',
    '          echo "  $host: $pass/$total pass ($pct%)"',
    '        done',
    '      register: summary',
    '',
    '    - name: Display summary',
    '      ansible.builtin.debug:',
    '        msg: "{{ summary.stdout }}"',
    '',
    '    - name: Save summary to history',
    '      ansible.builtin.copy:',
    '        content: "{{ summary.stdout }}"',
    '        dest: "~/ironshield-stig/pipeline/history/{{ scan_date }}.txt"',
    '        mode: "0644"',
    'EOF',
    ])

    db.h2('Step 3 \u2014 Run the Scanning Playbook')
    db.code_block([
    'cd ~/ironshield-stig/pipeline/playbooks',
    'ansible-playbook -i inventory.yml scan_all.yml',
    ])

    db.expected_output([
    'PLAY [STIG Compliance Scan - All Systems] ************************************',
    '',
    'TASK [Ensure OpenSCAP is installed] ******************************************',
    'ok: [IS-RHEL-DB01]',
    '',
    'TASK [Run OpenSCAP STIG scan] ************************************************',
    'ok: [IS-RHEL-DB01]',
    'ok: [IS-UBUNTU-APP01]',
    '',
    'TASK [Display scan summary] **************************************************',
    'ok: [IS-RHEL-DB01] => {',
    '    "msg": "Scan completed for IS-RHEL-DB01\\nReturn code: 2\\n(0 = all pass, 2 = some failures)"',
    '}',
    '',
    'TASK [Fetch results to control node] *****************************************',
    'changed: [IS-RHEL-DB01] => (item=xml)',
    'changed: [IS-RHEL-DB01] => (item=html)',
    'changed: [IS-UBUNTU-APP01] => (item=xml)',
    'changed: [IS-UBUNTU-APP01] => (item=html)',
    '',
    'PLAY [Generate scan summary] *************************************************',
    '',
    'TASK [Generate summary report] ***********************************************',
    'ok: [localhost]',
    '',
    'TASK [Display summary] *******************************************************',
    'ok: [localhost] => {',
    '    "msg": "============================================\\n  IronShield STIG Scan Summary\\n  Date: 2026-03-22\\n============================================\\n  IS-RHEL-DB01: 233/253 pass (92%)\\n  IS-UBUNTU-APP01: 224/267 pass (83%)"',
    '}',
    '',
    'PLAY RECAP *******************************************************************',
    'IS-RHEL-DB01       : ok=6   changed=2   unreachable=0   failed=0',
    'IS-UBUNTU-APP01    : ok=6   changed=2   unreachable=0   failed=0',
    'localhost           : ok=3   changed=0   unreachable=0   failed=0',
    ])

    db.action_box('Run the scanning playbook against all hosts in your inventory. Verify that XCCDF results and HTML reports are collected centrally.')

    db.checkpoint('Automated scanning playbook runs against all hosts, collects results centrally, and generates a summary report.')

    db.summary_list([
    'Created Ansible inventory with all systems in the authorization boundary',
    'Built a scanning playbook that runs OpenSCAP against each host',
    'Results are fetched to the control node and organized by scan date',
    'Scan summary with compliance percentages is generated automatically',
    ])

    # =====================================================================
    # SECTION 2 — Remediation Playbook
    # =====================================================================
    db.h1('2. Build the Remediation Playbook')

    db.para(
    'The remediation playbook automatically fixes known configuration drift. It targets specific '
    'STIG checks that commonly drift after system updates, administrative changes, or application '
    'deployments. The playbook is idempotent \u2014 running it multiple times produces the same result.'
    )

    db.h2('Step 1 \u2014 Create the Remediation Playbook')
    db.code_block([
    'cat > ~/ironshield-stig/pipeline/playbooks/remediate.yml << \'EOF\'',
    '---',
    '# ============================================================',
    '# IronShield Defense - STIG Drift Remediation Playbook',
    '# Fixes common configuration drift across all systems',
    '# ============================================================',
    '',
    '- name: STIG Drift Remediation',
    '  hosts: all',
    '  become: true',
    '',
    '  tasks:',
    '    # ==== SSH Hardening (Common Drift) ====',
    '    - name: "STIG: Ensure PermitRootLogin is no"',
    '      ansible.builtin.lineinfile:',
    '        path: /etc/ssh/sshd_config',
    '        regexp: "^#?PermitRootLogin"',
    '        line: "PermitRootLogin no"',
    '        state: present',
    '      notify: restart sshd',
    '      tags: [ssh, cat1]',
    '',
    '    - name: "STIG: Ensure SSH MaxAuthTries is 3"',
    '      ansible.builtin.lineinfile:',
    '        path: /etc/ssh/sshd_config',
    '        regexp: "^#?MaxAuthTries"',
    '        line: "MaxAuthTries 3"',
    '        state: present',
    '      notify: restart sshd',
    '      tags: [ssh, cat2]',
    '',
    '    - name: "STIG: Ensure SSH ClientAliveInterval is 600"',
    '      ansible.builtin.lineinfile:',
    '        path: /etc/ssh/sshd_config',
    '        regexp: "^#?ClientAliveInterval"',
    '        line: "ClientAliveInterval 600"',
    '        state: present',
    '      notify: restart sshd',
    '      tags: [ssh, cat2]',
    '',
    '    - name: "STIG: Ensure SSH Banner is set"',
    '      ansible.builtin.lineinfile:',
    '        path: /etc/ssh/sshd_config',
    '        regexp: "^#?Banner"',
    '        line: "Banner /etc/issue.net"',
    '        state: present',
    '      notify: restart sshd',
    '      tags: [ssh, cat2]',
    '',
    '    # ==== Password Policy (Common Drift) ====',
    '    - name: "STIG: Ensure password minimum length is 15"',
    '      ansible.builtin.lineinfile:',
    '        path: /etc/security/pwquality.conf',
    '        regexp: "^#?minlen"',
    '        line: "minlen = 15"',
    '        state: present',
    '      tags: [password, cat2]',
    '',
    '    - name: "STIG: Ensure password complexity - digit"',
    '      ansible.builtin.lineinfile:',
    '        path: /etc/security/pwquality.conf',
    '        regexp: "^#?dcredit"',
    '        line: "dcredit = -1"',
    '        state: present',
    '      tags: [password, cat2]',
    '',
    '    - name: "STIG: Ensure password complexity - uppercase"',
    '      ansible.builtin.lineinfile:',
    '        path: /etc/security/pwquality.conf',
    '        regexp: "^#?ucredit"',
    '        line: "ucredit = -1"',
    '        state: present',
    '      tags: [password, cat2]',
    '',
    '    # ==== DoD Banner (Common Drift After Updates) ====',
    '    - name: "STIG: Deploy DoD login banner"',
    '      ansible.builtin.copy:',
    '        dest: /etc/issue',
    '        content: |',
    '          You are accessing a U.S. Government (USG) Information System (IS) that is',
    '          provided for USG-authorized use only.',
    '          By using this IS (which includes any device attached to this IS), you consent',
    '          to the following conditions:',
    '          -The USG routinely intercepts and monitors communications on this IS for',
    '          purposes including, but not limited to, penetration testing, COMSEC monitoring,',
    '          network operations and defense, personnel misconduct (PM), law enforcement',
    '          (LE), and counterintelligence (CI) investigations.',
    '          -At any time, the USG may inspect and seize data stored on this IS.',
    '          -Communications using, or data stored on, this IS are not private, are subject',
    '          to routine monitoring, interception, and search, and may be disclosed or used',
    '          for any USG-authorized purpose.',
    '          -This IS includes security measures (e.g., authentication and access controls)',
    '          to protect USG interests--not for your personal benefit or privacy.',
    '          -Notwithstanding the above, using this IS does not constitute consent to PM, LE',
    '          or CI investigative searching or monitoring of the content of privileged',
    '          communications, or work product, related to personal representation or services',
    '          by attorneys, psychotherapists, or clergy, and their assistants. Such',
    '          communications and work product are private and confidential. See User',
    '          Agreement for details.',
    '        mode: "0644"',
    '      tags: [banner, cat3]',
    '',
    '    - name: "STIG: Copy banner to issue.net"',
    '      ansible.builtin.copy:',
    '        src: /etc/issue',
    '        dest: /etc/issue.net',
    '        remote_src: true',
    '        mode: "0644"',
    '      tags: [banner, cat3]',
    '',
    '    # ==== Service Hardening ====',
    '    - name: "STIG: Ensure unnecessary services are disabled"',
    '      ansible.builtin.systemd:',
    '        name: "{{ item }}"',
    '        state: stopped',
    '        enabled: false',
    '      loop:',
    '        - cups',
    '        - avahi-daemon',
    '        - rpcbind',
    '      failed_when: false',
    '      tags: [services, cat2]',
    '',
    '    # ==== Audit Configuration ====',
    '    - name: "STIG: Ensure auditd is running"',
    '      ansible.builtin.systemd:',
    '        name: auditd',
    '        state: started',
    '        enabled: true',
    '      tags: [audit, cat2]',
    '',
    '    # ==== File Permissions ====',
    '    - name: "STIG: Ensure /etc/shadow permissions"',
    '      ansible.builtin.file:',
    '        path: /etc/shadow',
    '        owner: root',
    '        group: root',
    '        mode: "0000"',
    '      tags: [permissions, cat1]',
    '',
    '    - name: "STIG: Ensure /etc/gshadow permissions"',
    '      ansible.builtin.file:',
    '        path: /etc/gshadow',
    '        owner: root',
    '        group: root',
    '        mode: "0000"',
    '      tags: [permissions, cat1]',
    '',
    '  handlers:',
    '    - name: restart sshd',
    '      ansible.builtin.systemd:',
    '        name: sshd',
    '        state: restarted',
    'EOF',
    ])

    db.h2('Step 2 \u2014 Run the Remediation Playbook')
    db.code_block([
    '# Dry run first (check mode)',
    'ansible-playbook -i inventory.yml remediate.yml --check --diff',
    '',
    '# Apply remediations',
    'ansible-playbook -i inventory.yml remediate.yml',
    '',
    '# Run only CAT I remediations',
    'ansible-playbook -i inventory.yml remediate.yml --tags cat1',
    ])

    db.expected_output([
    'PLAY [STIG Drift Remediation] ************************************************',
    '',
    'TASK [STIG: Ensure PermitRootLogin is no] ************************************',
    'ok: [IS-RHEL-DB01]    (already compliant)',
    'changed: [IS-UBUNTU-APP01]   (drift detected and fixed)',
    '',
    'TASK [STIG: Ensure SSH MaxAuthTries is 3] ************************************',
    'ok: [IS-RHEL-DB01]',
    'ok: [IS-UBUNTU-APP01]',
    '',
    'TASK [STIG: Deploy DoD login banner] *****************************************',
    'ok: [IS-RHEL-DB01]',
    'changed: [IS-UBUNTU-APP01]   (banner was modified by OS update)',
    '',
    'TASK [STIG: Ensure unnecessary services are disabled] ************************',
    'ok: [IS-RHEL-DB01] => (item=cups)',
    'changed: [IS-UBUNTU-APP01] => (item=cups)  (cups was re-enabled by update)',
    '',
    'PLAY RECAP *******************************************************************',
    'IS-RHEL-DB01       : ok=12  changed=0   unreachable=0   failed=0',
    'IS-UBUNTU-APP01    : ok=12  changed=3   unreachable=0   failed=0',
    ])

    db.note('\U0001f4cc', 'The remediation playbook is idempotent: items already in compliance show "ok" (no changes), while drift items show "changed" (fixed). This makes it safe to run on every pipeline cycle without risk of breaking compliant systems.')

    db.production_note('In production, remediation playbooks should be tested in a staging environment before applying to production. Use Ansible Tower/AWX for approval workflows: the ISSO reviews the check-mode diff, approves the run, and the playbook applies changes with full audit logging.')

    db.action_box('Run the remediation playbook in check mode first. Review the diff output. Then apply the remediation and note which systems had configuration drift.')

    db.checkpoint('Remediation playbook runs successfully. Configuration drift is detected and fixed automatically. No manual intervention required for known drift patterns.')

    db.summary_list([
    'Created a remediation playbook covering common drift items (SSH, passwords, banner, services)',
    'Playbook is idempotent - safe to run repeatedly',
    'Tags allow selective remediation by severity (cat1, cat2, cat3) or category (ssh, password)',
    'Drift is detected and corrected automatically',
    ])

    # =====================================================================
    # SECTION 3 — Scan-Remediate-Rescan Pipeline
    # =====================================================================
    db.h1('3. Implement the Scan-Remediate-Rescan Pipeline')

    db.para(
    'The complete pipeline chains the scanning and remediation playbooks together: scan to establish '
    'the current state, remediate known drift, then rescan to verify the remediation worked and '
    'produce the final compliance score.'
    )

    db.h2('Step 1 \u2014 Create the Pipeline Orchestration Script')
    db.code_block([
    'cat > ~/ironshield-stig/pipeline/run_pipeline.sh << \'BASHEOF\'',
    '#!/usr/bin/env bash',
    '# ============================================================',
    '# IronShield Defense - STIG Compliance Pipeline',
    '# Orchestrates: scan -> remediate -> rescan -> report',
    '# ============================================================',
    'set -euo pipefail',
    '',
    'PIPELINE_DIR="$HOME/ironshield-stig/pipeline"',
    'PLAYBOOKS="$PIPELINE_DIR/playbooks"',
    'SCRIPTS="$PIPELINE_DIR/scripts"',
    'DATE=$(date +%Y-%m-%d)',
    'TIMESTAMP=$(date +%Y%m%d_%H%M%S)',
    'LOG_FILE="$PIPELINE_DIR/history/pipeline_${TIMESTAMP}.log"',
    '',
    'log() {',
    '    echo "[$(date +%H:%M:%S)] $1" | tee -a "$LOG_FILE"',
    '}',
    '',
    'log "============================================"',
    'log "  IronShield STIG Compliance Pipeline"',
    'log "  Date: $DATE"',
    'log "============================================"',
    '',
    '# Phase 1: Initial Scan',
    'log ""',
    'log "=== Phase 1: Initial Scan ==="',
    'ansible-playbook -i "$PLAYBOOKS/inventory.yml" "$PLAYBOOKS/scan_all.yml" \\',
    '    2>&1 | tee -a "$LOG_FILE"',
    '',
    '# Rename results as "pre-remediation"',
    'for f in "$PIPELINE_DIR/results/scans/$DATE"/*.xml; do',
    '    mv "$f" "${f%.xml}_pre.xml"',
    'done',
    '',
    '# Phase 2: Automated Remediation',
    'log ""',
    'log "=== Phase 2: Automated Remediation ==="',
    'ansible-playbook -i "$PLAYBOOKS/inventory.yml" "$PLAYBOOKS/remediate.yml" \\',
    '    2>&1 | tee -a "$LOG_FILE"',
    '',
    '# Phase 3: Rescan (Post-Remediation)',
    'log ""',
    'log "=== Phase 3: Post-Remediation Rescan ==="',
    'ansible-playbook -i "$PLAYBOOKS/inventory.yml" "$PLAYBOOKS/scan_all.yml" \\',
    '    2>&1 | tee -a "$LOG_FILE"',
    '',
    '# Rename results as "post-remediation"',
    'for f in "$PIPELINE_DIR/results/scans/$DATE"/*.xml; do',
    '    [[ "$f" == *"_pre.xml" ]] && continue',
    '    mv "$f" "${f%.xml}_post.xml"',
    'done',
    '',
    '# Phase 4: Generate Checklists',
    'log ""',
    'log "=== Phase 4: Generate Checklists ==="',
    'python3 "$SCRIPTS/gen_checklists.py" \\',
    '    "$PIPELINE_DIR/results/scans/$DATE" \\',
    '    "$PIPELINE_DIR/results/checklists/$DATE" \\',
    '    2>&1 | tee -a "$LOG_FILE"',
    '',
    '# Phase 5: Generate Dashboard',
    'log ""',
    'log "=== Phase 5: Generate Dashboard ==="',
    'python3 "$SCRIPTS/dashboard.py" \\',
    '    "$PIPELINE_DIR/history" \\',
    '    "$PIPELINE_DIR/dashboards/dashboard_${DATE}.html" \\',
    '    2>&1 | tee -a "$LOG_FILE"',
    '',
    '# Phase 6: Commit Results',
    'log ""',
    'log "=== Phase 6: Commit to Version Control ==="',
    'cd "$HOME/ironshield-stig"',
    'git add pipeline/results/ pipeline/history/ pipeline/dashboards/',
    'git commit -m "STIG pipeline run: $DATE - automated scan/remediate/rescan cycle" \\',
    '    2>&1 | tee -a "$LOG_FILE"',
    '',
    'log ""',
    'log "============================================"',
    'log "  Pipeline complete. Results in:"',
    'log "    Scans: $PIPELINE_DIR/results/scans/$DATE/"',
    'log "    CKLs:  $PIPELINE_DIR/results/checklists/$DATE/"',
    'log "    Dash:  $PIPELINE_DIR/dashboards/dashboard_${DATE}.html"',
    'log "    Log:   $LOG_FILE"',
    'log "============================================"',
    'BASHEOF',
    '',
    'chmod +x ~/ironshield-stig/pipeline/run_pipeline.sh',
    ])

    db.h2('Step 2 \u2014 Test the Pipeline')
    db.code_block([
    '# Run the full pipeline',
    'bash ~/ironshield-stig/pipeline/run_pipeline.sh',
    ])

    db.expected_output([
    '[10:00:00] ============================================',
    '[10:00:00]   IronShield STIG Compliance Pipeline',
    '[10:00:00]   Date: 2026-03-22',
    '[10:00:00] ============================================',
    '',
    '[10:00:01] === Phase 1: Initial Scan ===',
    '  IS-RHEL-DB01: 233/253 pass (92%)',
    '  IS-UBUNTU-APP01: 221/267 pass (82%)',
    '',
    '[10:05:30] === Phase 2: Automated Remediation ===',
    '  IS-RHEL-DB01: ok=12, changed=0',
    '  IS-UBUNTU-APP01: ok=12, changed=3',
    '',
    '[10:07:00] === Phase 3: Post-Remediation Rescan ===',
    '  IS-RHEL-DB01: 233/253 pass (92%)',
    '  IS-UBUNTU-APP01: 227/267 pass (85%)',
    '',
    '[10:12:00] === Phase 4: Generate Checklists ===',
    '  Generated: IS-RHEL-DB01_RHEL9_STIG.ckl',
    '  Generated: IS-UBUNTU-APP01_Ubuntu22_STIG.ckl',
    '',
    '[10:12:30] === Phase 5: Generate Dashboard ===',
    '  Dashboard written: dashboard_2026-03-22.html',
    '',
    '[10:12:45] === Phase 6: Commit to Version Control ===',
    '  [main abc5678] STIG pipeline run: 2026-03-22',
    '',
    '[10:12:46] ============================================',
    '[10:12:46]   Pipeline complete.',
    '[10:12:46] ============================================',
    ])

    db.incident_ref('The 2023 MOVEit Transfer vulnerability (CVE-2023-34362) demonstrated why continuous monitoring matters. Organizations with automated scanning detected the vulnerable configuration within hours of the STIG update, while organizations relying on quarterly manual scans remained exposed for weeks.')

    db.checkpoint('The full pipeline runs end-to-end: scan, remediate, rescan, generate checklists, generate dashboard, commit results. Ubuntu compliance improved from 82% to 85% after automated remediation.')

    db.summary_list([
    'Created pipeline orchestration script chaining all phases together',
    'Pipeline runs scan -> remediate -> rescan -> generate CKL -> dashboard -> commit',
    'Pre- and post-remediation results are preserved for comparison',
    'All artifacts are automatically committed to version control',
    ])

    # =====================================================================
    # SECTION 4 — Programmatic Checklist Generation
    # =====================================================================
    db.h1('4. Generate STIG Checklists Programmatically')

    db.para(
    'Instead of manually importing results into STIG Viewer, you will create a Python script that '
    'generates STIG Viewer-compatible .ckl files directly from XCCDF scan results. This eliminates '
    'the manual import step and enables fully automated checklist production.'
    )

    db.h2('Step 1 \u2014 Create the Checklist Generator Script')
    db.code_block([
    'cat > ~/ironshield-stig/pipeline/scripts/gen_checklists.py << \'PYEOF\'',
    '#!/usr/bin/env python3',
    '"""',
    'IronShield Defense - STIG Checklist Generator',
    'Converts XCCDF results to STIG Viewer .ckl format.',
    '"""',
    'import xml.etree.ElementTree as ET',
    'import os',
    'import sys',
    'import glob',
    'from datetime import datetime',
    '',
    '',
    'XCCDF_NS = "http://checklists.nist.gov/xccdf/1.2"',
    '',
    'STATUS_MAP = {',
    '    "pass": "NotAFinding",',
    '    "fail": "Open",',
    '    "error": "Open",',
    '    "notchecked": "Not_Reviewed",',
    '    "notapplicable": "Not_Applicable",',
    '    "informational": "Not_Reviewed",',
    '    "fixed": "NotAFinding",',
    '}',
    '',
    'SEVERITY_MAP = {',
    '    "high": "CAT I",',
    '    "medium": "CAT II",',
    '    "low": "CAT III",',
    '}',
    '',
    '',
    'def parse_xccdf(xccdf_path):',
    '    """Parse XCCDF results file and extract rule results."""',
    '    tree = ET.parse(xccdf_path)',
    '    root = tree.getroot()',
    '    results = []',
    '',
    '    # Extract target information',
    '    target = root.find(f".//{{{XCCDF_NS}}}target")',
    '    target_name = target.text if target is not None else "unknown"',
    '',
    '    target_addr = root.find(f".//{{{XCCDF_NS}}}target-address")',
    '    target_ip = target_addr.text if target_addr is not None else "unknown"',
    '',
    '    for rr in root.iter(f"{{{XCCDF_NS}}}rule-result"):',
    '        rule_id = rr.get("idref", "")',
    '        severity = rr.get("severity", "medium")',
    '        result_el = rr.find(f"{{{XCCDF_NS}}}result")',
    '        result = result_el.text if result_el is not None else "notchecked"',
    '',
    '        results.append({',
    '            "rule_id": rule_id,',
    '            "severity": severity,',
    '            "result": result,',
    '            "ckl_status": STATUS_MAP.get(result, "Not_Reviewed"),',
    '            "cat": SEVERITY_MAP.get(severity, "CAT II"),',
    '        })',
    '',
    '    return target_name, target_ip, results',
    '',
    '',
    'def generate_ckl(target_name, target_ip, results, output_path):',
    '    """Generate a STIG Viewer .ckl file from parsed results."""',
    '    root = ET.Element("CHECKLIST")',
    '',
    '    # Asset information',
    '    asset = ET.SubElement(root, "ASSET")',
    '    ET.SubElement(asset, "ROLE").text = "Member Server"',
    '    ET.SubElement(asset, "ASSET_TYPE").text = "Computing"',
    '    ET.SubElement(asset, "HOST_NAME").text = target_name',
    '    ET.SubElement(asset, "HOST_IP").text = target_ip',
    '    ET.SubElement(asset, "HOST_FQDN").text = f"{target_name}.ironshield.local"',
    '    ET.SubElement(asset, "TARGET_COMMENT").text = (f"Auto-generated by IronShield STIG Pipeline on {datetime.now().strftime(\\"%Y-%m-%d %H:%M:%S\\")}")',
    '',
    '    # STIG findings',
    '    stigs = ET.SubElement(root, "STIGS")',
    '    istig = ET.SubElement(stigs, "iSTIG")',
    '',
    '    # STIG info header',
    '    stig_info = ET.SubElement(istig, "STIG_INFO")',
    '    for key, val in [',
    '        ("title", "Auto-Generated STIG Checklist"),',
    '        ("description", "Generated by IronShield STIG Pipeline"),',
    '        ("releaseinfo", f"Pipeline run: {datetime.now().strftime(\\"%Y-%m-%d\\")}")]:',
    '        si_data = ET.SubElement(stig_info, "SI_DATA")',
    '        ET.SubElement(si_data, "SID_NAME").text = key',
    '        ET.SubElement(si_data, "SID_DATA").text = val',
    '',
    '    # Individual findings',
    '    for r in results:',
    '        vuln = ET.SubElement(istig, "VULN")',
    '',
    '        # STIG data attributes',
    '        for attr, val in [',
    '            ("Vuln_Num", r["rule_id"].split("_")[-1] if "_" in r["rule_id"] else r["rule_id"]),',
    '            ("Severity", r["severity"]),',
    '            ("Rule_ID", r["rule_id"]),',
    '            ("Rule_Ver", r["rule_id"]),',
    '            ("Rule_Title", f"Automated check: {r[\\\"rule_id\\\"]}"),',
    '        ]:',
    '            sd = ET.SubElement(vuln, "STIG_DATA")',
    '            ET.SubElement(sd, "VULN_ATTRIBUTE").text = attr',
    '            ET.SubElement(sd, "ATTRIBUTE_DATA").text = val',
    '',
    '        ET.SubElement(vuln, "STATUS").text = r["ckl_status"]',
    '        ET.SubElement(vuln, "FINDING_DETAILS").text = (',
    '            f"Automated scan result: {r[\\\"result\\\"]}\\n"',
    '            f"Severity: {r[\\\"cat\\\"]}\\n"',
    '            f"Scanned: {datetime.now().strftime(\\"%Y-%m-%d %H:%M:%S\\")}"',
    '        )',
    '        ET.SubElement(vuln, "COMMENTS").text = "Auto-generated by IronShield STIG Pipeline"',
    '        ET.SubElement(vuln, "SEVERITY_OVERRIDE").text = ""',
    '        ET.SubElement(vuln, "SEVERITY_JUSTIFICATION").text = ""',
    '',
    '    # Write the CKL file',
    '    tree = ET.ElementTree(root)',
    '    ET.indent(tree, space="  ")',
    '    tree.write(output_path, xml_declaration=True, encoding="UTF-8")',
    '',
    '',
    'def main():',
    '    if len(sys.argv) < 3:',
    '        print("Usage: gen_checklists.py <scan_results_dir> <output_dir>")',
    '        sys.exit(1)',
    '',
    '    scan_dir = sys.argv[1]',
    '    output_dir = sys.argv[2]',
    '    os.makedirs(output_dir, exist_ok=True)',
    '',
    '    # Process all post-remediation XML files',
    '    xml_files = glob.glob(os.path.join(scan_dir, "*_post.xml"))',
    '    if not xml_files:',
    '        xml_files = glob.glob(os.path.join(scan_dir, "*.xml"))',
    '',
    '    for xccdf_file in xml_files:',
    '        print(f"Processing: {os.path.basename(xccdf_file)}")',
    '        target_name, target_ip, results = parse_xccdf(xccdf_file)',
    '',
    '        # Statistics',
    '        total = len(results)',
    '        passing = sum(1 for r in results if r["ckl_status"] == "NotAFinding")',
    '        failing = sum(1 for r in results if r["ckl_status"] == "Open")',
    '        pct = (passing * 100 // total) if total > 0 else 0',
    '',
    '        # Generate CKL filename from hostname',
    '        ckl_name = f"{target_name}_STIG.ckl"',
    '        ckl_path = os.path.join(output_dir, ckl_name)',
    '        generate_ckl(target_name, target_ip, results, ckl_path)',
    '',
    '        print(f"  Host: {target_name} ({target_ip})")',
    '        print(f"  Results: {passing}/{total} pass ({pct}%)")',
    '        print(f"  Generated: {ckl_name}")',
    '        print()',
    '',
    '',
    'if __name__ == "__main__":',
    '    main()',
    'PYEOF',
    '',
    'chmod +x ~/ironshield-stig/pipeline/scripts/gen_checklists.py',
    ])

    db.h2('Step 2 \u2014 Test the Checklist Generator')
    db.code_block([
    'python3 ~/ironshield-stig/pipeline/scripts/gen_checklists.py \\',
    '    ~/ironshield-stig/pipeline/results/scans/2026-03-22 \\',
    '    ~/ironshield-stig/pipeline/results/checklists/2026-03-22',
    ])

    db.expected_output([
    'Processing: IS-RHEL-DB01_20260322_100000_post.xml',
    '  Host: IS-RHEL-DB01 (10.10.50.20)',
    '  Results: 233/253 pass (92%)',
    '  Generated: IS-RHEL-DB01_STIG.ckl',
    '',
    'Processing: IS-UBUNTU-APP01_20260322_100000_post.xml',
    '  Host: IS-UBUNTU-APP01 (10.10.50.30)',
    '  Results: 227/267 pass (85%)',
    '  Generated: IS-UBUNTU-APP01_STIG.ckl',
    ])

    db.note('\U0001f4cc', 'These programmatically generated .ckl files can be opened in STIG Viewer for manual review and enrichment. The ISSM can add comments, update N/A justifications, and document compensating controls before submitting to the AO.')

    db.checkpoint('Checklist generator produces valid .ckl files from XCCDF scan results. Files open correctly in STIG Viewer.')

    db.summary_list([
    'Created a Python script to convert XCCDF results to STIG Viewer .ckl format',
    'CKL files include asset information, severity, status, and scan timestamps',
    'Script processes multiple hosts and selects post-remediation results',
    'Generated files are compatible with STIG Viewer for manual enrichment',
    ])

    # =====================================================================
    # SECTION 5 — Compliance Dashboard
    # =====================================================================
    db.h1('5. Build the Compliance Dashboard')

    db.para(
    'The compliance dashboard provides a visual overview of STIG compliance across all systems, '
    'with trend tracking over time. This is essential for demonstrating continuous monitoring to '
    'the AO and for identifying systems that are trending toward non-compliance.'
    )

    db.h2('Step 1 \u2014 Create the Dashboard Script')
    db.code_block([
    'cat > ~/ironshield-stig/pipeline/scripts/dashboard.py << \'PYEOF\'',
    '#!/usr/bin/env python3',
    '"""',
    'IronShield Defense - STIG Compliance Dashboard Generator',
    'Produces an HTML dashboard with compliance trends.',
    '"""',
    'import os',
    'import sys',
    'import glob',
    'from datetime import datetime',
    '',
    '',
    'def parse_history(history_dir):',
    '    """Parse historical scan summaries to build trend data."""',
    '    trends = {}',
    '    history_files = sorted(glob.glob(os.path.join(history_dir, "2*.txt")))',
    '',
    '    for hf in history_files:',
    '        date = os.path.basename(hf).replace(".txt", "")',
    '        with open(hf) as f:',
    '            for line in f:',
    '                line = line.strip()',
    '                if "pass" in line and "%" in line:',
    '                    parts = line.split(":")',
    '                    if len(parts) >= 2:',
    '                        host = parts[0].strip()',
    '                        pct_str = parts[1].strip()',
    '                        try:',
    '                            pct = int(pct_str.split("(")[1].split("%")[0])',
    '                        except (IndexError, ValueError):',
    '                            continue',
    '                        if host not in trends:',
    '                            trends[host] = []',
    '                        trends[host].append({"date": date, "pct": pct})',
    '',
    '    return trends',
    '',
    '',
    'def generate_html(trends, output_path):',
    '    """Generate an HTML compliance dashboard."""',
    '    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")',
    '',
    '    html = []',
    '    html.append("<!DOCTYPE html>")',
    '    html.append("<html><head>")',
    '    html.append("<title>IronShield STIG Compliance Dashboard</title>")',
    '    html.append("<style>")',
    '    html.append("body { font-family: Arial, sans-serif; margin: 20px; background: #1a1a2e; color: #eee; }")',
    '    html.append("h1 { color: #e94560; }")',
    '    html.append("h2 { color: #0f3460; background: #e94560; padding: 10px; border-radius: 5px; }")',
    '    html.append("table { border-collapse: collapse; width: 100%; margin: 20px 0; }")',
    '    html.append("th { background: #0f3460; color: white; padding: 12px; text-align: left; }")',
    '    html.append("td { border: 1px solid #333; padding: 10px; }")',
    '    html.append("tr:nth-child(even) { background: #16213e; }")',
    '    html.append(".pass { color: #4caf50; font-weight: bold; }")',
    '    html.append(".warn { color: #ff9800; font-weight: bold; }")',
    '    html.append(".fail { color: #f44336; font-weight: bold; }")',
    '    html.append(".bar { height: 20px; border-radius: 3px; }")',
    '    html.append(".bar-fill { height: 100%; border-radius: 3px; }")',
    '    html.append("</style>")',
    '    html.append("</head><body>")',
    '',
    '    html.append("<h1>IronShield Defense - STIG Compliance Dashboard</h1>")',
    '    html.append(f"<p>Generated: {now}</p>")',
    '',
    '    # Current status table',
    '    html.append("<h2>Current Compliance Status</h2>")',
    '    html.append("<table>")',
    '    html.append("<tr><th>System</th><th>Compliance</th><th>Status</th><th>Trend</th></tr>")',
    '',
    '    for host, data in sorted(trends.items()):',
    '        latest = data[-1]["pct"] if data else 0',
    '        previous = data[-2]["pct"] if len(data) > 1 else latest',
    '        delta = latest - previous',
    '',
    '        if latest >= 90:',
    '            status_class = "pass"',
    '            status_text = "COMPLIANT"',
    '        elif latest >= 70:',
    '            status_class = "warn"',
    '            status_text = "AT RISK"',
    '        else:',
    '            status_class = "fail"',
    '            status_text = "NON-COMPLIANT"',
    '',
    '        trend = f"+{delta}%" if delta > 0 else f"{delta}%"',
    '        trend_icon = "&#9650;" if delta > 0 else ("&#9660;" if delta < 0 else "&#9644;")',
    '',
    '        bar_color = "#4caf50" if latest >= 90 else ("#ff9800" if latest >= 70 else "#f44336")',
    '',
    '        html.append(f"<tr>")',
    '        html.append(f"  <td>{host}</td>")',
    '        html.append(f"  <td>")',
    '        html.append(f"    <div class=\\"bar\\" style=\\"background:#333;width:200px;\\">")',
    '        html.append(f"      <div class=\\"bar-fill\\" style=\\"width:{latest}%;background:{bar_color};\\"></div>")',
    '        html.append(f"    </div> {latest}%")',
    '        html.append(f"  </td>")',
    '        html.append(f"  <td class=\\"{status_class}\\">{status_text}</td>")',
    '        html.append(f"  <td>{trend_icon} {trend}</td>")',
    '        html.append(f"</tr>")',
    '',
    '    html.append("</table>")',
    '',
    '    # Trend history table',
    '    html.append("<h2>Compliance Trend History</h2>")',
    '    html.append("<table>")',
    '    dates = sorted(set(d["date"] for data in trends.values() for d in data))',
    '    html.append("<tr><th>System</th>")',
    '    for d in dates[-10:]:  # Last 10 scan dates',
    '        html.append(f"<th>{d}</th>")',
    '    html.append("</tr>")',
    '',
    '    for host, data in sorted(trends.items()):',
    '        html.append(f"<tr><td>{host}</td>")',
    '        date_map = {d["date"]: d["pct"] for d in data}',
    '        for d in dates[-10:]:',
    '            pct = date_map.get(d, "-")',
    '            if isinstance(pct, int):',
    '                cls = "pass" if pct >= 90 else ("warn" if pct >= 70 else "fail")',
    '                html.append(f"<td class=\\"{cls}\\">{pct}%</td>")',
    '            else:',
    '                html.append(f"<td>{pct}</td>")',
    '        html.append("</tr>")',
    '    html.append("</table>")',
    '',
    '    # Footer',
    '    html.append("<hr>")',
    '    html.append("<p style=\\"color:#666;\\">IronShield Defense STIG Pipeline v1.0 | Continuous Monitoring Dashboard</p>")',
    '    html.append("</body></html>")',
    '',
    '    with open(output_path, "w") as f:',
    '        f.write("\\n".join(html))',
    '    print(f"Dashboard written: {output_path}")',
    '',
    '',
    'if __name__ == "__main__":',
    '    history_dir = sys.argv[1] if len(sys.argv) > 1 else "."',
    '    output = sys.argv[2] if len(sys.argv) > 2 else "dashboard.html"',
    '    trends = parse_history(history_dir)',
    '    generate_html(trends, output)',
    'PYEOF',
    '',
    'chmod +x ~/ironshield-stig/pipeline/scripts/dashboard.py',
    ])

    db.h2('Step 2 \u2014 Generate the Dashboard')
    db.code_block([
    'python3 ~/ironshield-stig/pipeline/scripts/dashboard.py \\',
    '    ~/ironshield-stig/pipeline/history \\',
    '    ~/ironshield-stig/pipeline/dashboards/dashboard_latest.html',
    '',
    '# Open the dashboard',
    'firefox ~/ironshield-stig/pipeline/dashboards/dashboard_latest.html &',
    ])

    db.expected_output([
    'Dashboard written: /home/issm/ironshield-stig/pipeline/dashboards/dashboard_latest.html',
    ])

    db.production_note('In enterprise environments, compliance dashboards feed into GRC tools (eMASS, CSAM, Archer) or are displayed in SOC dashboards (Splunk, Grafana). The HTML dashboard here demonstrates the concept; production would use an API integration.')

    db.action_box('Generate the compliance dashboard. Open it in a browser and verify that compliance percentages, status indicators, and trend data are displayed correctly for all systems.')

    db.checkpoint('Compliance dashboard generates successfully with current status and trend history for all systems in the authorization boundary.')

    db.summary_list([
    'Created a compliance dashboard generator with status and trend tracking',
    'Dashboard shows compliance percentage, status (Compliant/At Risk/Non-Compliant), and trend arrows',
    'Trend history table shows compliance changes over the last 10 scan cycles',
    'Dashboard is a standalone HTML file for easy sharing and review',
    ])

    # =====================================================================
    # SECTION 6 — Deviation Request Template
    # =====================================================================
    db.h1('6. Create the Deviation Request Template')

    db.para(
    'When a STIG finding cannot be remediated or a compensating control is needed, a formal deviation '
    'request must be submitted to the AO. This template standardizes the deviation request process '
    'for IronShield Defense.'
    )

    db.h2('Step 1 \u2014 Create the Deviation Request Generator')
    db.code_block([
    'cat > ~/ironshield-stig/pipeline/scripts/deviation_request.py << \'PYEOF\'',
    '#!/usr/bin/env python3',
    '"""',
    'IronShield Defense - STIG Deviation Request Generator',
    'Creates formal deviation request documents for AO review.',
    '"""',
    'import sys',
    'from datetime import datetime, timedelta',
    '',
    '',
    'def generate_deviation_request(',
    '    stig_id,',
    '    vuln_id,',
    '    title,',
    '    severity,',
    '    system,',
    '    reason,',
    '    compensating_controls,',
    '    risk_assessment,',
    '    requested_by,',
    '    poam_id=None,',
    '):', '',
    '    """Generate a formatted deviation request document."""',
    '    today = datetime.now()',
    '    review_date = today + timedelta(days=365)',
    '    poam = poam_id or f"ISD-{today.strftime(\\"%Y\\")}-{stig_id.replace(\\\"-\\\", \\\"\\\")[-4:]}"',
    '',
    '    doc = []',
    '    doc.append("=" * 70)',
    '    doc.append("  IRONSHIELD DEFENSE")',
    '    doc.append("  STIG DEVIATION REQUEST")',
    '    doc.append("=" * 70)',
    '    doc.append("")',
    '    doc.append(f"  Date:              {today.strftime(\\"%Y-%m-%d\\")}")',
    '    doc.append(f"  Requested By:      {requested_by}")',
    '    doc.append(f"  POA&M ID:          {poam}")',
    '    doc.append(f"  Review Date:       {review_date.strftime(\\"%Y-%m-%d\\")}")',
    '    doc.append("")',
    '    doc.append("-" * 70)',
    '    doc.append("  FINDING INFORMATION")',
    '    doc.append("-" * 70)',
    '    doc.append(f"  STIG ID:           {stig_id}")',
    '    doc.append(f"  Vulnerability ID:  {vuln_id}")',
    '    doc.append(f"  Title:             {title}")',
    '    doc.append(f"  Severity:          {severity}")',
    '    doc.append(f"  Affected System:   {system}")',
    '    doc.append("")',
    '    doc.append("-" * 70)',
    '    doc.append("  REASON FOR DEVIATION")',
    '    doc.append("-" * 70)',
    '    doc.append(f"  {reason}")',
    '    doc.append("")',
    '    doc.append("-" * 70)',
    '    doc.append("  COMPENSATING CONTROLS")',
    '    doc.append("-" * 70)',
    '    for i, cc in enumerate(compensating_controls, 1):',
    '        doc.append(f"  {i}. {cc}")',
    '    doc.append("")',
    '    doc.append("-" * 70)',
    '    doc.append("  RISK ASSESSMENT")',
    '    doc.append("-" * 70)',
    '    doc.append(f"  {risk_assessment}")',
    '    doc.append("")',
    '    doc.append("-" * 70)',
    '    doc.append("  APPROVAL")',
    '    doc.append("-" * 70)',
    '    doc.append("  ISSM Signature:    ____________________  Date: __________")',
    '    doc.append("  ISSO Signature:    ____________________  Date: __________")',
    '    doc.append("  AO Signature:      ____________________  Date: __________")',
    '    doc.append("")',
    '    doc.append("  [ ] APPROVED    [ ] DENIED    [ ] APPROVED WITH CONDITIONS")',
    '    doc.append("")',
    '    doc.append("  AO Comments:")',
    '    doc.append("  ____________________________________________________________")',
    '    doc.append("  ____________________________________________________________")',
    '    doc.append("")',
    '    doc.append("=" * 70)',
    '',
    '    return "\\n".join(doc)',
    '',
    '',
    'if __name__ == "__main__":',
    '    # Example deviation request',
    '    doc = generate_deviation_request(',
    '        stig_id="RHEL-09-291010",',
    '        vuln_id="V-258100",',
    '        title="RHEL 9 must disable USB mass storage",',
    '        severity="CAT II (Medium)",',
    '        system="IS-RHEL-DB01 (10.10.50.20)",',
    '        reason=(',
    '            "The classified data loading system (IRONFORGE) requires USB 3.0 storage "',
    '            "access for weekly classified data updates from the SIPR data transfer "',
    '            "station. Disabling USB storage would prevent the system from performing "',
    '            "its primary mission function."',
    '        ),',
    '        compensating_controls=[',
    '            "USB storage enabled ONLY during authorized transfer windows (Tue/Thu 0800-1000)",',
    '            "Authorized USB devices whitelisted via udev rules (serial number enforcement)",',
    '            "All USB mount events logged to syslog and forwarded to SIEM",',
    '            "Physical security: USB ports labeled, server room requires two-person integrity",',
    '            "Weekly review of USB access logs by ISSO",',
    '        ],',
    '        risk_assessment=(',
    '            "Residual risk is LOW. The combination of time-based access windows, device "',
    '            "whitelisting, comprehensive logging, physical controls, and weekly review "',
    '            "reduces the risk of unauthorized USB usage to an acceptable level."',
    '        ),',
    '        requested_by="ISSM Samuel McQueen",',
    '    )',
    '    print(doc)',
    '',
    '    # Save to file',
    '    with open(os.path.join(os.path.expanduser("~"),',
    '              "ironshield-stig/pipeline/results/reports/deviation_RHEL-09-291010.txt"), "w") as f:',
    '        f.write(doc)',
    '    print("\\nDeviation request saved.")',
    'PYEOF',
    '',
    'chmod +x ~/ironshield-stig/pipeline/scripts/deviation_request.py',
    '',
    '# Add missing import',
    'sed -i "1a import os" ~/ironshield-stig/pipeline/scripts/deviation_request.py',
    '',
    '# Generate the example deviation request',
    'python3 ~/ironshield-stig/pipeline/scripts/deviation_request.py',
    ])

    db.expected_output([
    '======================================================================',
    '  IRONSHIELD DEFENSE',
    '  STIG DEVIATION REQUEST',
    '======================================================================',
    '',
    '  Date:              2026-03-22',
    '  Requested By:      ISSM Samuel McQueen',
    '  POA&M ID:          ISD-2026-1010',
    '  Review Date:       2027-03-22',
    '',
    '----------------------------------------------------------------------',
    '  FINDING INFORMATION',
    '----------------------------------------------------------------------',
    '  STIG ID:           RHEL-09-291010',
    '  Vulnerability ID:  V-258100',
    '  Title:             RHEL 9 must disable USB mass storage',
    '  Severity:          CAT II (Medium)',
    '  Affected System:   IS-RHEL-DB01 (10.10.50.20)',
    '',
    '...',
    '',
    '  [ ] APPROVED    [ ] DENIED    [ ] APPROVED WITH CONDITIONS',
    '',
    '======================================================================',
    '',
    'Deviation request saved.',
    ])

    db.note('\U0001f4cc', 'Deviation requests are formal documents that become part of the ATO package. Each deviation must have a POA&M tracking number and an annual review date. The AO can approve, deny, or approve with additional conditions.')

    db.checkpoint('Deviation request template generates correctly with all required fields: finding info, reason, compensating controls, risk assessment, and approval signatures.')

    db.summary_list([
    'Created a deviation request generator with all required fields',
    'Template includes finding information, reason, compensating controls, and risk assessment',
    'Requests include POA&M tracking number and annual review date',
    'Approval section includes ISSM, ISSO, and AO signature lines',
    ])

    # =====================================================================
    # SECTION 7 — eMASS Integration Concepts
    # =====================================================================
    db.h1('7. Connect to eMASS Concepts')

    db.para(
    'Enterprise Mission Assurance Support Service (eMASS) is the DoD system of record for RMF '
    'authorization and continuous monitoring. While direct eMASS integration requires authorized '
    'access, understanding how your STIG pipeline artifacts map to eMASS is essential for any ISSM '
    'working in a DoD environment.'
    )

    db.h2('Pipeline Artifacts to eMASS Mapping')
    db.add_table(
    ['Pipeline Artifact', 'eMASS Location', 'Upload Frequency', 'Format'],
    [
    ['STIG Checklists (.ckl)', 'Test Results > Import CKL', 'After each scan cycle', '.ckl (XML)'],
    ['SCC XCCDF Results', 'Test Results > Import SCAP', 'After each scan cycle', 'XCCDF XML'],
    ['Compliance Reports', 'Artifacts > Supporting Docs', 'Monthly', 'PDF / DOCX'],
    ['Deviation Requests', 'POA&M > Add Item', 'As needed', 'PDF'],
    ['Dashboard HTML', 'Artifacts > Supporting Docs', 'Monthly', 'HTML / PDF'],
    ['Scan History', 'Continuous Monitoring > Evidence', 'Quarterly', 'ZIP archive'],
    ],
    )

    db.h2('eMASS Workflow Integration')
    db.code_block([
    '# eMASS integration workflow (conceptual):',
    '#',
    '# 1. Pipeline runs weekly scan-remediate-rescan cycle',
    '# 2. CKL files are generated automatically',
    '# 3. ISSM reviews CKL files in STIG Viewer',
    '#    - Adds manual check results',
    '#    - Updates N/A justifications',
    '#    - Documents compensating controls',
    '# 4. ISSM uploads CKL files to eMASS (monthly)',
    '#    - eMASS > Controls > Test Results > Import',
    '#    - Select the CKL file',
    '#    - Map to the appropriate control assessment',
    '# 5. eMASS automatically updates control statuses',
    '#    - Controls with all STIG checks passing = "Effective"',
    '#    - Controls with open findings = "Other Than Effective"',
    '# 6. POA&M items created for open findings',
    '#    - eMASS > POA&M > Add POA&M Item',
    '#    - Link to the deviation request document',
    '# 7. Continuous monitoring evidence uploaded quarterly',
    '#    - eMASS > Continuous Monitoring > Upload Evidence',
    '#    - Include dashboard, scan history, and trend reports',
    '',
    '# eMASS API integration (for automated upload):',
    '# The eMASS REST API allows programmatic upload of:',
    '#   - Test results (CKL files)',
    '#   - POA&M items',
    '#   - Artifacts',
    '#',
    '# API documentation: https://developer.disa.mil/emass',
    '# Requires a system-to-system certificate for authentication',
    ], lang='text')

    db.note('\U0001f4cc', 'eMASS API access requires approval from the eMASS PMO and a valid PKI certificate for system-to-system authentication. For most organizations, the manual upload workflow is sufficient until the system count justifies API automation.')

    db.production_note('In mature DoD organizations, the STIG pipeline integrates directly with eMASS via the REST API. This enables fully automated continuous monitoring: pipeline runs, generates CKL files, uploads to eMASS, and updates control statuses without human intervention. The ISSM role shifts from data entry to exception review.')

    db.checkpoint('You understand how each pipeline artifact maps to eMASS and can describe the manual upload workflow for CKL files, POA&M items, and continuous monitoring evidence.')

    db.summary_list([
    'Mapped all pipeline artifacts to their eMASS upload locations',
    'Understood the CKL import workflow for updating control test results',
    'Learned how POA&M items track deviation requests and open findings',
    'Understood eMASS API concepts for future automation',
    ])

    # =====================================================================
    # SECTION 8 — Schedule the Pipeline
    # =====================================================================
    db.h1('8. Schedule the Pipeline for Continuous Monitoring')

    db.h2('Step 1 \u2014 Create a Systemd Timer (Preferred)')
    db.code_block([
    '# Create the service unit',
    'sudo tee /etc/systemd/system/stig-pipeline.service << \'EOF\'',
    '[Unit]',
    'Description=IronShield STIG Compliance Pipeline',
    'After=network.target',
    '',
    '[Service]',
    'Type=oneshot',
    'User=issm',
    'ExecStart=/home/issm/ironshield-stig/pipeline/run_pipeline.sh',
    'StandardOutput=append:/var/log/stig-pipeline.log',
    'StandardError=append:/var/log/stig-pipeline.log',
    'EOF',
    '',
    '# Create the timer unit (weekly on Sundays at 2 AM)',
    'sudo tee /etc/systemd/system/stig-pipeline.timer << \'EOF\'',
    '[Unit]',
    'Description=Weekly STIG Compliance Pipeline Timer',
    '',
    '[Timer]',
    'OnCalendar=Sun *-*-* 02:00:00',
    'Persistent=true',
    'RandomizedDelaySec=300',
    '',
    '[Install]',
    'WantedBy=timers.target',
    'EOF',
    '',
    '# Enable and start the timer',
    'sudo systemctl daemon-reload',
    'sudo systemctl enable stig-pipeline.timer',
    'sudo systemctl start stig-pipeline.timer',
    '',
    '# Verify the timer is active',
    'sudo systemctl list-timers | grep stig',
    '',
    '# Check the timer status',
    'sudo systemctl status stig-pipeline.timer',
    ])

    db.expected_output([
    'NEXT                        LEFT     LAST  PASSED  UNIT                  ACTIVATES',
    'Sun 2026-03-29 02:00:00 UTC 6d left  n/a   n/a     stig-pipeline.timer   stig-pipeline.service',
    '',
    '\u25cf stig-pipeline.timer - Weekly STIG Compliance Pipeline Timer',
    '     Loaded: loaded (/etc/systemd/system/stig-pipeline.timer; enabled)',
    '     Active: active (waiting) since Sat 2026-03-22 15:00:00 UTC',
    '    Trigger: Sun 2026-03-29 02:00:00 UTC; 6 days left',
    ])

    db.h2('Step 2 \u2014 Create a Cron Alternative')
    db.code_block([
    '# Alternative: cron-based scheduling',
    'cat > /tmp/stig-pipeline-cron << \'EOF\'',
    '# IronShield STIG Compliance Pipeline',
    '# Runs every Sunday at 2:00 AM',
    '0 2 * * 0 /home/issm/ironshield-stig/pipeline/run_pipeline.sh >> /var/log/stig-pipeline.log 2>&1',
    'EOF',
    '',
    'crontab /tmp/stig-pipeline-cron',
    'crontab -l',
    ])

    db.h2('Step 3 \u2014 Commit Final Pipeline Artifacts')
    db.code_block([
    'cd ~/ironshield-stig',
    'git add pipeline/',
    'git commit -m "STIG continuous monitoring pipeline complete',
    '',
    '- Scanning playbook: automated OpenSCAP across all hosts',
    '- Remediation playbook: idempotent drift correction',
    '- Pipeline orchestration: scan-remediate-rescan cycle',
    '- Checklist generator: XCCDF to CKL conversion',
    '- Compliance dashboard: HTML with trend tracking',
    '- Deviation request template: formal AO submission format',
    '- Systemd timer: weekly automated execution',
    '- eMASS integration documented"',
    ])

    db.action_box('Enable the systemd timer or cron job for weekly pipeline execution. Verify the timer is active and scheduled for the next Sunday at 2 AM.')

    db.checkpoint('Pipeline is scheduled for weekly automated execution. Timer is active and the next run is scheduled.')

    db.summary_list([
    'Created systemd service and timer units for weekly pipeline execution',
    'Alternative cron scheduling documented',
    'Pipeline runs automatically every Sunday at 2 AM',
    'All pipeline artifacts committed to version control',
    ])

    # =====================================================================
    # BEST PRACTICE NOTES
    # =====================================================================
    db.h1('Best Practice Notes')

    db.h2('Continuous Monitoring Frequency Reference')
    db.add_table(
    ['Activity', 'Minimum Frequency', 'IronShield Schedule', 'Owner'],
    [
    ['Automated STIG Scan', 'Monthly', 'Weekly', 'Pipeline (automated)'],
    ['Remediation Run', 'Monthly', 'Weekly', 'Pipeline (automated)'],
    ['Checklist Update', 'Quarterly', 'Weekly', 'Pipeline (automated)'],
    ['Manual Check Review', 'Quarterly', 'Monthly', 'ISSM'],
    ['Dashboard Review', 'Monthly', 'Weekly', 'ISSO'],
    ['eMASS Upload', 'Monthly', 'Monthly', 'ISSM'],
    ['POA&M Review', 'Monthly', 'Monthly', 'ISSM + AO'],
    ['STIG Library Update', 'Quarterly', 'Quarterly', 'ISSM'],
    ['Deviation Review', 'Annually', 'Annually', 'AO'],
    ],
    )

    db.h2('Common Pipeline Mistakes')
    db.numbered('Running remediation without testing in check mode first: can break production services')
    db.numbered('Not versioning scan results: you lose the ability to show compliance trends')
    db.numbered('Automating everything without manual review: some checks genuinely need human judgment')
    db.numbered('Ignoring STIG Library updates: quarterly updates add new checks and retire old ones')
    db.numbered('Not testing CKL files in STIG Viewer: programmatic generation can produce malformed files')
    db.numbered('Scheduling pipeline during business hours: scans can impact system performance')

    # =====================================================================
    # PROJECT COMPLETE
    # =====================================================================
    db.h1('Project Complete')

    db.para(
    'Congratulations! You have built a complete STIG continuous monitoring pipeline for IronShield '
    'Defense. The pipeline automatically scans all systems in the authorization boundary, remediates '
    'known configuration drift, generates updated checklists and compliance dashboards, and runs on '
    'a weekly schedule without manual intervention.'
    )

    db.para('Key deliverables from this project:')
    db.bullet('Scanning playbook: Ansible + OpenSCAP automated scanning across all hosts')
    db.bullet('Remediation playbook: idempotent drift correction for SSH, passwords, banner, services')
    db.bullet('Pipeline orchestration: scan-remediate-rescan cycle with centralized result collection')
    db.bullet('Checklist generator: Python script converting XCCDF results to STIG Viewer .ckl files')
    db.bullet('Compliance dashboard: HTML dashboard with status indicators and trend tracking')
    db.bullet('Deviation request template: formal document generator for AO review')
    db.bullet('eMASS integration: documented artifact-to-eMASS mapping for all pipeline outputs')
    db.bullet('Systemd timer: weekly automated pipeline execution')

    db.para('')
    db.note('\U0001f512', 'This completes Phase 3: STIG Implementation. You now have a hardened infrastructure (OS, network, applications) with continuous monitoring. Next phase: Phase 4 \u2014 where you will apply these security controls in cloud environments (AWS) and integrate with enterprise security operations.')

    # =====================================================================
    # NIST CONTROLS
    # =====================================================================
    db.nist_table([
        ('CA-7', 'Continuous monitoring pipeline'),
        ('CM-6', 'Automated configuration validation'),
        ('RA-5', 'Scheduled vulnerability scanning'),
        ('AU-6', 'Compliance reporting and review'),
    ])

    # =====================================================================
    # SAVE
    # =====================================================================
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    db.save(
        os.path.join(base, 'docx', '3.5_STIG-Compliance-Workflows-Project.docx'),
        os.path.join(base, 'markdown', '3.5_STIG-Compliance-Workflows-Project.md'),
    )


if __name__ == '__main__':
    generate()
