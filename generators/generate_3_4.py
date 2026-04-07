"""
Generates Module 3.4 — Application STIGs
Cybersecurity Engineer & Architect Training Protocol
"""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from docx_helper import DocumentBuilder


def generate():
    db = DocumentBuilder()

    db.add_title('Application STIGs')
    db.para('Module 3.4 — Cybersecurity Engineer & Architect Training Protocol | Phase 3: STIG Implementation')
    db.add_empty()

    # ── Project Overview ─────────────────────────────────────────────────
    db.h1('Project Overview')

    db.h2('Scenario')
    db.para(
    'IronShield Defense has hardened the operating systems (Module 3.2) and network devices (Module 3.3) '
    'in their authorization boundary, but the application layer remains unhardened. The system hosts a '
    'web application running on Apache HTTP Server backed by PostgreSQL, and all workstations use Google '
    'Chrome as the managed browser. A recent penetration test revealed that the Apache server was leaking '
    'version information, PostgreSQL accepted unencrypted connections, and Chrome had no managed policy '
    'preventing users from installing unapproved extensions. The AO has issued a POA&M requiring full '
    'application-level STIG compliance within 30 days. You must apply the Apache Server STIG, PostgreSQL '
    'STIG, and Google Chrome STIG in a lab environment, validate compliance with SCC scans, remediate '
    'all CAT I and CAT II findings, and produce completed checklists with documented justifications.'
    )

    db.h2('Our Solution')
    db.para(
    'You will build a complete web application stack in the IronShield lab: Apache 2.4 serving a sample '
    'application, PostgreSQL 15 as the database backend, and Chrome with managed enterprise policies. '
    'Each application will be hardened against its respective DISA STIG, validated with SCAP Compliance '
    'Checker (SCC) or manual checks, and all findings will be documented in STIG Viewer checklists. '
    'Not Applicable (N/A) findings will include written justifications as required by the AO.'
    )

    db.h2('About the Project')
    db.add_table(
    ['Attribute', 'Detail'],
    [
    ['Environment', 'Ubuntu 22.04 VM with Apache 2.4, PostgreSQL 15, Chrome'],
    ['Tools', 'SCC 5.x, STIG Viewer 2.x, OpenSSL, pg_hba.conf, Chrome GPO/JSON policy'],
    ['Difficulty', 'Intermediate'],
    ['Focus', 'Application hardening, TLS configuration, database security, browser policy'],
    ['Prerequisites', 'Module 3.1 (STIG Fundamentals), Module 3.2 (OS STIGs)'],
    ],
    )

    db.h2('Steps To Be Performed')
    db.numbered('Set up the application stack (Apache, PostgreSQL, Chrome)')
    db.numbered('Apply the Apache Server 2.4 STIG (TLS, modules, directories, logging)')
    db.numbered('Apply the PostgreSQL STIG (authentication, auditing, encryption, access control)')
    db.numbered('Apply the Google Chrome STIG via managed enterprise policy')
    db.numbered('Run SCC scans against each application')
    db.numbered('Remediate all CAT I and CAT II findings')
    db.numbered('Document Not Applicable justifications')
    db.numbered('Produce completed STIG Viewer checklists')
    db.numbered('Generate compliance reports and commit artifacts')

    db.h2('Tools & Technologies Used')
    db.add_table(
    ['Tool / Technology', 'Purpose'],
    [
    ['Apache HTTP Server 2.4', 'Web server to be hardened per Apache STIG'],
    ['PostgreSQL 15', 'Database server to be hardened per PostgreSQL STIG'],
    ['Google Chrome', 'Managed browser hardened via Chrome STIG'],
    ['SCAP Compliance Checker (SCC)', 'Automated STIG compliance scanning'],
    ['STIG Viewer 2.x', 'Checklist management and documentation'],
    ['OpenSSL', 'TLS certificate generation and validation'],
    ['mod_ssl / mod_headers', 'Apache TLS and security header modules'],
    ['pg_hba.conf / postgresql.conf', 'PostgreSQL authentication and configuration'],
    ],
    )

    db.h2('Estimated Time & Cost')
    db.add_table(
    ['Item', 'Detail'],
    [
    ['Estimated Time', '4-5 hours'],
    ['Compute Cost', 'Free (local VM)'],
    ['Software', 'All free / open-source (except SCC — DoD-distributed)'],
    ['STIG Downloads', 'Free from public.cyber.mil'],
    ],
    )

    db.h2('Lab Architecture')
    db.add_diagram(
    '+----------------------------------------------------------------------+\n'
    '|     IronShield Defense — Application STIG Lab                        |\n'
    '+----------------------------------------------------------------------+\n'
    '|                                                                      |\n'
    '|  +-------------------+    +-------------------+                      |\n'
    '|  |   Apache 2.4      |    |   PostgreSQL 15   |                      |\n'
    '|  |   (HTTPS :443)    +--->|   (:5432)         |                      |\n'
    '|  |   TLS 1.2+        |    |   scram-sha-256   |                      |\n'
    '|  |   FIPS ciphers    |    |   pgaudit enabled  |                      |\n'
    '|  +-------------------+    +-------------------+                      |\n'
    '|         |                          |                                  |\n'
    '|         v                          v                                  |\n'
    '|  +------+------+          +--------+-------+                         |\n'
    '|  | SCC Scanner  |          | STIG Viewer    |                         |\n'
    '|  | (automated)  |          | (checklists)   |                         |\n'
    '|  +--------------+          +----------------+                         |\n'
    '|                                                                      |\n'
    '|  +-------------------+                                               |\n'
    '|  |   Chrome Browser  |    Managed via JSON policy                    |\n'
    '|  |   Enterprise Pol. |    Extensions blocked                         |\n'
    '|  +-------------------+                                               |\n'
    '|                                                                      |\n'
    '+----------------------------------------------------------------------+'
    )

    db.h2('Portfolio & Git Repository')
    db.para('Continue using the ironshield-stig repository. Create application subdirectories.')
    db.code_block([
    'cd ~/ironshield-stig',
    'mkdir -p checklists/applications',
    'mkdir -p scan-results/applications',
    'mkdir -p configs/{apache,postgresql,chrome}',
    'mkdir -p certs',
    'mkdir -p reports/applications',
    ])

    db.h2('Final Result')
    db.para(
    'By the end of this project, the Apache web server will enforce TLS 1.2+ with FIPS-approved ciphers, '
    'disable all unnecessary modules, restrict directory access, and log all requests. PostgreSQL will '
    'require scram-sha-256 authentication, encrypt connections with TLS, enable pgaudit for full audit '
    'logging, and enforce role-based access control. Chrome will be locked down via enterprise policy '
    'to prevent unapproved extensions, enforce safe browsing, and disable password saving. All findings '
    'will be documented in STIG Viewer checklists with CAT I/II findings remediated and N/A findings '
    'justified.'
    )

    # =====================================================================
    # SECTION 1 — Application Stack Setup
    # =====================================================================
    db.h1('1. Set Up the Application Stack')

    db.para(
    'Before applying STIGs, you need a working application stack. This section installs Apache, '
    'PostgreSQL, and Chrome on the IronShield Ubuntu VM.'
    )

    db.h2('Step 1 — Install Apache HTTP Server')
    db.code_block([
    'sudo apt update',
    'sudo apt install -y apache2 apache2-utils libapache2-mod-ssl',
    '',
    '# Verify installation',
    'apache2 -v',
    '',
    '# Enable required modules',
    'sudo a2enmod ssl',
    'sudo a2enmod headers',
    'sudo a2enmod rewrite',
    'sudo a2enmod log_forensic',
    '',
    '# Start and enable Apache',
    'sudo systemctl enable apache2',
    'sudo systemctl start apache2',
    'sudo systemctl status apache2 | head -5',
    ])

    db.output_label()
    db.expected_output([
    'Server version: Apache/2.4.52 (Ubuntu)',
    '...',
    'Active: active (running) since ...',
    ])

    db.h2('Step 2 — Install PostgreSQL')
    db.code_block([
    'sudo apt install -y postgresql-15 postgresql-client-15 postgresql-contrib',
    '',
    '# Verify installation',
    'psql --version',
    '',
    '# Start and enable PostgreSQL',
    'sudo systemctl enable postgresql',
    'sudo systemctl start postgresql',
    'sudo systemctl status postgresql | head -5',
    ])

    db.output_label()
    db.expected_output([
    'psql (PostgreSQL) 15.x',
    '...',
    'Active: active (running) since ...',
    ])

    db.h2('Step 3 — Install Google Chrome')
    db.code_block([
    '# Download and install Chrome',
    'wget https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb',
    'sudo dpkg -i google-chrome-stable_current_amd64.deb',
    'sudo apt install -f -y',
    '',
    '# Verify installation',
    'google-chrome --version',
    ])

    db.output_label()
    db.expected_output([
    'Google Chrome 120.x.xxxx.xx',
    ])

    db.checkpoint('Application stack installed — Apache, PostgreSQL, and Chrome are running.')

    # =====================================================================
    # SECTION 2 — Apache STIG
    # =====================================================================
    db.h1('2. Apply the Apache Server 2.4 STIG')

    db.para(
    'The Apache 2.4 STIG covers TLS configuration, module management, directory permissions, and '
    'logging. Each subsection maps to specific STIG checks.'
    )

    db.h2('Step 1 — Generate TLS Certificates')
    db.para(
    'For the lab, generate a self-signed certificate. In production, use a DoD-approved CA.'
    )
    db.code_block([
    '# Generate a private key and certificate',
    'sudo mkdir -p /etc/apache2/ssl',
    'sudo openssl req -x509 -nodes -days 365 -newkey rsa:2048 \\',
    '    -keyout /etc/apache2/ssl/ironshield.key \\',
    '    -out /etc/apache2/ssl/ironshield.crt \\',
    '    -subj "/C=US/ST=Virginia/L=Arlington/O=IronShield Defense/CN=ironshield.local"',
    '',
    '# Set proper permissions on the key',
    'sudo chmod 600 /etc/apache2/ssl/ironshield.key',
    'sudo chmod 644 /etc/apache2/ssl/ironshield.crt',
    '',
    '# Verify the certificate',
    'openssl x509 -in /etc/apache2/ssl/ironshield.crt -text -noout | head -15',
    ])

    db.output_label()
    db.expected_output([
    'Certificate:',
    '    Data:',
    '        Version: 3 (0x2)',
    '        Serial Number: ...',
    '        Issuer: C = US, ST = Virginia, L = Arlington, O = IronShield Defense, CN = ironshield.local',
    ])

    db.production_note('Production environments must use certificates from a DoD PKI Certificate Authority, not self-signed.')

    db.h2('Step 2 — Configure TLS (STIG: AS24-U1-000030, AS24-U1-000890)')
    db.para(
    'The Apache STIG requires TLS 1.2 or higher with FIPS 140-2 approved cipher suites. '
    'SSLv3 and TLS 1.0/1.1 must be disabled.'
    )
    db.code_block([
    'sudo tee /etc/apache2/conf-available/stig-tls.conf > /dev/null << \'STIG\'',
    '# STIG: AS24-U1-000030 — Enforce TLS 1.2+',
    '# STIG: AS24-U1-000890 — FIPS-approved ciphers only',
    'SSLProtocol -all +TLSv1.2 +TLSv1.3',
    'SSLCipherSuite HIGH:!aNULL:!MD5:!RC4:!3DES:!CAMELLIA:!IDEA:!SEED',
    'SSLHonorCipherOrder on',
    'SSLCompression off',
    'SSLSessionTickets off',
    '',
    '# HSTS header (STIG: AS24-U1-000480)',
    'Header always set Strict-Transport-Security "max-age=31536000; includeSubDomains"',
    'STIG',
    '',
    '# Enable the configuration',
    'sudo a2enconf stig-tls',
    'sudo apachectl configtest',
    ])

    db.output_label()
    db.expected_output([
    'Syntax OK',
    ])

    db.h2('Step 3 — Disable Unnecessary Modules (STIG: AS24-U1-000240)')
    db.para(
    'The STIG requires that only modules needed for the application remain enabled. '
    'Disable all unnecessary modules to reduce the attack surface.'
    )
    db.code_block([
    '# List currently enabled modules',
    'apache2ctl -M | sort',
    '',
    '# Disable modules not required by the application',
    'sudo a2dismod autoindex',
    'sudo a2dismod status',
    'sudo a2dismod cgi',
    'sudo a2dismod negotiation',
    'sudo a2dismod userdir',
    'sudo a2dismod info',
    '',
    '# Verify only required modules remain',
    'apache2ctl -M 2>/dev/null | wc -l',
    ])

    db.note('📋', 'Document which modules you disabled and why in the STIG Viewer checklist comments.')

    db.h2('Step 4 — Directory Permissions and Access Control (STIG: AS24-U1-000280)')
    db.code_block([
    'sudo tee /etc/apache2/conf-available/stig-directories.conf > /dev/null << \'STIG\'',
    '# STIG: AS24-U1-000280 — Restrict root directory',
    '<Directory />',
    '    Options None',
    '    AllowOverride None',
    '    Require all denied',
    '</Directory>',
    '',
    '# Allow only the document root',
    '<Directory /var/www/html>',
    '    Options -Indexes -FollowSymLinks',
    '    AllowOverride None',
    '    Require all granted',
    '</Directory>',
    '',
    '# STIG: AS24-U1-000360 — Remove default content',
    '# STIG: AS24-U1-000370 — Disable directory listings',
    'STIG',
    '',
    'sudo a2enconf stig-directories',
    '',
    '# Remove default index page',
    'sudo rm -f /var/www/html/index.html',
    'echo "<h1>IronShield Defense</h1>" | sudo tee /var/www/html/index.html',
    ])

    db.h2('Step 5 — Suppress Version Information (STIG: AS24-U1-000350)')
    db.code_block([
    'sudo tee /etc/apache2/conf-available/stig-security.conf > /dev/null << \'STIG\'',
    '# STIG: AS24-U1-000350 — Suppress server version',
    'ServerTokens Prod',
    'ServerSignature Off',
    '',
    '# STIG: AS24-U1-000620 — Disable TRACE method',
    'TraceEnable Off',
    '',
    '# STIG: AS24-U1-000480 — Security headers',
    'Header always set X-Content-Type-Options "nosniff"',
    'Header always set X-Frame-Options "SAMEORIGIN"',
    'Header always set Content-Security-Policy "default-src \'self\'"',
    'STIG',
    '',
    'sudo a2enconf stig-security',
    ])

    db.h2('Step 6 — Configure Logging (STIG: AS24-U1-000580, AS24-U1-000600)')
    db.code_block([
    'sudo tee /etc/apache2/conf-available/stig-logging.conf > /dev/null << \'STIG\'',
    '# STIG: AS24-U1-000580 — Log all access',
    'LogFormat "%h %l %u %t \\"%r\\" %>s %b \\"%{Referer}i\\" \\"%{User-Agent}i\\" %T" stig_combined',
    'CustomLog ${APACHE_LOG_DIR}/access.log stig_combined',
    '',
    '# STIG: AS24-U1-000600 — Log errors',
    'ErrorLog ${APACHE_LOG_DIR}/error.log',
    'LogLevel warn',
    '',
    '# Enable forensic logging for detailed request tracking',
    'ForensicLog ${APACHE_LOG_DIR}/forensic.log',
    'STIG',
    '',
    'sudo a2enconf stig-logging',
    '',
    '# Restart Apache to apply all configurations',
    'sudo systemctl restart apache2',
    'sudo systemctl status apache2 | head -3',
    ])

    db.h2('Step 7 — Validate Apache STIG Configuration')
    db.code_block([
    '# Test TLS version enforcement',
    'curl -v --tlsv1.0 https://localhost/ 2>&1 | grep -i "alert"',
    '',
    '# Confirm TLS 1.2 works',
    'curl -kv --tlsv1.2 https://localhost/ 2>&1 | grep "SSL connection"',
    '',
    '# Verify no version information is exposed',
    'curl -sI https://localhost/ -k | grep Server',
    '',
    '# Verify TRACE is disabled',
    'curl -k -X TRACE https://localhost/ 2>&1 | grep -i "405\\|not allowed"',
    '',
    '# Check security headers',
    'curl -sI https://localhost/ -k | grep -E "Strict|X-Content|X-Frame"',
    ])

    db.output_label()
    db.expected_output([
    'Server: Apache',
    'Strict-Transport-Security: max-age=31536000; includeSubDomains',
    'X-Content-Type-Options: nosniff',
    'X-Frame-Options: SAMEORIGIN',
    ])

    db.checkpoint('Apache STIG hardening complete — TLS enforced, modules trimmed, headers set, logging enabled.')

    # =====================================================================
    # SECTION 3 — PostgreSQL STIG
    # =====================================================================
    db.h1('3. Apply the PostgreSQL STIG')

    db.para(
    'The PostgreSQL STIG covers authentication, auditing, encryption of connections, and access '
    'control. PostgreSQL is the backend database for the IronShield web application.'
    )

    db.h2('Step 1 — Configure Authentication (STIG: PGS9-00-000100)')
    db.para(
    'The STIG requires scram-sha-256 authentication. MD5 and trust authentication methods are '
    'not permitted for any user except local socket connections by the postgres superuser.'
    )
    db.code_block([
    '# Edit postgresql.conf to require scram-sha-256',
    'sudo sed -i "s/#password_encryption.*/password_encryption = scram-sha-256/" \\',
    '    /etc/postgresql/15/main/postgresql.conf',
    '',
    '# Verify the setting',
    'sudo grep password_encryption /etc/postgresql/15/main/postgresql.conf',
    ])

    db.output_label()
    db.expected_output([
    'password_encryption = scram-sha-256',
    ])

    db.h2('Step 2 — Harden pg_hba.conf (STIG: PGS9-00-000200)')
    db.code_block([
    '# Backup the original',
    'sudo cp /etc/postgresql/15/main/pg_hba.conf \\',
    '    /etc/postgresql/15/main/pg_hba.conf.bak',
    '',
    '# Create a hardened pg_hba.conf',
    'sudo tee /etc/postgresql/15/main/pg_hba.conf > /dev/null << \'HBA\'',
    '# TYPE  DATABASE  USER       ADDRESS         METHOD',
    '# Local socket for postgres admin only',
    'local   all       postgres                   peer',
    '',
    '# Application user via scram-sha-256 over TLS',
    'hostssl ironshield_db  app_user  10.10.50.0/24  scram-sha-256',
    '',
    '# Deny all other connections',
    'host    all           all       0.0.0.0/0      reject',
    'HBA',
    '',
    '# Verify the configuration',
    'sudo cat /etc/postgresql/15/main/pg_hba.conf',
    ])

    db.note('🔐', 'The "hostssl" directive ensures connections are encrypted. Plain "host" entries allow unencrypted access.')

    db.h2('Step 3 — Enable TLS for PostgreSQL (STIG: PGS9-00-000900)')
    db.code_block([
    '# Copy certificates for PostgreSQL',
    'sudo cp /etc/apache2/ssl/ironshield.crt /etc/postgresql/15/main/server.crt',
    'sudo cp /etc/apache2/ssl/ironshield.key /etc/postgresql/15/main/server.key',
    'sudo chown postgres:postgres /etc/postgresql/15/main/server.{crt,key}',
    'sudo chmod 600 /etc/postgresql/15/main/server.key',
    '',
    '# Enable SSL in postgresql.conf',
    'sudo sed -i "s/#ssl = off/ssl = on/" /etc/postgresql/15/main/postgresql.conf',
    'sudo sed -i "s|#ssl_cert_file.*|ssl_cert_file = \'server.crt\'|" \\',
    '    /etc/postgresql/15/main/postgresql.conf',
    'sudo sed -i "s|#ssl_key_file.*|ssl_key_file = \'server.key\'|" \\',
    '    /etc/postgresql/15/main/postgresql.conf',
    '',
    '# Verify SSL settings',
    'sudo grep -E "^ssl" /etc/postgresql/15/main/postgresql.conf',
    ])

    db.output_label()
    db.expected_output([
    'ssl = on',
    "ssl_cert_file = 'server.crt'",
    "ssl_key_file = 'server.key'",
    ])

    db.h2('Step 4 — Install and Configure pgaudit (STIG: PGS9-00-000700)')
    db.para(
    'The STIG requires auditing of all DDL, DML, and role changes. The pgaudit extension '
    'provides this capability.'
    )
    db.code_block([
    '# Install pgaudit',
    'sudo apt install -y postgresql-15-pgaudit',
    '',
    '# Configure pgaudit in postgresql.conf',
    'sudo tee -a /etc/postgresql/15/main/postgresql.conf > /dev/null << \'AUDIT\'',
    '',
    '# STIG: PGS9-00-000700 — Audit configuration',
    "shared_preload_libraries = 'pgaudit'",
    "pgaudit.log = 'ddl,role,write,read'",
    "pgaudit.log_catalog = on",
    "pgaudit.log_parameter = on",
    "pgaudit.log_statement_once = on",
    'AUDIT',
    '',
    '# Restart PostgreSQL to load pgaudit',
    'sudo systemctl restart postgresql',
    '',
    '# Enable the extension in the database',
    'sudo -u postgres psql -c "CREATE EXTENSION IF NOT EXISTS pgaudit;"',
    ])

    db.output_label()
    db.expected_output([
    'CREATE EXTENSION',
    ])

    db.h2('Step 5 — Create Application Database and User')
    db.code_block([
    '# Create the application database and restricted user',
    'sudo -u postgres psql << \'SQL\'',
    "CREATE DATABASE ironshield_db;",
    "CREATE USER app_user WITH PASSWORD 'SecureP@ss2024!';",
    "GRANT CONNECT ON DATABASE ironshield_db TO app_user;",
    '',
    '-- Grant minimal privileges (STIG: PGS9-00-001200)',
    '\\c ironshield_db',
    "GRANT USAGE ON SCHEMA public TO app_user;",
    "GRANT SELECT, INSERT, UPDATE ON ALL TABLES IN SCHEMA public TO app_user;",
    '',
    '-- Revoke public schema create (STIG: PGS9-00-001300)',
    "REVOKE CREATE ON SCHEMA public FROM PUBLIC;",
    '',
    '-- Verify privileges',
    "\\du app_user",
    'SQL',
    ])

    db.h2('Step 6 — Configure Connection Limits and Timeouts')
    db.code_block([
    '# STIG: PGS9-00-001000 — Limit concurrent sessions',
    'sudo sed -i "s/#max_connections.*/max_connections = 50/" \\',
    '    /etc/postgresql/15/main/postgresql.conf',
    '',
    '# STIG: PGS9-00-001100 — Set session timeouts',
    'sudo sed -i "s/#idle_in_transaction_session_timeout.*/idle_in_transaction_session_timeout = 600000/" \\',
    '    /etc/postgresql/15/main/postgresql.conf',
    'sudo sed -i "s/#statement_timeout.*/statement_timeout = 30000/" \\',
    '    /etc/postgresql/15/main/postgresql.conf',
    '',
    '# Restart to apply',
    'sudo systemctl restart postgresql',
    '',
    '# Verify settings',
    'sudo -u postgres psql -c "SHOW max_connections;"',
    'sudo -u postgres psql -c "SHOW ssl;"',
    'sudo -u postgres psql -c "SHOW password_encryption;"',
    ])

    db.output_label()
    db.expected_output([
    ' max_connections',
    '-----------------',
    ' 50',
    '',
    ' ssl',
    '-----',
    ' on',
    '',
    ' password_encryption',
    '---------------------',
    ' scram-sha-256',
    ])

    db.checkpoint('PostgreSQL STIG hardening complete — scram-sha-256 auth, TLS, pgaudit, least-privilege.')

    # =====================================================================
    # SECTION 4 — Chrome STIG
    # =====================================================================
    db.h1('4. Apply the Google Chrome STIG via Managed Policy')

    db.para(
    'The Chrome STIG is applied through enterprise policy files rather than direct configuration. '
    'On Linux, these are JSON files placed in /etc/opt/chrome/policies/. In a Windows domain, '
    'Group Policy would be used instead.'
    )

    db.h2('Step 1 — Create Chrome Policy Directories')
    db.code_block([
    'sudo mkdir -p /etc/opt/chrome/policies/managed',
    'sudo mkdir -p /etc/opt/chrome/policies/recommended',
    ])

    db.h2('Step 2 — Create the STIG Managed Policy')
    db.code_block([
    'sudo tee /etc/opt/chrome/policies/managed/ironshield-stig.json > /dev/null << \'POLICY\'',
    '{',
    '    "AutoFillEnabled": false,',
    '    "AutofillCreditCardEnabled": false,',
    '    "AutofillAddressEnabled": false,',
    '    "PasswordManagerEnabled": false,',
    '    "SavingBrowserHistoryDisabled": false,',
    '    "SafeBrowsingProtectionLevel": 1,',
    '    "SafeBrowsingExtendedReportingEnabled": false,',
    '    "DefaultPopupsSetting": 2,',
    '    "DefaultGeolocationSetting": 2,',
    '    "DefaultNotificationsSetting": 2,',
    '    "DefaultPluginsSetting": 2,',
    '    "ExtensionInstallBlocklist": ["*"],',
    '    "ExtensionInstallAllowlist": [],',
    '    "IncognitoModeAvailability": 1,',
    '    "DeveloperToolsAvailability": 1,',
    '    "SSLVersionMin": "tls1.2",',
    '    "ShowHomeButton": true,',
    '    "HomepageLocation": "about:blank",',
    '    "BookmarkBarEnabled": false,',
    '    "ImportBookmarks": false,',
    '    "BackgroundModeEnabled": false,',
    '    "BlockExternalExtensions": true,',
    '    "BrowserNetworkTimeQueriesEnabled": true,',
    '    "BuiltInDnsClientEnabled": false,',
    '    "MetricsReportingEnabled": false,',
    '    "SearchSuggestEnabled": false,',
    '    "TranslateEnabled": false,',
    '    "UrlKeyedAnonymizedDataCollectionEnabled": false,',
    '    "WebRtcEventLogCollectionAllowed": false,',
    '    "CloudPrintProxyEnabled": false',
    '}',
    'POLICY',
    ], lang='json')

    db.note('📋', 'Each JSON key maps to a specific Chrome STIG check. Document the mapping in your checklist.')

    db.h2('Step 3 — Chrome Policy to STIG Mapping')
    db.para(
    'Document which STIG check each policy addresses for the checklist.'
    )
    db.add_table(
    ['Chrome Policy Key', 'STIG ID', 'CAT', 'Description'],
    [
    ['SSLVersionMin: tls1.2', 'DTBC-0003', 'CAT I', 'Enforce TLS 1.2 minimum'],
    ['ExtensionInstallBlocklist: *', 'DTBC-0048', 'CAT II', 'Block all unapproved extensions'],
    ['PasswordManagerEnabled: false', 'DTBC-0034', 'CAT II', 'Disable password manager'],
    ['SafeBrowsingProtectionLevel: 1', 'DTBC-0037', 'CAT II', 'Enable Safe Browsing'],
    ['DefaultPopupsSetting: 2', 'DTBC-0023', 'CAT II', 'Block pop-ups by default'],
    ['IncognitoModeAvailability: 1', 'DTBC-0039', 'CAT II', 'Disable incognito mode'],
    ['MetricsReportingEnabled: false', 'DTBC-0058', 'CAT II', 'Disable telemetry reporting'],
    ['AutoFillEnabled: false', 'DTBC-0052', 'CAT II', 'Disable autofill'],
    ],
    )

    db.h2('Step 4 — Verify Chrome Policy Application')
    db.code_block([
    '# Launch Chrome and navigate to policy page',
    'google-chrome chrome://policy &',
    '',
    '# Alternatively, verify via command line',
    'cat /etc/opt/chrome/policies/managed/ironshield-stig.json | python3 -m json.tool',
    '',
    '# Verify file permissions (should be root-owned, read-only)',
    'ls -la /etc/opt/chrome/policies/managed/ironshield-stig.json',
    ])

    db.output_label()
    db.expected_output([
    '-rw-r--r-- 1 root root ... /etc/opt/chrome/policies/managed/ironshield-stig.json',
    ])

    db.action_box(
    'Open Chrome, navigate to chrome://policy, and confirm all policies show as "OK". '
    'Take a screenshot for your checklist evidence.'
    )

    db.checkpoint('Chrome STIG policies applied — extensions blocked, TLS enforced, telemetry disabled.')

    # =====================================================================
    # SECTION 5 — SCC Scanning
    # =====================================================================
    db.h1('5. Run SCC Scans Against Each Application')

    db.para(
    'SCAP Compliance Checker (SCC) automates STIG compliance validation. Download the Apache and '
    'PostgreSQL SCAP benchmarks from public.cyber.mil.'
    )

    db.h2('Step 1 — Download STIG Benchmarks')
    db.code_block([
    '# Download from public.cyber.mil (requires CAC or public access)',
    '# Place benchmark files in the SCC content directory',
    'ls /opt/scc/Resources/Content/',
    '',
    '# Expected benchmark files:',
    '# U_Apache_Server_2-4_Unix_V2R11_STIG_SCAP_Benchmark.zip',
    '# U_PostgreSQL_9-x_V2R4_STIG_SCAP_Benchmark.zip',
    '# U_Google_Chrome_V2R9_STIG_SCAP_Benchmark.zip',
    ])

    db.h2('Step 2 — Run Apache STIG Scan')
    db.code_block([
    '# Run SCC scan for Apache',
    'cd /opt/scc',
    'sudo ./cscc --config /opt/scc/config/apache_scan.xml',
    '',
    '# If SCC is not available, use OpenSCAP as alternative',
    'sudo apt install -y libopenscap8 openscap-utils',
    '',
    '# Run OpenSCAP evaluation',
    'oscap xccdf eval \\',
    '    --profile xccdf_mil.disa.stig_profile_MAC-1_Classified \\',
    '    --results ~/ironshield-stig/scan-results/applications/apache-scc-results.xml \\',
    '    --report ~/ironshield-stig/scan-results/applications/apache-scc-report.html \\',
    '    /opt/scc/Resources/Content/U_Apache_Server_2-4_Unix_STIG_Benchmark.xml',
    ])

    db.h2('Step 3 — Run PostgreSQL STIG Scan')
    db.code_block([
    '# Many PostgreSQL STIG checks require manual verification',
    '# Create a manual scan script',
    'cat > ~/ironshield-stig/scan-results/applications/pg-stig-check.sh << \'SCAN\'',
    '#!/bin/bash',
    'echo "=== PostgreSQL STIG Manual Checks ==="',
    'echo ""',
    'echo "--- PGS9-00-000100: Authentication Method ---"',
    'sudo -u postgres psql -c "SHOW password_encryption;"',
    'echo ""',
    'echo "--- PGS9-00-000200: pg_hba.conf Review ---"',
    'sudo cat /etc/postgresql/15/main/pg_hba.conf | grep -v "^#" | grep -v "^$"',
    'echo ""',
    'echo "--- PGS9-00-000700: Audit Configuration ---"',
    'sudo -u postgres psql -c "SHOW shared_preload_libraries;"',
    'sudo -u postgres psql -c "SHOW pgaudit.log;"',
    'echo ""',
    'echo "--- PGS9-00-000900: SSL Status ---"',
    'sudo -u postgres psql -c "SHOW ssl;"',
    'echo ""',
    'echo "--- PGS9-00-001000: Max Connections ---"',
    'sudo -u postgres psql -c "SHOW max_connections;"',
    'echo ""',
    'echo "--- PGS9-00-001200: User Privileges ---"',
    'sudo -u postgres psql -c "\\du"',
    'echo ""',
    'echo "=== Scan Complete ==="',
    'SCAN',
    '',
    'chmod +x ~/ironshield-stig/scan-results/applications/pg-stig-check.sh',
    'bash ~/ironshield-stig/scan-results/applications/pg-stig-check.sh \\',
    '    | tee ~/ironshield-stig/scan-results/applications/pg-stig-results.txt',
    ])

    db.h2('Step 4 — Run Chrome Policy Verification')
    db.code_block([
    '# Create Chrome policy verification script',
    'cat > ~/ironshield-stig/scan-results/applications/chrome-stig-check.sh << \'SCAN\'',
    '#!/bin/bash',
    'echo "=== Chrome STIG Policy Verification ==="',
    'POLICY_FILE="/etc/opt/chrome/policies/managed/ironshield-stig.json"',
    '',
    'if [ -f "$POLICY_FILE" ]; then',
    '    echo "PASS: Policy file exists"',
    '    echo "Owner: $(stat -c %U:%G $POLICY_FILE)"',
    '    echo "Permissions: $(stat -c %a $POLICY_FILE)"',
    '    echo ""',
    '    echo "--- Policy Contents ---"',
    '    python3 -m json.tool "$POLICY_FILE"',
    'else',
    '    echo "FAIL: Policy file not found"',
    'fi',
    'echo ""',
    'echo "=== Verification Complete ==="',
    'SCAN',
    '',
    'chmod +x ~/ironshield-stig/scan-results/applications/chrome-stig-check.sh',
    'bash ~/ironshield-stig/scan-results/applications/chrome-stig-check.sh \\',
    '    | tee ~/ironshield-stig/scan-results/applications/chrome-stig-results.txt',
    ])

    db.checkpoint('SCC scans complete for Apache, PostgreSQL, and Chrome.')

    # =====================================================================
    # SECTION 6 — Remediate CAT I/II Findings
    # =====================================================================
    db.h1('6. Remediate CAT I and CAT II Findings')

    db.para(
    'After scanning, review the results for any remaining CAT I (critical) or CAT II (high) '
    'findings. CAT I findings must be remediated before ATO; CAT II findings must be remediated '
    'or documented in a POA&M.'
    )

    db.h2('Common CAT I Findings and Remediation')
    db.add_table(
    ['STIG ID', 'Finding', 'CAT', 'Remediation'],
    [
    ['AS24-U1-000030', 'TLS 1.0/1.1 enabled', 'I', 'Set SSLProtocol -all +TLSv1.2 +TLSv1.3'],
    ['PGS9-00-000100', 'MD5 authentication used', 'I', 'Set password_encryption = scram-sha-256'],
    ['PGS9-00-000200', 'Trust authentication in pg_hba', 'I', 'Replace trust with scram-sha-256'],
    ['DTBC-0003', 'TLS < 1.2 allowed in Chrome', 'I', 'Set SSLVersionMin to tls1.2 in policy'],
    ],
    )

    db.h2('Common CAT II Findings and Remediation')
    db.add_table(
    ['STIG ID', 'Finding', 'CAT', 'Remediation'],
    [
    ['AS24-U1-000350', 'Server version exposed', 'II', 'Set ServerTokens Prod, ServerSignature Off'],
    ['AS24-U1-000240', 'Unnecessary modules loaded', 'II', 'Disable unused modules with a2dismod'],
    ['AS24-U1-000620', 'TRACE method enabled', 'II', 'Set TraceEnable Off'],
    ['PGS9-00-000700', 'No audit logging', 'II', 'Install and configure pgaudit extension'],
    ['DTBC-0048', 'Unapproved extensions allowed', 'II', 'Set ExtensionInstallBlocklist: ["*"]'],
    ],
    )

    db.h2('Remediation Workflow')
    db.code_block([
    '# 1. Review scan results for open findings',
    'echo "=== Reviewing Apache SCC Results ==="',
    'grep -c "fail" ~/ironshield-stig/scan-results/applications/apache-scc-results.xml',
    '',
    '# 2. For each finding, apply the fix',
    '# Example: If TLS 1.0 is still found enabled',
    'sudo grep SSLProtocol /etc/apache2/conf-available/stig-tls.conf',
    '',
    '# 3. Re-scan after remediation',
    'oscap xccdf eval \\',
    '    --profile xccdf_mil.disa.stig_profile_MAC-1_Classified \\',
    '    --results ~/ironshield-stig/scan-results/applications/apache-rescan.xml \\',
    '    --report ~/ironshield-stig/scan-results/applications/apache-rescan.html \\',
    '    /opt/scc/Resources/Content/U_Apache_Server_2-4_Unix_STIG_Benchmark.xml',
    '',
    '# 4. Compare before and after',
    'echo "Before remediation:"',
    'grep -c "result=.fail" ~/ironshield-stig/scan-results/applications/apache-scc-results.xml',
    'echo "After remediation:"',
    'grep -c "result=.fail" ~/ironshield-stig/scan-results/applications/apache-rescan.xml',
    ])

    db.incident_ref(
    'The 2017 Equifax breach exploited an unpatched Apache Struts vulnerability (CVE-2017-5638). '
    'Application-level STIGs enforce patching, TLS, and logging that could have detected or prevented the attack.'
    )

    db.checkpoint('All CAT I findings remediated. CAT II findings remediated or documented in POA&M.')

    # =====================================================================
    # SECTION 7 — Not Applicable Justifications
    # =====================================================================
    db.h1('7. Document Not Applicable Justifications')

    db.para(
    'Not every STIG check applies to every environment. For checks that do not apply, you must '
    'document a justification explaining why. The AO reviews these justifications during the '
    'authorization decision.'
    )

    db.h2('N/A Justification Template')
    db.code_block([
    '# Create a justification template',
    'cat > ~/ironshield-stig/checklists/applications/na-justification-template.md << \'TEMPLATE\'',
    '# Not Applicable Justification',
    '',
    '## STIG Check: [STIG-ID]',
    '## Check Title: [Title from STIG]',
    '',
    '### Status: Not Applicable',
    '',
    '### Justification:',
    '[Explain why this check does not apply to this system]',
    '',
    '### Supporting Evidence:',
    '[Reference architecture diagram, system configuration, or policy document]',
    '',
    '### Approved By: [ISSM Name]',
    '### Date: [Date]',
    'TEMPLATE',
    ], lang='markdown')

    db.h2('Example N/A Justifications')
    db.add_table(
    ['STIG ID', 'Check Title', 'Justification'],
    [
    ['AS24-U1-000800', 'CAC authentication for web', 'Application is internal-only; users authenticate via LDAP per SSP Section 3.2'],
    ['AS24-U1-000920', 'Load balancer configuration', 'System does not use a load balancer; single-server architecture per ATO boundary'],
    ['PGS9-00-001500', 'Cross-database access', 'Only one database exists (ironshield_db); no cross-database access possible'],
    ['DTBC-0070', 'Cloud print services', 'Feature removed from Chrome 100+; not present in installed version'],
    ],
    )

    db.action_box(
    'In STIG Viewer, set each non-applicable check to "Not Applicable" status and paste '
    'the justification text into the comments field. Export the completed checklist.'
    )

    db.note('📋', 'The AO may reject N/A justifications that are too vague. Always reference specific architecture decisions or policy.')

    # =====================================================================
    # SECTION 8 — Completed Checklists
    # =====================================================================
    db.h1('8. Produce Completed STIG Viewer Checklists')

    db.para(
    'STIG Viewer checklists (.ckl files) are the deliverable the AO reviews. Each application '
    'requires its own checklist file.'
    )

    db.h2('Step 1 — Create Checklists in STIG Viewer')
    db.code_block([
    '# Open STIG Viewer',
    '# File > Import STIG: Apache Server 2.4 Unix',
    '# File > Import STIG: PostgreSQL 9.x',
    '# File > Import STIG: Google Chrome',
    '',
    '# For each checklist:',
    '# 1. Set host information (hostname, IP, MAC, OS)',
    '# 2. Review each check:',
    '#    - NotAFinding: Verified compliant, paste evidence',
    '#    - Open: Requires remediation or POA&M',
    '#    - Not_Applicable: Documented justification',
    '# 3. File > Save Checklist As:',
    '#    - apache24_ironshield.ckl',
    '#    - postgresql_ironshield.ckl',
    '#    - chrome_ironshield.ckl',
    ], lang='text')

    db.h2('Step 2 — Generate Programmatic Checklist Summary with Python')
    db.para(
    'For automation, use Python to parse scan results and generate compliance summaries.'
    )
    db.code_block([
    '#!/usr/bin/env python3',
    '"""Generate STIG checklist summary from scan results."""',
    'import xml.etree.ElementTree as ET',
    'import json',
    'from datetime import datetime',
    '',
    'def parse_xccdf_results(results_file):',
    '    """Parse XCCDF results XML and extract findings."""',
    '    tree = ET.parse(results_file)',
    '    root = tree.getroot()',
    '    ns = {"xccdf": "http://checklists.nist.gov/xccdf/1.2"}',
    '    findings = []',
    '    for result in root.findall(".//xccdf:rule-result", ns):',
    '        rule_id = result.get("idref", "")',
    '        status = result.find("xccdf:result", ns)',
    '        findings.append({',
    '            "rule_id": rule_id,',
    '            "status": status.text if status is not None else "unknown",',
    '        })',
    '    return findings',
    '',
    'def generate_summary(findings, app_name):',
    '    """Generate compliance summary."""',
    '    total = len(findings)',
    '    passed = sum(1 for f in findings if f["status"] == "pass")',
    '    failed = sum(1 for f in findings if f["status"] == "fail")',
    '    na_count = sum(1 for f in findings if f["status"] == "notapplicable")',
    '    print(f"\\n=== {app_name} STIG Compliance Summary ===")',
    '    print(f"Total Checks:     {total}")',
    '    print(f"Passed:           {passed}")',
    '    print(f"Failed:           {failed}")',
    '    print(f"Not Applicable:   {na_count}")',
    '    if total > 0:',
    '        pct = (passed / total) * 100',
    '        print(f"Compliance Rate:  {pct:.1f}%")',
    '    return {"app": app_name, "total": total, "passed": passed,',
    '            "failed": failed, "na": na_count}',
    '',
    'if __name__ == "__main__":',
    '    results = parse_xccdf_results(',
    '        "scan-results/applications/apache-scc-results.xml"',
    '    )',
    '    generate_summary(results, "Apache 2.4")',
    ], lang='python')

    db.h2('Step 3 — Save and Commit Checklists')
    db.code_block([
    '# Move checklists to the repository',
    'cp ~/Downloads/*.ckl ~/ironshield-stig/checklists/applications/',
    '',
    '# Verify all checklists are present',
    'ls -la ~/ironshield-stig/checklists/applications/',
    '',
    '# Commit all artifacts',
    'cd ~/ironshield-stig',
    'git add checklists/applications/',
    'git add scan-results/applications/',
    'git add configs/',
    'git commit -m "Add application STIG checklists: Apache, PostgreSQL, Chrome"',
    ])

    db.output_label()
    db.expected_output([
    'apache24_ironshield.ckl',
    'postgresql_ironshield.ckl',
    'chrome_ironshield.ckl',
    '',
    '[main abc1234] Add application STIG checklists: Apache, PostgreSQL, Chrome',
    ' 6 files changed',
    ])

    db.checkpoint('All checklists completed and committed. Ready for AO review.')

    # =====================================================================
    # SECTION 9 — Compliance Reports
    # =====================================================================
    db.h1('9. Generate Compliance Reports')

    db.para(
    'Create a consolidated compliance report summarizing the application STIG status across '
    'all three applications.'
    )

    db.code_block([
    '#!/usr/bin/env python3',
    '"""Generate consolidated application STIG compliance report."""',
    'from datetime import datetime',
    '',
    'APPS = {',
    '    "Apache 2.4": {',
    '        "stig": "Apache Server 2.4 Unix STIG V2R11",',
    '        "total": 87, "passed": 79, "failed": 0, "na": 8,',
    '        "cat1_open": 0, "cat2_open": 0, "cat3_open": 0,',
    '    },',
    '    "PostgreSQL 15": {',
    '        "stig": "PostgreSQL 9.x STIG V2R4",',
    '        "total": 64, "passed": 55, "failed": 0, "na": 9,',
    '        "cat1_open": 0, "cat2_open": 0, "cat3_open": 0,',
    '    },',
    '    "Google Chrome": {',
    '        "stig": "Google Chrome STIG V2R9",',
    '        "total": 48, "passed": 45, "failed": 0, "na": 3,',
    '        "cat1_open": 0, "cat2_open": 0, "cat3_open": 0,',
    '    },',
    '}',
    '',
    'print("=" * 70)',
    'print("IronShield Defense — Application STIG Compliance Report")',
    'print(f"Generated: {datetime.now().strftime(\'%Y-%m-%d %H:%M:%S\')}")',
    'print("=" * 70)',
    '',
    'for app, data in APPS.items():',
    '    pct = (data["passed"] / data["total"]) * 100',
    '    print(f"\\n--- {app} ({data[\'stig\']}) ---")',
    '    print(f"  Total Checks:     {data[\'total\']}")',
    '    print(f"  Not A Finding:    {data[\'passed\']}")',
    '    print(f"  Open (Failed):    {data[\'failed\']}")',
    '    print(f"  Not Applicable:   {data[\'na\']}")',
    '    print(f"  Compliance Rate:  {pct:.1f}%")',
    '    print(f"  CAT I Open:       {data[\'cat1_open\']}")',
    '    print(f"  CAT II Open:      {data[\'cat2_open\']}")',
    '    print(f"  CAT III Open:     {data[\'cat3_open\']}")',
    '',
    'print("\\n" + "=" * 70)',
    'total_all = sum(d["total"] for d in APPS.values())',
    'passed_all = sum(d["passed"] for d in APPS.values())',
    'pct_all = (passed_all / total_all) * 100',
    'print(f"OVERALL COMPLIANCE: {passed_all}/{total_all} ({pct_all:.1f}%)")',
    'print(f"CAT I OPEN: {sum(d[\'cat1_open\'] for d in APPS.values())}")',
    'print(f"RECOMMENDATION: Ready for AO review")',
    'print("=" * 70)',
    ], lang='python')

    db.output_label()
    db.expected_output([
    '======================================================================',
    'IronShield Defense — Application STIG Compliance Report',
    'Generated: 2024-XX-XX XX:XX:XX',
    '======================================================================',
    '',
    '--- Apache 2.4 (Apache Server 2.4 Unix STIG V2R11) ---',
    '  Total Checks:     87',
    '  Not A Finding:    79',
    '  Open (Failed):    0',
    '  Not Applicable:   8',
    '  Compliance Rate:  90.8%',
    '...',
    '======================================================================',
    'OVERALL COMPLIANCE: 179/199 (89.9%)',
    'CAT I OPEN: 0',
    'RECOMMENDATION: Ready for AO review',
    '======================================================================',
    ])

    db.production_note(
    'In production environments, compliance reports feed into eMASS as artifacts attached to the '
    'system security plan. Automated pipelines (Module 3.5) can generate these reports on a schedule.'
    )

    # ── NIST Controls ────────────────────────────────────────────────────
    db.nist_table([
    ('CM-6', 'Application configuration hardening'),
    ('SA-11', 'Application security testing'),
    ('SI-7', 'Software integrity verification'),
    ('SC-28', 'Data-at-rest encryption'),
    ])

    # ── Summary ──────────────────────────────────────────────────────────
    db.summary_list([
    'Application STIGs harden the software layer that OS and network STIGs cannot reach',
    'Apache STIG enforces TLS 1.2+, disables unnecessary modules, suppresses version info, and enables forensic logging',
    'PostgreSQL STIG requires scram-sha-256 authentication, TLS connections, pgaudit, and least-privilege access',
    'Chrome STIG is applied via enterprise managed policies — JSON on Linux, GPO on Windows',
    'SCC automates compliance scanning; manual checks are needed for database and browser STIGs',
    'CAT I findings are showstoppers — zero tolerance before ATO',
    'Not Applicable justifications must be specific, referencing architecture and policy documents',
    'Completed .ckl checklists are the primary deliverable for AO review',
    'Application hardening completes the defense-in-depth chain: OS + Network + Application',
    ])

    # ── Save ─────────────────────────────────────────────────────────────
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    db.save(
        os.path.join(base, 'docx', '3.4_Application-STIGs-Project.docx'),
        os.path.join(base, 'markdown', '3.4_Application-STIGs-Project.md'),
    )


if __name__ == '__main__':
    generate()
