"""
Generates Module 1.1 — Linux Systems Administration Fundamentals
Cybersecurity Engineer & Architect Training Protocol
"""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from docx_helper import DocumentBuilder


def generate():
    db = DocumentBuilder()

    db.add_title('Linux Systems Administration Fundamentals')
    db.para('Module 1.1 \u2014 Cybersecurity Engineer & Architect Training Protocol | Phase 1: Linux & Scripting Foundations')
    db.para('')

    # ── PROJECT OVERVIEW ─────────────────────────────────────────────────
    db.h1('Project Overview')

    db.h2('Scenario')
    db.para(
    'NovaTech, a growing software consultancy, has just hired three new developers and a '
    'junior DevOps engineer. The IT team needs to provision a shared Linux development server '
    'where each team member has their own account with appropriate permissions. The server must '
    'run several services (a web server, a scheduled backup job, and a log aggregation daemon), '
    'and all activity must be auditable through centralised logging.'
    )

    db.para('The current situation has several problems:')
    db.bullet('Developer laptops have inconsistent environments causing "works on my machine" bugs')
    db.bullet('There is no shared server with standardised tooling for the team')
    db.bullet('No audit trail exists for who accessed what and when')
    db.bullet('Backups are done manually and are frequently forgotten')
    db.bullet('The team has no experience managing Linux services or permissions in a production-like setting')

    db.para(
    'The IT lead has tasked you with provisioning and hardening a shared Linux server from scratch, '
    'following the same practices used by systems administrators in production environments.'
    )

    db.h2('What You Will Do')
    db.bullet('Stand up an Ubuntu Linux virtual machine and connect via SSH')
    db.bullet('Navigate the Linux filesystem hierarchy and understand where key system files live')
    db.bullet('Create and manage users, groups, and file permissions following least-privilege principles')
    db.bullet('Install, remove, and update software packages using apt (Debian/Ubuntu)')
    db.bullet('Manage system services with systemctl \u2014 start, stop, enable, and check status')
    db.bullet('Create a custom systemd service with auto-restart capabilities')
    db.bullet('Schedule automated tasks using cron and systemd timers')
    db.bullet('Query and analyse system logs using journalctl, syslog, and /var/log')
    db.bullet('Produce a portfolio-ready security assessment PDF of your server configuration')

    db.h2('About the Project')
    db.add_table(
    ['Item', 'Detail'],
    [
    ['Operating System', 'Ubuntu Server 24.04 LTS (VM)'],
    ['Hypervisor', 'VirtualBox (Windows/Linux) or UTM (macOS Apple Silicon)'],
    ['Difficulty', 'Beginner \u2014 no prior Linux experience required'],
    ['Focus', 'Build \u2192 Configure \u2192 Automate \u2192 Audit \u2192 Assess'],
    ['Prerequisites', 'Basic command-line familiarity'],
    ['Estimated Time', '2\u20132.5 hours (setup excluded)'],
    ]
    )

    db.h2('Portfolio & Git Repository (Optional)')
    db.para(
    'If you want to use this project in a professional portfolio, initialize a Git repository at the start '
    'and commit at each milestone. Step 10 at the end of this project provides instructions for organizing '
    'your repository with a README, committing all artifacts, and preparing it for GitHub. You can do this '
    'at the end in one pass \u2014 it does not need to be done during the project.'
    )

    db.h2('Tools & Technologies Used')
    db.add_table(
    ['Tool / Technology', 'Purpose'],
    [
    ['VirtualBox or UTM', 'Hypervisor to run the Linux virtual machine'],
    ['Ubuntu Server 24.04 LTS', 'Linux distribution used for the lab environment'],
    ['apt', 'Debian/Ubuntu package manager for installing and updating software'],
    ['systemctl / systemd', 'Service manager for starting, stopping, and enabling services'],
    ['cron / crontab', 'Task scheduler for automated recurring jobs'],
    ['journalctl', 'Query tool for systemd journal logs'],
    ['rsyslog', 'System logging daemon that writes to /var/log'],
    ['Bash shell', 'Command-line interface for all operations'],
    ['fpdf2 (optional)', 'Generate PDF security assessment'],
    ]
    )

    db.h2('Architecture')
    db.code_block([
    '  NovaTech \u2014 Shared Linux Development Server',
    '',
    '  +----------------------------------------------------------+',
    '  |                   Host Machine (Your PC)                  |',
    '  |                                                          |',
    '  |   +--------------------------------------------------+  |',
    '  |   |          Ubuntu Server 24.04 LTS (VM)             |  |',
    '  |   |                                                    |  |',
    '  |   |  Users:  admin (sudo)                             |  |',
    '  |   |          dev1, dev2, dev3  (developers group)      |  |',
    '  |   |          devops1           (devops group)          |  |',
    '  |   |                                                    |  |',
    '  |   |  Services:                                        |  |',
    '  |   |    nginx (web server)     -> port 80              |  |',
    '  |   |    rsyslog (logging)      -> /var/log/*           |  |',
    '  |   |    cron (scheduler)       -> automated backups    |  |',
    '  |   |    health-check.service   -> /var/log/health-check|  |',
    '  |   |                                                    |  |',
    '  |   |  Shared Directory:                                |  |',
    '  |   |    /srv/projects/  (group-writable, SGID)         |  |',
    '  |   |                                                    |  |',
    '  |   |  Logs:                                            |  |',
    '  |   |    journalctl  ->  systemd journal                |  |',
    '  |   |    /var/log/syslog, auth.log, kern.log            |  |',
    '  |   +--------------------------------------------------+  |',
    '  +----------------------------------------------------------+',
    ], lang='text')


    # =====================================================================
    # STEP 1 — STAND UP THE LINUX VIRTUAL MACHINE
    # =====================================================================
    db.h1('Step 1 \u2014 Stand Up the Linux Virtual Machine')
    db.para(
    'In this section, you will download Ubuntu Server and create a virtual machine. '
    'This VM will serve as your lab environment for the rest of the project.'
    )

    db.h2('1a \u2014 Download Ubuntu Server ISO')
    db.para('Download the Ubuntu Server 24.04 LTS ISO from the official website:')
    db.para('https://ubuntu.com/download/server')

    db.note('\U0001f4cc', 'Choose the LTS (Long Term Support) version. LTS releases receive security updates for 5 years and are the standard for production servers.')

    db.h2('1b \u2014 Create the Virtual Machine')
    db.para('Open VirtualBox (or your preferred hypervisor) and create a new VM:')
    db.bullet('Name: linux-admin-lab')
    db.bullet('Type: Linux')
    db.bullet('Version: Ubuntu (64-bit)')
    db.bullet('Memory: 2048 MB (2 GB)')
    db.bullet('CPU: 2 cores')
    db.bullet('Hard disk: 20 GB dynamically allocated VDI')
    db.bullet('Network: NAT (default) with port forwarding for SSH (host 2222 -> guest 22)')

    db.note('\U0001f4cc', 'If you are on an Apple Silicon Mac, use UTM instead of VirtualBox. Download UTM from https://mac.getutm.app and select the ARM64 Ubuntu Server ISO.')

    db.h2('1c \u2014 Install Ubuntu Server')
    db.para('Attach the ISO and boot the VM. Follow the installer:')
    db.bullet('Language: English')
    db.bullet('Keyboard layout: your preference')
    db.bullet('Installation type: Ubuntu Server (minimized)')
    db.bullet('Network: accept DHCP defaults')
    db.bullet('Storage: Use an entire disk (default layout)')
    db.bullet('Profile: create your admin user (e.g., username: admin, set a strong password)')
    db.bullet('SSH: check "Install OpenSSH server"')
    db.bullet('Featured snaps: skip (do not install any)')

    db.para('Wait for the installation to complete, then reboot the VM.')

    db.h2('1d \u2014 Connect via SSH')
    db.para('Once the VM has rebooted, connect from your host terminal:')
    db.code_block('ssh admin@localhost -p 2222')
    db.output_label()
    db.expected_output([
    'The authenticity of host \'[localhost]:2222 ([127.0.0.1]:2222)\' can\'t be established.',
    'ED25519 key fingerprint is SHA256:xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx.',
    'Are you sure you want to continue connecting (yes/no/[fingerprint])? yes',
    'Warning: Permanently added \'[localhost]:2222\' (ED25519) to the list of known hosts.',
    'admin@localhost\'s password:',
    'Welcome to Ubuntu 24.04 LTS (GNU/Linux 6.8.0-xx-generic x86_64)',
    '',
    'admin@linux-admin-lab:~$',
    ])
    db.para('If using the VM console directly, log in with the username and password you set during installation.')

    db.note('\U0001f4cc', 'SSH access is the standard way to manage Linux servers. Throughout this lab, all commands are run over SSH or the VM console.')

    db.h2('1e \u2014 Update the System')
    db.para('Before doing anything else, update all installed packages to their latest versions:')
    db.code_block([
    'sudo apt update',
    'sudo apt upgrade -y',
    ])
    db.output_label()
    db.expected_output([
    'Hit:1 http://archive.ubuntu.com/ubuntu noble InRelease',
    'Get:2 http://archive.ubuntu.com/ubuntu noble-updates InRelease [126 kB]',
    'Fetched 252 kB in 2s (126 kB/s)',
    'Reading package lists... Done',
    'All packages are up to date.',
    ])
    db.para('This ensures you have the latest security patches and bug fixes.')

    db.checkpoint('You are connected via SSH and the system is fully updated.')

    db.summary_list([
    'Created an Ubuntu Server 24.04 LTS virtual machine',
    'Configured the VM with 2 GB RAM, 2 CPUs, and 20 GB storage',
    'Installed Ubuntu Server with OpenSSH enabled',
    'Connected via SSH and updated all packages',
    ])


    # =====================================================================
    # STEP 2 — EXPLORE THE LINUX FILESYSTEM HIERARCHY
    # =====================================================================
    db.h1('Step 2 \u2014 Explore the Linux Filesystem Hierarchy')
    db.para(
    'Every Linux system follows the Filesystem Hierarchy Standard (FHS). Understanding '
    'where files live is essential for administration, troubleshooting, and security auditing.'
    )

    db.h2('2a \u2014 Key Directories')
    db.para('Run the following command to see the top-level directories:')
    db.code_block('ls -la /')
    db.output_label()
    db.expected_output([
    'total 68',
    'drwxr-xr-x  19 root root  4096 Mar 14 09:00 .',
    'drwxr-xr-x  19 root root  4096 Mar 14 09:00 ..',
    'drwxr-xr-x   2 root root  4096 Mar 14 09:00 bin',
    'drwxr-xr-x   3 root root  4096 Mar 14 09:00 boot',
    'drwxr-xr-x  17 root root  3400 Mar 14 09:00 dev',
    'drwxr-xr-x  95 root root  4096 Mar 14 09:00 etc',
    'drwxr-xr-x   3 root root  4096 Mar 14 09:00 home',
    'drwxr-xr-x  15 root root  4096 Mar 14 09:00 lib',
    'drwxr-xr-x   2 root root  4096 Mar 14 09:00 opt',
    'dr-xr-xr-x 150 root root     0 Mar 14 09:00 proc',
    'drwx------   4 root root  4096 Mar 14 09:00 root',
    'drwxr-xr-x   2 root root  4096 Mar 14 09:00 srv',
    'drwxrwxrwt   8 root root  4096 Mar 14 09:00 tmp',
    'drwxr-xr-x  12 root root  4096 Mar 14 09:00 usr',
    'drwxr-xr-x  13 root root  4096 Mar 14 09:00 var',
    ])

    db.para('Key directories and their purposes:')
    db.add_table(
    ['Directory', 'Purpose', 'Security Relevance'],
    [
    ['/', 'Root of the entire filesystem', 'Only root can write here'],
    ['/etc', 'System-wide configuration files', 'Misconfigured files here = security risk'],
    ['/home', 'User home directories', 'Each user has their own isolated space'],
    ['/var', 'Variable data: logs, mail, spool', '/var/log is critical for auditing'],
    ['/tmp', 'Temporary files (world-writable)', 'Attackers often stage payloads here'],
    ['/usr', 'User programs and libraries', 'Should be read-only in hardened systems'],
    ['/bin, /sbin', 'Essential system binaries', 'Tampering here indicates compromise'],
    ['/opt', 'Optional/third-party software', 'Manually installed apps go here'],
    ['/srv', 'Data for services (web, FTP)', 'We will use this for project files'],
    ['/proc, /sys', 'Virtual filesystems (kernel info)', 'Read-only interfaces to kernel state'],
    ['/dev', 'Device files', 'Hardware interfaces managed by the kernel'],
    ['/boot', 'Bootloader and kernel images', 'Protect from unauthorised modification'],
    ]
    )

    db.incident_ref('The 2020 SolarWinds attack modified binaries in system directories. Knowing where legitimate files belong is the first step in detecting unauthorized changes.')

    db.h2('2b \u2014 Key Configuration Files')
    db.para('Examine the critical files in /etc that every sysadmin must know:')

    db.code_block([
    '# User account database',
    'cat /etc/passwd',
    '',
    '# Group definitions',
    'cat /etc/group',
    '',
    '# Hashed passwords (only root can read)',
    'sudo cat /etc/shadow',
    '',
    '# Hostname',
    'cat /etc/hostname',
    '',
    '# DNS resolver configuration',
    'cat /etc/resolv.conf',
    '',
    '# Sudo privileges',
    'sudo cat /etc/sudoers',
    ])
    db.output_label()
    db.expected_output([
    '# /etc/passwd output (one line per user):',
    'root:x:0:0:root:/root:/bin/bash',
    'daemon:x:1:1:daemon:/usr/sbin:/usr/sbin/nologin',
    '...',
    'admin:x:1000:1000:admin:/home/admin:/bin/bash',
    '',
    '# /etc/hostname output:',
    'linux-admin-lab',
    ])

    db.note('\U0001f4cc', '/etc/shadow contains hashed passwords and is readable only by root. If a non-root user can read this file, it is a critical security misconfiguration.')

    db.h2('2c \u2014 File Permissions')
    db.para('Every file and directory in Linux has three permission sets: owner, group, and others. Run:')
    db.code_block('ls -la /etc/shadow')
    db.output_label()
    db.expected_output(['-rw-r----- 1 root shadow 1234 Mar 14 10:00 /etc/shadow'])

    db.para('Breaking down the permission string:')
    db.add_table(
    ['Position', 'Characters', 'Meaning'],
    [
    ['1', '-', 'File type (- = regular file, d = directory, l = symlink)'],
    ['2-4', 'rw-', 'Owner permissions (root): read + write'],
    ['5-7', 'r--', 'Group permissions (shadow): read only'],
    ['8-10', '---', 'Others: no access'],
    ]
    )

    db.para('Numeric (octal) permission equivalents:')
    db.add_table(
    ['Permission', 'Octal', 'Meaning'],
    [
    ['rwx', '7', 'Read + Write + Execute'],
    ['rw-', '6', 'Read + Write'],
    ['r-x', '5', 'Read + Execute'],
    ['r--', '4', 'Read only'],
    ['---', '0', 'No access'],
    ]
    )

    db.note('\U0001f512', 'In cybersecurity, file permissions are a primary control. Overly permissive files (e.g., 777) are a common finding in security audits and penetration tests.')

    db.action_box('Run ls -la /etc/shadow and confirm the permissions match -rw-r----- (640). If others have read access, this is a critical finding.')

    db.summary_list([
    'Explored the Linux Filesystem Hierarchy Standard (FHS)',
    'Identified key directories and their security relevance',
    'Examined critical configuration files in /etc',
    'Understood Linux file permission notation (symbolic and octal)',
    ])


    # =====================================================================
    # STEP 3 — USER AND GROUP MANAGEMENT
    # =====================================================================
    db.h1('Step 3 \u2014 User and Group Management with Permissions')
    db.para(
    'In this section, you will create user accounts and groups for the NovaTech team, '
    'configure file permissions, and set up a shared project directory with proper access controls.'
    )

    db.h2('3a \u2014 Create Groups')
    db.para('Create two groups \u2014 one for developers and one for the DevOps team:')
    db.code_block([
    'sudo groupadd developers',
    'sudo groupadd devops',
    ])
    db.para('Verify the groups were created:')
    db.code_block('grep -E "developers|devops" /etc/group')
    db.output_label()
    db.expected_output([
    'developers:x:1001:',
    'devops:x:1002:',
    ])

    db.h2('3b \u2014 Create User Accounts')
    db.para('Create three developer accounts and one DevOps account:')
    db.code_block([
    '# Create developer accounts',
    'sudo useradd -m -s /bin/bash -G developers dev1',
    'sudo useradd -m -s /bin/bash -G developers dev2',
    'sudo useradd -m -s /bin/bash -G developers dev3',
    '',
    '# Create DevOps account (member of both groups)',
    'sudo useradd -m -s /bin/bash -G developers,devops devops1',
    ])

    db.para('Understanding the flags:')
    db.add_table(
    ['Flag', 'Purpose'],
    [
    ['-m', 'Create a home directory at /home/<username>'],
    ['-s /bin/bash', 'Set the login shell to Bash'],
    ['-G developers', 'Add the user to the developers supplementary group'],
    ]
    )

    db.h2('3c \u2014 Set Passwords')
    db.para('Set passwords for each user:')
    db.code_block([
    'sudo passwd dev1',
    'sudo passwd dev2',
    'sudo passwd dev3',
    'sudo passwd devops1',
    ])
    db.output_label()
    db.expected_output([
    'New password:',
    'Retype new password:',
    'passwd: password updated successfully',
    ])
    db.note('\U0001f4cc', 'In production, you would enforce password complexity with PAM (Pluggable Authentication Modules) and use SSH key-based authentication instead of passwords.')
    db.production_note('Enterprise Linux servers use centralized identity providers (LDAP, Active Directory, Okta) instead of local user accounts. PAM integrates with these providers to enforce MFA and password policies.')

    db.h2('3d \u2014 Verify User Accounts')
    db.para('Confirm all accounts were created correctly:')
    db.code_block([
    '# List all users with home directories',
    'grep -E "dev1|dev2|dev3|devops1" /etc/passwd',
    '',
    '# Check group memberships',
    'id dev1',
    'id devops1',
    ])
    db.output_label()
    db.expected_output([
    'dev1:x:1001:1001::/home/dev1:/bin/bash',
    'dev2:x:1002:1002::/home/dev2:/bin/bash',
    'dev3:x:1003:1003::/home/dev3:/bin/bash',
    'devops1:x:1004:1004::/home/devops1:/bin/bash',
    '',
    'uid=1001(dev1) gid=1001(dev1) groups=1001(dev1),1001(developers)',
    'uid=1004(devops1) gid=1004(devops1) groups=1004(devops1),1001(developers),1002(devops)',
    ])

    db.checkpoint('All four users exist and devops1 is a member of both developers and devops groups.')

    db.h2('3e \u2014 Create a Shared Project Directory')
    db.para(
    'Create a shared directory where all developers can collaborate. '
    'The SGID (Set Group ID) bit ensures that new files inherit the group ownership:'
    )
    db.code_block([
    '# Create the shared directory',
    'sudo mkdir -p /srv/projects',
    '',
    '# Set ownership to root:developers',
    'sudo chown root:developers /srv/projects',
    '',
    '# Set permissions: rwx for owner and group, r-x for others',
    '# The SGID bit (2) ensures new files inherit the "developers" group',
    'sudo chmod 2775 /srv/projects',
    ])

    db.para('Verify the permissions:')
    db.code_block('ls -la /srv/')
    db.output_label()
    db.expected_output(['drwxrwsr-x 2 root developers 4096 Mar 14 10:30 projects'])

    db.para('The "s" in the group execute position confirms SGID is set.')

    db.h2('3f \u2014 Test the Permissions')
    db.para('Switch to dev1 and test file creation:')
    db.code_block([
    '# Switch to dev1',
    'su - dev1',
    '',
    '# Create a file in the shared directory',
    'touch /srv/projects/feature-plan.txt',
    'echo "Sprint 1 feature plan" > /srv/projects/feature-plan.txt',
    '',
    '# Verify group ownership was inherited',
    'ls -la /srv/projects/feature-plan.txt',
    '',
    '# Exit back to admin',
    'exit',
    ])
    db.output_label()
    db.expected_output([
    '-rw-rw-r-- 1 dev1 developers 22 Mar 14 10:35 /srv/projects/feature-plan.txt',
    ])
    db.para('The file should be owned by dev1:developers (not dev1:dev1) because of SGID.')

    db.h2('3g \u2014 Restrict Access to Sensitive Files')
    db.para('Create a DevOps-only configuration directory:')
    db.code_block([
    'sudo mkdir /srv/devops-config',
    'sudo chown root:devops /srv/devops-config',
    'sudo chmod 2770 /srv/devops-config',
    ])
    db.para('Test access:')
    db.code_block([
    '# devops1 should have access',
    'su - devops1',
    'ls /srv/devops-config',
    'exit',
    '',
    '# dev1 should be denied',
    'su - dev1',
    'ls /srv/devops-config  # Permission denied',
    'exit',
    ])
    db.output_label()
    db.expected_output([
    '# devops1 access:',
    'devops1@linux-admin-lab:~$ ls /srv/devops-config',
    '(empty directory listing \u2014 access granted)',
    '',
    '# dev1 access:',
    'dev1@linux-admin-lab:~$ ls /srv/devops-config',
    'ls: cannot open directory \'/srv/devops-config\': Permission denied',
    ])

    db.note('\U0001f512', 'This is the principle of least privilege in action. Developers can access shared project files but cannot read DevOps configuration. Each group has exactly the access it needs and nothing more.')

    db.summary_list([
    'Created developers and devops groups',
    'Provisioned four user accounts with appropriate group memberships',
    'Set up a shared project directory with SGID for automatic group inheritance',
    'Created a restricted DevOps-only directory demonstrating least-privilege access',
    'Verified that file permissions enforce access control correctly',
    ])


    # =====================================================================
    # STEP 4 — PACKAGE MANAGEMENT
    # =====================================================================
    db.h1('Step 4 \u2014 Package Management with apt')
    db.para(
    'Package management is how you install, update, and remove software on Linux. '
    'On Debian/Ubuntu systems, apt is the standard package manager.'
    )

    db.h2('4a \u2014 apt Command Reference')
    db.add_table(
    ['Command', 'Purpose'],
    [
    ['sudo apt update', 'Refresh the local package index from remote repositories'],
    ['sudo apt upgrade -y', 'Upgrade all installed packages to their latest versions'],
    ['sudo apt install <pkg>', 'Install a new package'],
    ['sudo apt remove <pkg>', 'Remove a package (keep config files)'],
    ['sudo apt purge <pkg>', 'Remove a package and its config files'],
    ['sudo apt autoremove', 'Remove packages that were installed as dependencies but are no longer needed'],
    ['apt search <keyword>', 'Search for packages by name or description'],
    ['apt show <pkg>', 'Show detailed information about a package'],
    ['dpkg -l', 'List all installed packages'],
    ]
    )

    db.note('\U0001f4cc', 'Always run sudo apt update before installing packages. This refreshes the package index so apt knows about the latest available versions.')

    db.h2('4b \u2014 Install nginx Web Server')
    db.para('Install nginx, the industry-standard web server and reverse proxy:')
    db.code_block([
    'sudo apt update',
    'sudo apt install nginx -y',
    ])
    db.output_label()
    db.expected_output([
    'Reading package lists... Done',
    'The following NEW packages will be installed:',
    '  nginx nginx-common nginx-core ...',
    'Setting up nginx (1.24.0-2ubuntu7) ...',
    ])

    db.para('Verify the installation:')
    db.code_block([
    '# Check the installed version',
    'nginx -v',
    '',
    '# Verify nginx is running',
    'systemctl status nginx',
    ])
    db.output_label()
    db.expected_output([
    'nginx version: nginx/1.24.0 (Ubuntu)',
    '',
    '\u25cf nginx.service - A high performance web server and a reverse proxy server',
    '     Loaded: loaded (/usr/lib/systemd/system/nginx.service; enabled; preset: enabled)',
    '     Active: active (running) since Fri 2026-03-14 10:15:00 UTC; 2min ago',
    ])

    db.checkpoint('nginx is installed and running. Confirm with systemctl status nginx showing "active (running)".')

    db.h2('4c \u2014 Install Administration Tools')
    db.para('Install a set of common sysadmin utilities:')
    db.code_block([
    'sudo apt install -y \\',
    '    htop \\        # Interactive process viewer (better than top)',
    '    tree \\        # Display directory structures as a tree',
    '    net-tools \\   # ifconfig, netstat, and other classic network tools',
    '    curl \\        # Command-line HTTP client',
    '    unzip          # Extract ZIP archives',
    ])
    db.output_label()
    db.expected_output([
    'The following NEW packages will be installed:',
    '  htop tree net-tools curl unzip',
    'Setting up htop (3.3.0-4build1) ...',
    'Setting up tree (2.1.1-2ubuntu3) ...',
    ])

    db.h2('4d \u2014 View Package Information')
    db.para('Check details about an installed package:')
    db.code_block([
    '# Show package details',
    'apt show nginx',
    '',
    '# List all files installed by a package',
    'dpkg -L nginx',
    '',
    '# Check which package owns a specific file',
    'dpkg -S /usr/sbin/nginx',
    ])
    db.output_label()
    db.expected_output([
    'Package: nginx',
    'Version: 1.24.0-2ubuntu7',
    'Description: small, powerful, scalable web/proxy server',
    '',
    'nginx-core: /usr/sbin/nginx',
    ])

    db.h2('4e \u2014 Remove a Package (Practice)')
    db.para('Install and then remove a test package to practice the removal workflow:')
    db.code_block([
    '# Install a small test package',
    'sudo apt install cowsay -y',
    '',
    '# Verify it works',
    'cowsay "Package management works!"',
    '',
    '# Remove it completely',
    'sudo apt purge cowsay -y',
    'sudo apt autoremove -y',
    ])
    db.output_label()
    db.expected_output([
    ' ____________________________',
    '< Package management works! >',
    ' ----------------------------',
    '        \\   ^__^',
    '         \\  (oo)\\_______',
    '            (__)\\       )\\/\\',
    '                ||----w |',
    '                ||     ||',
    '',
    'Removing cowsay (3.03+dfsg2-8) ...',
    ])

    db.note('\U0001f512', 'In production, every installed package increases the attack surface. Security best practice is to install only what is needed and remove everything else.')

    db.h2('4f \u2014 Check for Security Updates')
    db.para('List packages that have available security updates:')
    db.code_block('apt list --upgradable')
    db.output_label()
    db.expected_output([
    'Listing... Done',
    'libssl3/noble-updates 3.0.13-0ubuntu3.2 amd64 [upgradable from: 3.0.13-0ubuntu3.1]',
    '(your list may vary)',
    ])

    db.production_note('Enterprise servers automate patching with unattended-upgrades or Ansible playbooks. Security updates should be applied within 24\u201372 hours of release for critical CVEs.')

    db.summary_list([
    'Used apt to refresh package indexes and upgrade the system',
    'Installed nginx web server and administration tools',
    'Inspected package details and file ownership with dpkg',
    'Practised installing and removing packages cleanly',
    'Understood attack surface reduction through minimal package installation',
    ])


    # =====================================================================
    # STEP 5 — PROCESS MANAGEMENT AND SYSTEMD
    # =====================================================================
    db.h1('Step 5 \u2014 Process Management and systemd Services')
    db.para(
    'Linux uses systemd as its init system and service manager. Every background service '
    '(web servers, databases, logging daemons) is managed through systemd units. '
    'Understanding process management is critical for both administration and incident response.'
    )

    db.h2('5a \u2014 View Running Processes')
    db.para('Use the ps command to see what is running on the system:')
    db.code_block([
    '# Show all running processes with full details',
    'ps aux',
    '',
    '# Filter for a specific process',
    'ps aux | grep nginx',
    '',
    '# Interactive process viewer (press q to quit)',
    'htop',
    ])
    db.output_label()
    db.expected_output([
    'USER         PID %CPU %MEM    VSZ   RSS TTY      STAT START   TIME COMMAND',
    'root           1  0.0  0.3 168172 11840 ?        Ss   09:00   0:01 /sbin/init',
    'root         456  0.0  0.1   6892  3200 ?        Ss   09:00   0:00 /usr/sbin/sshd -D',
    'www-data     789  0.0  0.1  56784  5120 ?        S    10:15   0:00 nginx: worker process',
    ])

    db.para('Understanding the ps aux columns:')
    db.add_table(
    ['Column', 'Meaning'],
    [
    ['USER', 'The user running the process'],
    ['PID', 'Process ID (unique identifier)'],
    ['%CPU', 'CPU usage percentage'],
    ['%MEM', 'Memory usage percentage'],
    ['VSZ', 'Virtual memory size in KB'],
    ['RSS', 'Resident (physical) memory in KB'],
    ['STAT', 'Process state (S=sleeping, R=running, Z=zombie)'],
    ['COMMAND', 'The command that started the process'],
    ]
    )

    db.h2('5b \u2014 Manage nginx with systemctl')
    db.para('systemctl is the primary tool for managing systemd services:')
    db.code_block([
    '# Check the current status of nginx',
    'sudo systemctl status nginx',
    '',
    '# Stop nginx',
    'sudo systemctl stop nginx',
    '',
    '# Verify it stopped',
    'sudo systemctl status nginx',
    '',
    '# Start nginx',
    'sudo systemctl start nginx',
    '',
    '# Restart nginx (stop + start)',
    'sudo systemctl restart nginx',
    '',
    '# Reload configuration without downtime',
    'sudo systemctl reload nginx',
    ])
    db.output_label()
    db.expected_output([
    '# After stop:',
    '\u25cf nginx.service - A high performance web server and a reverse proxy server',
    '     Active: inactive (dead) since Fri 2026-03-14 10:20:00 UTC',
    '',
    '# After start:',
    '\u25cf nginx.service - A high performance web server and a reverse proxy server',
    '     Active: active (running) since Fri 2026-03-14 10:20:05 UTC',
    ])

    db.h2('5c \u2014 Enable and Disable Services')
    db.para('Enabling a service means it starts automatically at boot:')
    db.code_block([
    '# Check if nginx starts at boot',
    'sudo systemctl is-enabled nginx',
    '',
    '# Disable nginx from starting at boot',
    'sudo systemctl disable nginx',
    '',
    '# Re-enable nginx at boot',
    'sudo systemctl enable nginx',
    ])
    db.output_label()
    db.expected_output([
    'enabled',
    'Removed /etc/systemd/system/multi-user.target.wants/nginx.service.',
    'Created symlink /etc/systemd/system/multi-user.target.wants/nginx.service ...',
    ])

    db.note('\U0001f4cc', 'is-enabled returns "enabled" or "disabled". In production, every service that should be running must be enabled so it survives a reboot. Unused services should be disabled to reduce the attack surface.')

    db.h2('5d \u2014 List All Services')
    db.code_block([
    '# List all active services',
    'systemctl list-units --type=service --state=running',
    '',
    '# List failed services (critical for troubleshooting)',
    'systemctl --failed',
    ])
    db.output_label()
    db.expected_output([
    'UNIT                     LOAD   ACTIVE SUB     DESCRIPTION',
    'cron.service             loaded active running Regular background program processing daemon',
    'nginx.service            loaded active running A high performance web server ...',
    'ssh.service              loaded active running OpenBSD Secure Shell server',
    'rsyslog.service          loaded active running System Logging Service',
    ])

    db.h2('5e \u2014 Create a Custom systemd Service')
    db.para('Create a simple health-check service that writes a timestamp to a file every 60 seconds:')

    db.para('First, create the script:')
    db.code_block([
    'sudo tee /usr/local/bin/health-check.sh > /dev/null << \'SCRIPT\'',
    '#!/bin/bash',
    'while true; do',
    '    echo "$(date): System healthy - Load: $(uptime | awk -F\'load average:\' \'{print $2}\')" \\',
    '        >> /var/log/health-check.log',
    '    sleep 60',
    'done',
    'SCRIPT',
    '',
    'sudo chmod +x /usr/local/bin/health-check.sh',
    ])

    db.para('Now create the systemd unit file:')
    db.code_block([
    'sudo tee /etc/systemd/system/health-check.service > /dev/null << \'UNIT\'',
    '[Unit]',
    'Description=System Health Check Service',
    'After=network.target',
    '',
    '[Service]',
    'Type=simple',
    'ExecStart=/usr/local/bin/health-check.sh',
    'Restart=on-failure',
    'RestartSec=5',
    'User=root',
    'StandardOutput=journal',
    '',
    '[Install]',
    'WantedBy=multi-user.target',
    'UNIT',
    ])

    db.para('Understanding the unit file sections:')
    db.add_table(
    ['Section', 'Directive', 'Purpose'],
    [
    ['[Unit]', 'Description', 'Human-readable name for the service'],
    ['[Unit]', 'After=network.target', 'Start this service after networking is up'],
    ['[Service]', 'Type=simple', 'The process runs in the foreground'],
    ['[Service]', 'ExecStart', 'The command to start the service'],
    ['[Service]', 'Restart=on-failure', 'Automatically restart if the process crashes'],
    ['[Service]', 'RestartSec=5', 'Wait 5 seconds before restarting'],
    ['[Install]', 'WantedBy=multi-user.target', 'Enable in the standard multi-user boot target'],
    ]
    )

    db.h2('5f \u2014 Start and Enable the Custom Service')
    db.code_block([
    '# Reload systemd to pick up the new unit file',
    'sudo systemctl daemon-reload',
    '',
    '# Start the health check service',
    'sudo systemctl start health-check',
    '',
    '# Enable it at boot',
    'sudo systemctl enable health-check',
    '',
    '# Check its status',
    'sudo systemctl status health-check',
    ])
    db.output_label()
    db.expected_output([
    '\u25cf health-check.service - System Health Check Service',
    '     Loaded: loaded (/etc/systemd/system/health-check.service; enabled; preset: enabled)',
    '     Active: active (running) since Fri 2026-03-14 10:30:00 UTC; 5s ago',
    '   Main PID: 2345 (health-check.sh)',
    ])

    db.para('Wait 60 seconds, then verify the log:')
    db.code_block('cat /var/log/health-check.log')
    db.output_label()
    db.expected_output([
    'Fri Mar 14 10:30:00 UTC 2026: System healthy - Load:  0.08, 0.03, 0.01',
    'Fri Mar 14 10:31:00 UTC 2026: System healthy - Load:  0.05, 0.03, 0.01',
    ])

    db.checkpoint('The health-check service is running and populating /var/log/health-check.log.')

    db.note('\U0001f512', 'Custom systemd services should always specify a non-root User when possible. Running services as root is a security risk \u2014 if the service is compromised, the attacker has full system access.')

    db.h2('5g \u2014 Kill and Manage Processes')
    db.para('Practice process management commands:')
    db.code_block([
    '# Find the PID of a process',
    'pgrep -a nginx',
    '',
    '# Send a signal to a process (SIGHUP = reload config)',
    'sudo kill -HUP $(pgrep -f "nginx: master")',
    '',
    '# Kill a process gracefully (SIGTERM)',
    'sudo kill $(pgrep -f health-check.sh)',
    '',
    '# systemd will restart it because of Restart=on-failure',
    'sudo systemctl status health-check',
    ])
    db.output_label()
    db.expected_output([
    '# After kill, systemd restarts it automatically:',
    '\u25cf health-check.service - System Health Check Service',
    '     Active: active (running) since Fri 2026-03-14 10:35:05 UTC; 2s ago',
    '   Main PID: 2456 (health-check.sh)   <-- note: new PID',
    ])

    db.summary_list([
    'Viewed and filtered running processes with ps and htop',
    'Managed nginx with systemctl: start, stop, restart, reload, enable, disable',
    'Created a custom systemd service unit file with auto-restart',
    'Started, enabled, and verified the custom health-check service',
    'Practised process signalling with kill and pgrep',
    ])


    # =====================================================================
    # STEP 6 — SCHEDULED TASKS WITH CRON
    # =====================================================================
    db.h1('Step 6 \u2014 Scheduled Tasks with Cron')
    db.para(
    'Cron is the standard Linux task scheduler. It runs commands at specified intervals \u2014 '
    'perfect for backups, log rotation, cleanup scripts, and security scans.'
    )

    db.h2('6a \u2014 Cron Syntax')
    db.para('A cron schedule has five time fields followed by the command:')
    db.code_block([
    '# +----- minute (0-59)',
    '# | +--- hour (0-23)',
    '# | | +- day of month (1-31)',
    '# | | | +- month (1-12)',
    '# | | | | +- day of week (0-7, 0 and 7 = Sunday)',
    '# | | | | |',
    '# * * * * *  command',
    ])

    db.para('Common schedule examples:')
    db.add_table(
    ['Schedule', 'Meaning'],
    [
    ['*/5 * * * *', 'Every 5 minutes'],
    ['0 * * * *', 'Every hour on the hour'],
    ['0 2 * * *', 'Daily at 2:00 AM'],
    ['0 0 * * 0', 'Weekly on Sunday at midnight'],
    ['0 0 1 * *', 'Monthly on the 1st at midnight'],
    ['30 3 * * 1-5', 'Weekdays at 3:30 AM'],
    ]
    )

    db.h2('6b \u2014 Create a Backup Script')
    db.para('Create a script that backs up the shared project directory:')
    db.code_block([
    'sudo tee /usr/local/bin/backup-projects.sh > /dev/null << \'SCRIPT\'',
    '#!/bin/bash',
    '# NovaTech Project Backup Script',
    'BACKUP_DIR="/var/backups/projects"',
    'SOURCE_DIR="/srv/projects"',
    'TIMESTAMP=$(date +%Y%m%d_%H%M%S)',
    'BACKUP_FILE="${BACKUP_DIR}/projects_${TIMESTAMP}.tar.gz"',
    '',
    '# Create backup directory if it does not exist',
    'mkdir -p "${BACKUP_DIR}"',
    '',
    '# Create compressed archive',
    'tar -czf "${BACKUP_FILE}" -C "$(dirname ${SOURCE_DIR})" "$(basename ${SOURCE_DIR})"',
    '',
    '# Remove backups older than 7 days',
    'find "${BACKUP_DIR}" -name "*.tar.gz" -mtime +7 -delete',
    '',
    '# Log the backup',
    'logger -t backup "Project backup created: ${BACKUP_FILE}"',
    '',
    'echo "Backup completed: ${BACKUP_FILE}"',
    'SCRIPT',
    '',
    'sudo chmod +x /usr/local/bin/backup-projects.sh',
    ])

    db.h2('6c \u2014 Test the Backup Script')
    db.code_block([
    '# Run the script manually first',
    'sudo /usr/local/bin/backup-projects.sh',
    '',
    '# Verify the backup was created',
    'ls -la /var/backups/projects/',
    '',
    '# Verify the backup contents',
    'tar -tzf /var/backups/projects/projects_*.tar.gz',
    ])
    db.output_label()
    db.expected_output([
    'Backup completed: /var/backups/projects/projects_20260314_103500.tar.gz',
    '',
    'projects/',
    'projects/feature-plan.txt',
    ])

    db.action_box('Run the backup script and verify the tar.gz file contains the expected files from /srv/projects.')

    db.h2('6d \u2014 Schedule the Backup with Cron')
    db.para('Add a cron job to run the backup daily at 2:00 AM:')
    db.code_block([
    '# Edit the root crontab',
    'sudo crontab -e',
    ])
    db.para('Add this line at the bottom of the file:')
    db.code_block('0 2 * * * /usr/local/bin/backup-projects.sh >> /var/log/backup-cron.log 2>&1')

    db.para('Verify the cron job was saved:')
    db.code_block('sudo crontab -l')
    db.output_label()
    db.expected_output([
    '# m h  dom mon dow   command',
    '0 2 * * * /usr/local/bin/backup-projects.sh >> /var/log/backup-cron.log 2>&1',
    ])

    db.h2('6e \u2014 Quick Test Cron Job')
    db.para('To verify cron is working without waiting until 2 AM, add a temporary job that runs every minute:')
    db.code_block([
    '# Add a test job that runs every minute',
    'sudo crontab -e',
    '# Add: * * * * * echo "Cron test: $(date)" >> /tmp/cron-test.log',
    ])
    db.para('Wait 2 minutes, then verify:')
    db.code_block('cat /tmp/cron-test.log')
    db.output_label()
    db.expected_output([
    'Cron test: Fri Mar 14 10:40:01 UTC 2026',
    'Cron test: Fri Mar 14 10:41:01 UTC 2026',
    ])
    db.para('Remove the test job after verification.')

    db.note('\U0001f512', 'Cron jobs run with the privileges of the user whose crontab they belong to. The root crontab runs as root. Never put unnecessary commands in the root crontab \u2014 if compromised, the attacker gets scheduled root execution.')

    db.summary_list([
    'Learned cron scheduling syntax with five time fields',
    'Created an automated backup script with log rotation',
    'Scheduled the backup to run daily at 2:00 AM via cron',
    'Verified cron execution with a temporary test job',
    ])


    # =====================================================================
    # STEP 7 — LOG MANAGEMENT AND AUDITING
    # =====================================================================
    db.h1('Step 7 \u2014 Log Management and Auditing')
    db.para(
    'Logs are the foundation of security monitoring and incident response. '
    'Linux systems generate logs through two primary mechanisms: the systemd journal '
    '(queried with journalctl) and the traditional syslog system (files in /var/log).'
    )

    db.h2('7a \u2014 Understand /var/log')
    db.para('List the log files on the system:')
    db.code_block('ls -la /var/log/')
    db.output_label()
    db.expected_output([
    'total 1284',
    'drwxrwxr-x  9 root   syslog  4096 Mar 14 10:00 .',
    '-rw-r-----  1 syslog adm    45678 Mar 14 10:45 auth.log',
    '-rw-r-----  1 syslog adm      234 Mar 14 09:00 kern.log',
    '-rw-r-----  1 syslog adm    12345 Mar 14 10:45 syslog',
    'drwxr-xr-x  2 root   adm     4096 Mar 14 10:15 nginx/',
    ])

    db.para('Key log files every administrator must know:')
    db.add_table(
    ['Log File', 'Contents', 'Security Use'],
    [
    ['/var/log/syslog', 'General system messages from all services', 'Primary log for troubleshooting'],
    ['/var/log/auth.log', 'Authentication events (logins, sudo, SSH)', 'Detect brute-force attacks and unauthorised access'],
    ['/var/log/kern.log', 'Kernel messages (hardware, drivers)', 'Detect hardware failures and kernel exploits'],
    ['/var/log/dpkg.log', 'Package installation and removal history', 'Audit software changes'],
    ['/var/log/nginx/', 'nginx access and error logs', 'Detect web attacks and errors'],
    ['/var/log/lastlog', 'Last login time for each user', 'Detect dormant account usage'],
    ['/var/log/wtmp', 'Login/logout history (read with last)', 'Full login audit trail'],
    ]
    )

    db.incident_ref('In the 2021 Log4Shell vulnerability (CVE-2021-44228), attackers injected malicious payloads into log messages. Centralised log monitoring was the primary way organizations detected exploitation attempts.')

    db.h2('7b \u2014 Analyse Authentication Logs')
    db.para('Authentication logs are the most security-critical logs on any system:')
    db.code_block([
    '# View the last 20 lines of auth.log',
    'sudo tail -20 /var/log/auth.log',
    '',
    '# Search for sudo usage',
    'sudo grep "sudo" /var/log/auth.log',
    '',
    '# Search for failed login attempts',
    'sudo grep "Failed password" /var/log/auth.log',
    '',
    '# Search for successful SSH logins',
    'sudo grep "Accepted" /var/log/auth.log',
    ])
    db.output_label()
    db.expected_output([
    'Mar 14 10:30:01 linux-admin-lab sudo:    admin : TTY=pts/0 ; PWD=/home/admin ; ...',
    'Mar 14 10:35:00 linux-admin-lab su: (to dev1) admin on pts/0',
    ])

    db.note('\U0001f512', 'In a security investigation, auth.log is the first file you check. Multiple "Failed password" entries from the same IP indicate a brute-force attack. Unexpected "sudo" entries may indicate privilege escalation.')

    db.h2('7c \u2014 Use journalctl for systemd Logs')
    db.para('journalctl is the modern way to query logs on systemd-based systems:')
    db.code_block([
    '# View logs from the current boot only',
    'sudo journalctl -b',
    '',
    '# View logs for a specific service',
    'sudo journalctl -u nginx',
    '',
    '# View logs for the custom health-check service',
    'sudo journalctl -u health-check',
    '',
    '# View logs from the last 30 minutes',
    'sudo journalctl --since "30 minutes ago"',
    '',
    '# View logs in real-time (like tail -f)',
    'sudo journalctl -f',
    '',
    '# View only error-level messages and above',
    'sudo journalctl -p err',
    ])
    db.output_label()
    db.expected_output([
    '# journalctl -u nginx output:',
    'Mar 14 10:15:00 linux-admin-lab systemd[1]: Starting A high performance web server...',
    'Mar 14 10:15:00 linux-admin-lab systemd[1]: Started A high performance web server...',
    '',
    '# journalctl -u health-check output:',
    'Mar 14 10:30:00 linux-admin-lab systemd[1]: Started System Health Check Service.',
    ])

    db.para('Useful journalctl priority levels:')
    db.add_table(
    ['Priority', 'Level', 'Meaning'],
    [
    ['0', 'emerg', 'System is unusable'],
    ['1', 'alert', 'Action must be taken immediately'],
    ['2', 'crit', 'Critical conditions'],
    ['3', 'err', 'Error conditions'],
    ['4', 'warning', 'Warning conditions'],
    ['5', 'notice', 'Normal but significant condition'],
    ['6', 'info', 'Informational messages'],
    ['7', 'debug', 'Debug-level messages'],
    ]
    )

    db.h2('7d \u2014 Check Login History')
    db.para('Use dedicated commands to review user login history:')
    db.code_block([
    '# Show recent logins',
    'last',
    '',
    '# Show recent failed logins',
    'sudo lastb',
    '',
    '# Show the last login time for each user',
    'lastlog',
    '',
    '# Show who is currently logged in',
    'who',
    'w',
    ])
    db.output_label()
    db.expected_output([
    'admin    pts/0        10.0.2.2         Fri Mar 14 09:00   still logged in',
    'dev1     pts/1        10.0.2.2         Fri Mar 14 10:35 - 10:36  (00:01)',
    'reboot   system boot  6.8.0-xx-generic Fri Mar 14 09:00   still running',
    ])

    db.h2('7e \u2014 Generate Log Activity for Analysis')
    db.para('Generate some audit events by switching between users and running commands:')
    db.code_block([
    '# Generate sudo events',
    'sudo ls /root',
    '',
    '# Generate an SSH event (login as dev1)',
    'su - dev1 -c "echo logged in as dev1"',
    '',
    '# Generate a failed sudo attempt',
    'su - dev1 -c "sudo ls /root"  # will fail (dev1 has no sudo)',
    '',
    '# Now check the logs',
    'sudo tail -20 /var/log/auth.log',
    ])
    db.output_label()
    db.expected_output([
    'logged in as dev1',
    'dev1 is not in the sudoers file. This incident will be reported.',
    '',
    '# auth.log shows:',
    'Mar 14 10:50:01 linux-admin-lab sudo:    admin : TTY=pts/0 ; ...; COMMAND=/usr/bin/ls /root',
    'Mar 14 10:50:10 linux-admin-lab sudo:    dev1 : user NOT in sudoers ; ...; COMMAND=/usr/bin/ls /root',
    ])

    db.action_box('Generate a failed sudo attempt from dev1 and find the "NOT in sudoers" entry in /var/log/auth.log.')

    db.h2('7f \u2014 Verify the Backup Log Entry')
    db.para('Confirm the backup script wrote to syslog via the logger command:')
    db.code_block('sudo grep "backup" /var/log/syslog')
    db.output_label()
    db.expected_output([
    'Mar 14 10:35:00 linux-admin-lab backup: Project backup created: /var/backups/projects/projects_20260314_103500.tar.gz',
    ])

    db.production_note('In production, logs are forwarded to a centralised SIEM (Splunk, Elastic Security, AWS CloudWatch) for real-time correlation and alerting across all servers.')

    db.summary_list([
    'Identified key log files in /var/log and their security relevance',
    'Analysed authentication logs for sudo usage and login attempts',
    'Queried systemd journal with journalctl for service-specific and time-filtered logs',
    'Reviewed login history with last, lastb, and lastlog',
    'Generated and traced audit events through the logging system',
    ])


    # =====================================================================
    # STEP 8 — VERIFICATION
    # =====================================================================
    db.h1('Step 8 \u2014 Verification and Best Practice Review')

    db.h2('8a \u2014 Verify Everything is Working')
    db.para('Run through this checklist to confirm your server is fully configured:')
    db.code_block([
    '# 1. All users exist with correct groups',
    'id dev1 && id dev2 && id dev3 && id devops1',
    '',
    '# 2. Shared directory has correct permissions',
    'ls -la /srv/',
    '',
    '# 3. nginx is running and enabled',
    'systemctl is-active nginx && systemctl is-enabled nginx',
    '',
    '# 4. Custom health-check service is running',
    'systemctl is-active health-check',
    '',
    '# 5. Cron backup job is scheduled',
    'sudo crontab -l | grep backup',
    '',
    '# 6. Backup file exists',
    'ls /var/backups/projects/',
    '',
    '# 7. Health check log is populating',
    'cat /var/log/health-check.log',
    ])
    db.output_label()
    db.expected_output([
    '# Users:',
    'uid=1001(dev1) gid=1001(dev1) groups=1001(dev1),1001(developers)',
    'uid=1004(devops1) gid=1004(devops1) groups=1004(devops1),1001(developers),1002(devops)',
    '',
    '# Shared directory:',
    'drwxrwsr-x 2 root developers 4096 Mar 14 10:30 projects',
    'drwxrws--- 2 root devops     4096 Mar 14 10:32 devops-config',
    '',
    '# Services:',
    'active',
    'enabled',
    'active',
    '',
    '# Cron:',
    '0 2 * * * /usr/local/bin/backup-projects.sh >> /var/log/backup-cron.log 2>&1',
    ])

    db.checkpoint('All 7 verification checks pass. Your NovaTech server is fully configured.')

    db.h2('8b \u2014 Best Practice Notes')
    db.add_table(
    ['Control', 'What It Protects', 'Priority'],
    [
    ['Least-privilege permissions (groups + SGID)', 'Prevents unauthorized file access', 'Critical'],
    ['SSH key-based auth (covered in Module 1.2)', 'Prevents password brute-force attacks', 'Critical'],
    ['Minimal package installation', 'Reduces attack surface', 'High'],
    ['Service enable/disable management', 'Ensures only needed services run at boot', 'High'],
    ['Automated backups with cron', 'Protects against data loss and ransomware', 'High'],
    ['Centralized log monitoring', 'Enables detection of unauthorized activity', 'High'],
    ['Non-root service accounts', 'Limits blast radius of service compromise', 'High'],
    ['Regular apt upgrade + security patches', 'Closes known vulnerabilities', 'Medium'],
    ['SIEM integration for auth.log', 'Detects brute-force and privilege escalation', 'Medium'],
    ]
    )


    # =====================================================================
    # STEP 9 — SECURITY ASSESSMENT (Portfolio PDF)
    # =====================================================================
    db.h1('Step 9 \u2014 Security Assessment (Portfolio Deliverable)')

    db.para(
    'Generate a professional security assessment of your NovaTech server configuration. '
    'This PDF documents what you built, what security controls are in place, and what gaps remain \u2014 '
    'exactly like a real infrastructure security assessment.'
    )

    db.h2('9a \u2014 Install fpdf2')
    db.code_block('pip install fpdf2', lang='bash')

    db.h2('9b \u2014 Generate the Assessment')
    db.para('Create a file called generate_report.py with the following content and run it with python3 generate_report.py:')
    db.code_block([
    'from fpdf import FPDF',
    'from datetime import date',
    '',
    'class SecurityReport(FPDF):',
    '    def header(self):',
    "        self.set_font('Helvetica', 'B', 12)",
    "        self.cell(0, 10, 'NovaTech - Linux Server Security Assessment', align='C', new_x='LMARGIN', new_y='NEXT')",
    '        self.ln(5)',
    '',
    '    def finding(self, id, title, severity, component, evidence, risk, fix):',
    "        colors = {'Critical': (180,0,0), 'High': (200,100,0), 'Medium': (180,150,0), 'Low': (0,100,0)}",
    '        r,g,b = colors.get(severity, (0,0,0))',
    "        self.set_font('Helvetica', 'B', 11)",
    '        self.set_text_color(r,g,b)',
    '        self.cell(0, 8, f"{id}: {title} [{severity}]", new_x=\'LMARGIN\', new_y=\'NEXT\')',
    '        self.set_text_color(0,0,0)',
    "        self.set_font('Helvetica', '', 9)",
    '        self.cell(0, 6, f"Component: {component}", new_x=\'LMARGIN\', new_y=\'NEXT\')',
    '        W = self.w - self.l_margin - self.r_margin',
    '        self.multi_cell(W, 5, f"Evidence: {evidence}")',
    '        self.multi_cell(W, 5, f"Risk: {risk}")',
    '        self.multi_cell(W, 5, f"Remediation: {fix}")',
    '        self.ln(3)',
    '',
    'pdf = SecurityReport("P", "mm", "Letter")',
    'pdf.set_auto_page_break(auto=True, margin=20)',
    'pdf.set_margins(20, 20, 20)',
    'pdf.add_page()',
    'W = pdf.w - pdf.l_margin - pdf.r_margin',
    "pdf.set_font('Helvetica', '', 10)",
    'pdf.cell(0, 8, f"Assessor: [Your Name]", new_x=\'LMARGIN\', new_y=\'NEXT\')',
    'pdf.cell(0, 8, f"Date: {date.today().isoformat()}", new_x=\'LMARGIN\', new_y=\'NEXT\')',
    'pdf.cell(0, 8, "Scope: NovaTech shared Linux development server (Ubuntu 24.04)", new_x=\'LMARGIN\', new_y=\'NEXT\')',
    'pdf.ln(5)',
    '',
    "pdf.set_font('Helvetica', 'B', 14)",
    'pdf.cell(0, 10, "Executive Summary", new_x=\'LMARGIN\', new_y=\'NEXT\')',
    "pdf.set_font('Helvetica', '', 10)",
    'pdf.multi_cell(W, 5, "This assessment evaluated the security posture of the NovaTech shared Linux development server. '
    'The server hosts 5 user accounts across 2 groups, runs nginx, a custom health-check service, and automated backups. '
    '4 findings were identified: password-based SSH authentication, services running as root, no centralized log forwarding, '
    'and world-readable /tmp without noexec mount option. Least-privilege file permissions and automated backups are correctly implemented.")',
    'pdf.ln(5)',
    '',
    "pdf.set_font('Helvetica', 'B', 14)",
    'pdf.cell(0, 10, "Findings", new_x=\'LMARGIN\', new_y=\'NEXT\')',
    '',
    'pdf.finding("HIGH-1", "SSH Uses Password Authentication", "High",',
    '    "sshd_config (/etc/ssh/sshd_config)",',
    '    "PasswordAuthentication is set to yes. No SSH keys are configured for any user.",',
    '    "Brute-force attacks can succeed against weak passwords. Credential stuffing is trivially easy.",',
    '    "Disable PasswordAuthentication, configure SSH key pairs for all users, and enable fail2ban.")',
    '',
    'pdf.finding("HIGH-2", "Custom Service Runs as Root", "High",',
    '    "health-check.service (User=root)",',
    '    "The health-check systemd unit specifies User=root. If the script is compromised, the attacker has full system access.",',
    '    "Compromised service = full root access. Violates principle of least privilege.",',
    '    "Create a dedicated service account (e.g., healthcheck) with minimal permissions. Update the unit file to User=healthcheck.")',
    '',
    'pdf.finding("MED-1", "No Centralized Log Forwarding", "Medium",',
    '    "rsyslog configuration",',
    '    "All logs are stored locally only. No SIEM or remote syslog destination is configured.",',
    '    "If the server is compromised, the attacker can delete local logs to cover their tracks.",',
    '    "Configure rsyslog to forward logs to a centralized SIEM (Splunk, Elastic, CloudWatch). Ensure log integrity with log signing.")',
    '',
    'pdf.finding("MED-2", "/tmp Is World-Writable Without noexec", "Medium",',
    '    "/tmp mount options (fstab)",',
    '    "mount | grep tmp shows /tmp is mounted without noexec, nosuid, or nodev options.",',
    '    "Attackers commonly stage and execute payloads from /tmp because any user can write there.",',
    '    "Add noexec,nosuid,nodev mount options for /tmp in /etc/fstab. Remount with mount -o remount /tmp.")',
    '',
    'pdf.output("linux_server_assessment.pdf")',
    'print("PDF saved: linux_server_assessment.pdf")',
    ], lang='python')

    db.output_label()
    db.expected_output([
    'PDF saved: linux_server_assessment.pdf',
    ])

    db.action_box('Open linux_server_assessment.pdf, replace [Your Name] with your actual name, and review the findings.')

    db.note('\U0001f4a1', 'This assessment follows the standard pentest finding format (Severity, Component, Evidence, Risk, Remediation). It demonstrates your ability to assess infrastructure security using the same methodology used by consulting firms.')

    db.production_note('Enterprise security assessments are typically delivered as PDF reports with executive summaries, technical findings, and remediation roadmaps. The format you generated here matches what consulting firms deliver to clients.')


    # =====================================================================
    # STEP 10 — GIT REPOSITORY (Portfolio)
    # =====================================================================
    db.h1('Step 10 \u2014 Git Repository (Portfolio)')
    db.para(
    'If you want to showcase this project on GitHub, initialize a Git repository and commit all artifacts. '
    'This step is done all at once at the end \u2014 no commits were needed during the project.'
    )

    db.code_block([
    '# Initialize the repository',
    'git init',
    'git branch -M main',
    '',
    '# Create .gitignore',
    'cat > .gitignore << \'EOF\'',
    'venv/',
    '__pycache__/',
    '*.pyc',
    '.env',
    'EOF',
    '',
    '# Create a README',
    'cat > README.md << \'EOF\'',
    '# NovaTech - Linux Server Security Assessment',
    '',
    '## Overview',
    'Provisioned and secured a shared Linux development server for a 5-person team.',
    'Configured users, groups, services, automated backups, and centralized logging.',
    '',
    '## Key Findings',
    '- **HIGH-1**: SSH uses password authentication (should use key-based auth)',
    '- **HIGH-2**: Custom health-check service runs as root (should use dedicated service account)',
    '- **MED-1**: No centralized log forwarding (logs stored locally only)',
    '- **MED-2**: /tmp mounted without noexec (attackers can stage payloads)',
    '',
    '## Controls Implemented',
    '- Least-privilege file permissions with SGID on shared directories',
    '- Automated daily backups with 7-day retention via cron',
    '- Custom systemd service with auto-restart on failure',
    '- nginx managed via systemctl with boot persistence',
    '',
    '## Deliverables',
    '- `linux_server_assessment.pdf` - Professional security assessment',
    '- `backup-projects.sh` - Automated backup script with log rotation',
    '- `health-check.service` - Custom systemd unit file',
    '',
    '## Tools Used',
    'Ubuntu Server 24.04, apt, systemctl, cron, journalctl, rsyslog, fpdf2',
    'EOF',
    '',
    '# Stage and commit',
    'git add .gitignore README.md',
    'git add linux_server_assessment.pdf generate_report.py',
    'git commit -m "Module 1.1: Linux Systems Administration Security Assessment"',
    ])
    db.output_label()
    db.expected_output([
    'Initialized empty Git repository in /home/admin/linux-admin-lab/.git/',
    '[main (root-commit) a1b2c3d] Module 1.1: Linux Systems Administration Security Assessment',
    ' 4 files changed, 85 insertions(+)',
    ])

    db.para('Your repository is now ready to push to GitHub if desired. The README provides context for anyone reviewing your work.')


    # ── CLEANUP ───────────────────────────────────────────────────────────
    db.h1('Cleanup')
    db.para('When you are finished with the lab, you can either:')
    db.bullet('Keep the VM for future labs (recommended) \u2014 simply shut down with sudo shutdown -h now')
    db.bullet('Delete the VM entirely \u2014 right-click in VirtualBox and select Remove > Delete all files')

    db.note('\U0001f4cc', 'If you plan to continue with Module 1.2 (Linux Hardening), keep this VM. You will harden the same server by applying CIS Benchmarks, configuring SSH key authentication, and setting up AppArmor.')


    # ── PROJECT COMPLETE ──────────────────────────────────────────────────
    db.h1('Project Complete')
    db.para('Congratulations \u2014 you have completed Module 1.1: Linux Systems Administration Fundamentals.')
    db.para('')
    db.para('You built and fully configured a production-style Linux server:')
    db.bullet('Stood up an Ubuntu Server 24.04 LTS VM with SSH access')
    db.bullet('Navigated the filesystem hierarchy and identified security-critical files')
    db.bullet('Created 5 user accounts across 2 groups with least-privilege permissions and SGID')
    db.bullet('Installed and managed nginx and administration tools with apt')
    db.bullet('Created a custom systemd service with auto-restart capabilities')
    db.bullet('Scheduled automated backups with cron and verified execution')
    db.bullet('Queried and analysed logs with journalctl, auth.log, and login history commands')
    db.bullet('Produced a PDF security assessment with 4 findings and remediations')
    db.bullet('Set up a Git repository with README for portfolio use')
    db.para('')

    db.para('Portfolio deliverables:')
    db.bullet('linux_server_assessment.pdf \u2014 Professional security assessment')
    db.bullet('Git repository with README \u2014 ready for GitHub')
    db.para('')

    db.note('\U0001f4a1', 'Next module: Module 1.2 \u2014 Linux Hardening & CIS Compliance. You will apply CIS Benchmarks to this same server, configure SSH key-based authentication, disable unnecessary services, and set up AppArmor.')


    # =====================================================================
    # SAVE
    # =====================================================================
    output_dir = r'C:\Users\samue\OneDrive\Desktop\Projects\cybersecurity_engineer_architect_training'



    # Save
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    db.save(
        os.path.join(base, 'docx', '1.1_Linux-Systems-Admin-Fundamentals-Project.docx'),
        os.path.join(base, 'markdown', '1.1_Linux-Systems-Admin-Fundamentals-Project.md'),
    )


if __name__ == '__main__':
    generate()
