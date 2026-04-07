"""
Generates Module 7.2 — Application Security Tooling
Cybersecurity Engineer & Architect Training Protocol
"""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from docx_helper import DocumentBuilder


def generate():
    db = DocumentBuilder()

    db.add_title('Module 6.2 \u2014 Application Security Tooling')

    db.add_table(['Field', 'Detail'], [
    ['Estimated Time', '3.5 \u2013 4 hours'],
    ['Difficulty', 'Intermediate-Advanced'],
    ['Prerequisites', 'Module 6.1 (CI/CD Security), Module 5.1 (Containers)'],
    ['Scenario Company', 'VelocityDeploy \u2014 DevOps/platform engineering startup'],
    ['Environment', 'Ubuntu 22.04 VM (local, no cloud costs)'],
    ['Tools', 'Bandit, Semgrep, ZAP, pip-audit, Syft, Trivy, gitleaks'],
    ])

    db.h1('Scenario')
    db.para(
    'VelocityDeploy needs a comprehensive application security testing (AST) '
    'program. You will implement the full AST toolkit: SAST for source code '
    'analysis, DAST for runtime vulnerability testing, SCA for dependency '
    'checking, SBOM generation for software transparency, container scanning, '
    'and secret detection. Each tool will be integrated into the CI/CD pipeline '
    'from Module 6.1.'
    )

    db.h1('Learning Objectives')
    db.bullet('Run SAST with Bandit (Python) and Semgrep (multi-language)')
    db.bullet('Perform DAST with OWASP ZAP against a running application')
    db.bullet('Check dependencies with pip-audit and npm audit (SCA)')
    db.bullet('Generate SBOMs with Syft in SPDX and CycloneDX formats')
    db.bullet('Detect leaked secrets with gitleaks')
    db.bullet('Combine all tools into a unified security dashboard workflow')
    db.bullet('Understand when to use each tool and their limitations')

    # =====================================================================
    db.h1('Section 1 \u2014 Lab Setup')

    db.h2('1.1 \u2014 Install Tools')
    db.code_block([
    'pip3 install bandit pip-audit',
    'bandit --version',
    'pip-audit --version',
    ])
    db.expected_output([
    'bandit 1.7.x',
    'pip-audit 2.7.x',
    ])

    db.code_block([
    '# Install Semgrep',
    'pip3 install semgrep',
    'semgrep --version',
    ])
    db.expected_output(['1.70.x'])

    db.code_block([
    '# Install gitleaks',
    'curl -sL https://github.com/gitleaks/gitleaks/releases/latest/download/gitleaks_8.18.0_linux_x64.tar.gz | tar xz',
    'sudo mv gitleaks /usr/local/bin/',
    'gitleaks version',
    ])
    db.expected_output(['v8.18.x'])

    db.code_block([
    '# Install Syft (SBOM generator)',
    'curl -sSfL https://raw.githubusercontent.com/anchore/syft/main/install.sh | sudo sh -s -- -b /usr/local/bin',
    'syft version',
    ])
    db.expected_output(['syft 1.5.x'])

    db.code_block([
    '# ZAP (Docker-based)',
    'docker pull ghcr.io/zaproxy/zaproxy:stable',
    ])

    db.h2('1.2 \u2014 Create Vulnerable Application')
    db.code_block([
    'mkdir -p ~/appsec-lab/vulnerable-app',
    'cd ~/appsec-lab/vulnerable-app',
    ])

    db.code_block([
    'cat > app.py << \'PYEOF\'',
    'from flask import Flask, request, render_template_string',
    'import subprocess',
    'import sqlite3',
    'import os',
    'import hashlib',
    '',
    'app = Flask(__name__)',
    '',
    '# VULN 1: Hardcoded secret',
    'SECRET_KEY = "super_secret_key_12345"',
    'API_TOKEN = "ghp_ABCDEFGHIJKLMNOPQRSTUVWXYZabcdef"',
    '',
    '# VULN 2: SQL Injection',
    '@app.route("/user")',
    'def get_user():',
    '    username = request.args.get("name", "")',
    '    conn = sqlite3.connect("app.db")',
    '    cursor = conn.cursor()',
    '    query = f"SELECT * FROM users WHERE name = \'{username}\'"',
    '    cursor.execute(query)',
    '    return str(cursor.fetchall())',
    '',
    '# VULN 3: Command Injection',
    '@app.route("/ping")',
    'def ping():',
    '    host = request.args.get("host", "localhost")',
    '    result = subprocess.call(f"ping -c 1 {host}", shell=True)',
    '    return f"Ping result: {result}"',
    '',
    '# VULN 4: XSS (Cross-Site Scripting)',
    '@app.route("/greet")',
    'def greet():',
    '    name = request.args.get("name", "World")',
    '    return render_template_string(f"<h1>Hello {name}!</h1>")',
    '',
    '# VULN 5: Weak cryptography',
    '@app.route("/hash")',
    'def hash_password():',
    '    password = request.args.get("pw", "")',
    '    hashed = hashlib.md5(password.encode()).hexdigest()',
    '    return f"Hash: {hashed}"',
    '',
    '# VULN 6: Debug mode enabled',
    'if __name__ == "__main__":',
    '    app.run(host="0.0.0.0", port=5000, debug=True)',
    'PYEOF',
    ])

    db.code_block([
    'cat > requirements.txt << \'EOF\'',
    'flask==2.0.0',
    'requests==2.25.0',
    'pyyaml==5.3.1',
    'jinja2==2.11.3',
    'EOF',
    ])

    db.summary_list([
    'All AST tools installed: Bandit, Semgrep, ZAP, pip-audit, Syft, gitleaks',
    'Vulnerable app contains: SQLi, command injection, XSS, hardcoded secrets, weak crypto, debug mode',
    'Deliberately uses old dependency versions with known CVEs',
    ])

    # =====================================================================
    db.h1('Section 2 \u2014 SAST with Bandit')

    db.h2('2.1 \u2014 Run Bandit Scan')
    db.code_block([
    'cd ~/appsec-lab/vulnerable-app',
    'bandit -r . -ll',
    ])
    db.expected_output([
    'Test results:',
    '>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: "super_secret_key_12345"',
    '   Severity: Low   Confidence: Medium',
    '   Location: ./app.py:10',
    '',
    '>> Issue: [B608:hardcoded_sql_expressions] Possible SQL injection via string-based query',
    '   Severity: Medium   Confidence: Low',
    '   Location: ./app.py:17',
    '',
    '>> Issue: [B602:subprocess_popen_with_shell_equals_true] subprocess call with shell=True',
    '   Severity: High   Confidence: High',
    '   Location: ./app.py:24',
    '',
    '>> Issue: [B303:blacklist] Use of insecure MD5 hash function',
    '   Severity: Medium   Confidence: High',
    '   Location: ./app.py:35',
    '',
    '>> Issue: [B201:flask_debug_true] Flask app with debug=True',
    '   Severity: High   Confidence: Medium',
    '   Location: ./app.py:39',
    '',
    'Files tested: 1   Issues found: 7',
    ])

    db.h2('2.2 \u2014 Bandit Output Formats')
    db.code_block([
    '# JSON (for CI parsing)',
    'bandit -r . -f json -o bandit.json',
    'python3 -c "import json; d=json.load(open(\'bandit.json\')); print(f\\"Issues: {len(d[\'results\'])}\\")\"',
    '',
    '# SARIF (for GitHub Security tab)',
    'bandit -r . -f sarif -o bandit.sarif',
    '',
    '# HTML report',
    'bandit -r . -f html -o bandit.html',
    ])
    db.expected_output(['Issues: 7'])

    db.h2('2.3 \u2014 Bandit Configuration')
    db.code_block([
    'cat > .bandit << \'EOF\'',
    '[bandit]',
    'exclude: /tests,/venv',
    'skips: B101',
    'EOF',
    ])

    db.summary_list([
    'Bandit found 7 issues: SQLi, command injection, hardcoded secrets, weak crypto, debug mode',
    'Supports JSON, SARIF, HTML output for CI integration',
    'Configure via .bandit file to skip test-only issues (B101 = assert)',
    ])

    # =====================================================================
    db.h1('Section 3 \u2014 SAST with Semgrep')

    db.h2('3.1 \u2014 Run Semgrep with Auto Config')
    db.code_block([
    'cd ~/appsec-lab/vulnerable-app',
    'semgrep --config auto .',
    ])
    db.expected_output([
    'Scanning 1 file with 500+ Community rules.',
    '',
    'Findings:',
    '',
    '  app.py',
    '    python.flask.security.xss.template-injection',
    '      Detected Flask template injection via render_template_string.',
    '      17| return render_template_string(f"<h1>Hello {name}!</h1>")',
    '',
    '    python.lang.security.audit.subprocess-shell-true',
    '      subprocess call with shell=True identified, possible command injection.',
    '      24| result = subprocess.call(f"ping -c 1 {host}", shell=True)',
    '',
    '    python.lang.security.audit.formatted-sql-query',
    '      Detected string-formatted SQL query. Use parameterized queries.',
    '      17| query = f"SELECT * FROM users WHERE name = \'{username}\'"',
    '',
    '    python.lang.security.audit.md5-used',
    '      MD5 hash detected. Use SHA-256 or bcrypt for passwords.',
    '      35| hashed = hashlib.md5(password.encode()).hexdigest()',
    '',
    'Ran 500+ rules on 1 file: 8 findings.',
    ])

    db.h2('3.2 \u2014 Semgrep Custom Rules')
    db.code_block([
    'cat > ~/appsec-lab/semgrep-rules.yml << \'EOF\'',
    'rules:',
    '  - id: velocitydeploy-no-debug-mode',
    '    patterns:',
    '      - pattern: app.run(..., debug=True, ...)',
    '    message: "Flask debug mode must not be enabled in production"',
    '    languages: [python]',
    '    severity: ERROR',
    '    metadata:',
    '      cwe: CWE-489',
    '      category: security',
    '',
    '  - id: velocitydeploy-no-hardcoded-tokens',
    '    patterns:',
    '      - pattern: $VAR = "ghp_$REST"',
    '    message: "GitHub personal access token detected in source code"',
    '    languages: [python]',
    '    severity: ERROR',
    '    metadata:',
    '      cwe: CWE-798',
    '      category: security',
    '',
    '  - id: velocitydeploy-use-parameterized-queries',
    '    patterns:',
    '      - pattern: |',
    '          $CURSOR.execute(f"...")',
    '    message: "Use parameterized queries instead of f-strings for SQL"',
    '    languages: [python]',
    '    severity: ERROR',
    '    metadata:',
    '      cwe: CWE-89',
    '      category: security',
    'EOF',
    'semgrep --config ~/appsec-lab/semgrep-rules.yml ~/appsec-lab/vulnerable-app/',
    ])
    db.expected_output([
    'Findings:',
    '  velocitydeploy-no-debug-mode',
    '    app.py:39  Flask debug mode must not be enabled in production',
    '',
    '  velocitydeploy-no-hardcoded-tokens',
    '    app.py:11  GitHub personal access token detected in source code',
    '',
    'Ran 3 rules on 1 file: 2 findings.',
    ])

    db.summary_list([
    'Semgrep found 8 issues with auto config (community rules)',
    'Custom rules target VelocityDeploy-specific patterns',
    'Semgrep supports 30+ languages (Python, JS, Go, Java, etc.)',
    'More context-aware than Bandit \u2014 understands data flow',
    ])

    # =====================================================================
    db.h1('Section 4 \u2014 SCA (Software Composition Analysis)')

    db.h2('4.1 \u2014 pip-audit')
    db.code_block([
    'cd ~/appsec-lab/vulnerable-app',
    'pip install -r requirements.txt 2>/dev/null',
    'pip-audit -r requirements.txt',
    ])
    db.expected_output([
    'Found 6 known vulnerabilities in 4 packages',
    'Name       Version  ID             Fix Versions',
    '---------  -------  -------------  ------------',
    'flask      2.0.0    PYSEC-2023-... 2.3.2',
    'jinja2     2.11.3   CVE-2024-...   3.1.3',
    'pyyaml     5.3.1    CVE-2020-...   5.4',
    'requests   2.25.0   CVE-2023-...   2.31.0',
    '...',
    ])

    db.h2('4.2 \u2014 pip-audit Output Formats')
    db.code_block([
    '# JSON output',
    'pip-audit -r requirements.txt -f json -o pip-audit.json',
    'python3 -c "import json; d=json.load(open(\'pip-audit.json\')); print(f\\"Vulnerabilities: {len(d[\'dependencies\'])}\\")\"',
    ])
    db.expected_output(['Vulnerabilities: 4'])

    db.h2('4.3 \u2014 Fix Vulnerable Dependencies')
    db.code_block([
    'cat > requirements-fixed.txt << \'EOF\'',
    'flask==3.0.0',
    'requests==2.31.0',
    'pyyaml==6.0.1',
    'jinja2==3.1.3',
    'EOF',
    'pip-audit -r requirements-fixed.txt',
    ])
    db.expected_output([
    'No known vulnerabilities found',
    ])

    db.summary_list([
    'pip-audit found 6 known CVEs in 4 outdated packages',
    'Updating to latest versions resolves all known vulnerabilities',
    'Run pip-audit in CI to catch new CVEs automatically',
    ])

    # =====================================================================
    db.h1('Section 5 \u2014 Secret Detection with gitleaks')

    db.h2('5.1 \u2014 Initialize Git and Scan')
    db.code_block([
    'cd ~/appsec-lab/vulnerable-app',
    'git init && git add . && git commit -m "initial"',
    'gitleaks detect --source . -v',
    ])
    db.expected_output([
    'Finding:     API_TOKEN = "ghp_ABCDEFGHIJKLMNOPQRSTUVWXYZabcdef"',
    'Secret:      ghp_ABCDEFGHIJKLMNOPQRSTUVWXYZabcdef',
    'RuleID:      github-pat',
    'Entropy:     4.52',
    'File:        app.py',
    'Line:        11',
    'Commit:      abc1234...',
    '',
    'Finding:     SECRET_KEY = "super_secret_key_12345"',
    'Secret:      super_secret_key_12345',
    'RuleID:      generic-api-key',
    'Entropy:     3.87',
    'File:        app.py',
    'Line:        10',
    '',
    '2 leaks found.',
    ])

    db.h2('5.2 \u2014 gitleaks in Pre-commit')
    db.code_block([
    'cat > .pre-commit-config.yaml << \'EOF\'',
    'repos:',
    '  - repo: https://github.com/gitleaks/gitleaks',
    '    rev: v8.18.0',
    '    hooks:',
    '      - id: gitleaks',
    'EOF',
    'pip3 install pre-commit',
    'pre-commit install',
    ])
    db.expected_output(['pre-commit installed at .git/hooks/pre-commit'])

    db.h2('5.3 \u2014 gitleaks Configuration')
    db.code_block([
    'cat > .gitleaks.toml << \'EOF\'',
    'title = "VelocityDeploy gitleaks config"',
    '',
    '[allowlist]',
    '  description = "Allowed patterns"',
    '  paths = [',
    '    "tests/.*",',
    '    ".*/test_.*\\\\.py"',
    '  ]',
    '',
    '[[rules]]',
    '  id = "velocitydeploy-internal-token"',
    '  description = "VelocityDeploy internal API tokens"',
    '  regex = \'\'\'vd_[a-zA-Z0-9]{32,}\'\'\'',
    '  tags = ["internal", "velocitydeploy"]',
    'EOF',
    ])

    db.summary_list([
    'gitleaks detected 2 secrets: GitHub PAT and generic API key',
    'Pre-commit hook blocks commits containing secrets',
    'Custom rules detect organization-specific token patterns',
    'Scans git history, not just current files',
    ])

    # =====================================================================
    db.h1('Section 6 \u2014 DAST with OWASP ZAP')

    db.h2('6.1 \u2014 Start the Vulnerable App')
    db.code_block([
    'cd ~/appsec-lab/vulnerable-app',
    '# Create the database',
    'python3 -c "',
    'import sqlite3',
    'conn = sqlite3.connect(\'app.db\')',
    'c = conn.cursor()',
    'c.execute(\'CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, name TEXT, email TEXT)\')',
    'c.execute(\'INSERT INTO users VALUES (1, \"admin\", \"admin@velocitydeploy.com\")\')',
    'conn.commit()',
    'conn.close()',
    '"',
    '',
    '# Run the app in background',
    'python3 app.py &',
    'sleep 2',
    'curl -s http://localhost:5000/user?name=admin',
    ])
    db.expected_output(['[(1, \'admin\', \'admin@velocitydeploy.com\')]'])

    db.h2('6.2 \u2014 ZAP Baseline Scan')
    db.code_block([
    'docker run --rm --network host \\',
    '  ghcr.io/zaproxy/zaproxy:stable \\',
    '  zap-baseline.py -t http://localhost:5000 -J zap-report.json 2>&1 | tail -20',
    ])
    db.expected_output([
    'PASS: Cookie No HttpOnly Flag [10010]',
    'WARN-NEW: X-Frame-Options Header Not Set [10020] x 3',
    'WARN-NEW: X-Content-Type-Options Header Missing [10021] x 3',
    'WARN-NEW: Missing Anti-clickjacking Header [10027] x 3',
    'WARN-NEW: Content Security Policy (CSP) Header Not Set [10038] x 3',
    'WARN-NEW: Server Leaks Information via "X-Powered-By" [10037] x 1',
    'FAIL-NEW: 0     FAIL-INPROG: 0  WARN-NEW: 5     WARN-INPROG: 0',
    '  PASS: 1',
    ])

    db.h2('6.3 \u2014 ZAP Active Scan (More Thorough)')
    db.code_block([
    'docker run --rm --network host \\',
    '  ghcr.io/zaproxy/zaproxy:stable \\',
    '  zap-full-scan.py -t http://localhost:5000 -J zap-full.json -m 5 2>&1 | tail -15',
    ])
    db.expected_output([
    'WARN-NEW: SQL Injection [40018] x 2',
    'WARN-NEW: Cross Site Scripting (Reflected) [40012] x 1',
    'WARN-NEW: OS Command Injection [90020] x 1',
    'WARN-NEW: Missing Security Headers [various] x 5',
    'FAIL-NEW: 3     FAIL-INPROG: 0  WARN-NEW: 8     WARN-INPROG: 0',
    ])

    db.code_block([
    '# Stop the vulnerable app',
    'kill %1 2>/dev/null',
    ])

    db.summary_list([
    'ZAP baseline scan checks headers, cookies, and basic misconfigurations',
    'ZAP active scan found SQLi, XSS, and command injection at runtime',
    'DAST finds issues that SAST cannot (runtime behavior, header configs)',
    'Use baseline scan in CI (fast), active scan in staging (thorough)',
    ])

    # =====================================================================
    db.h1('Section 7 \u2014 SBOM Generation')

    db.h2('7.1 \u2014 Generate SBOM with Syft')
    db.code_block([
    '# SBOM from directory',
    'cd ~/appsec-lab/vulnerable-app',
    'syft dir:. -o spdx-json > sbom-spdx.json',
    'python3 -c "import json; d=json.load(open(\'sbom-spdx.json\')); print(f\\"Packages: {len(d[\'packages\'])}\\")\"',
    ])
    db.expected_output(['Packages: 12'])

    db.code_block([
    '# CycloneDX format',
    'syft dir:. -o cyclonedx-json > sbom-cdx.json',
    'python3 -c "import json; d=json.load(open(\'sbom-cdx.json\')); print(f\\"Components: {len(d[\'components\'])}\\")\"',
    ])
    db.expected_output(['Components: 12'])

    db.h2('7.2 \u2014 SBOM from Container Image')
    db.code_block([
    '# Generate SBOM from a Docker image',
    'syft python:3.11-slim -o spdx-json > python-slim-sbom.json',
    'python3 -c "import json; d=json.load(open(\'python-slim-sbom.json\')); print(f\\"Packages: {len(d[\'packages\'])}\\")\"',
    ])
    db.expected_output(['Packages: 98'])

    db.h2('7.3 \u2014 Scan SBOM for Vulnerabilities')
    db.code_block([
    '# Use Grype to scan the SBOM',
    'grype sbom:sbom-cdx.json',
    ])
    db.expected_output([
    'NAME        INSTALLED  FIXED-IN  TYPE    VULNERABILITY  SEVERITY',
    'flask       2.0.0      2.3.2     python  CVE-2023-...   High',
    'jinja2      2.11.3     3.1.3     python  CVE-2024-...   Medium',
    'pyyaml      5.3.1      5.4       python  CVE-2020-...   High',
    'requests    2.25.0     2.31.0    python  CVE-2023-...   Medium',
    ])

    db.summary_list([
    'Syft generates SBOMs in SPDX and CycloneDX formats',
    'SBOMs can be generated from directories or container images',
    'SBOMs enable vulnerability scanning without source code access',
    'Required by Executive Order 14028 and many compliance frameworks',
    ])

    # =====================================================================
    db.h1('Section 8 \u2014 Unified Security Dashboard')

    db.h2('8.1 \u2014 Combined Scan Script')
    db.code_block([
    'cat > ~/appsec-lab/full-scan.sh << \'EOF\'',
    '#!/bin/bash',
    'set -euo pipefail',
    '',
    'TARGET="${1:-.}"',
    'REPORT_DIR="security-reports"',
    'mkdir -p "$REPORT_DIR"',
    '',
    'echo "==================================="',
    'echo "  VelocityDeploy Security Scan"',
    'echo "==================================="',
    'echo ""',
    '',
    'PASS=0; FAIL=0',
    '',
    'echo "--- SAST: Bandit ---"',
    'if bandit -r "$TARGET" -ll -q 2>/dev/null; then',
    '  echo "  PASS: No high-severity SAST issues"',
    '  PASS=$((PASS+1))',
    'else',
    '  echo "  FAIL: SAST issues found"',
    '  FAIL=$((FAIL+1))',
    'fi',
    'bandit -r "$TARGET" -f json -o "$REPORT_DIR/bandit.json" 2>/dev/null || true',
    'echo ""',
    '',
    'echo "--- SAST: Semgrep ---"',
    'if semgrep --config auto "$TARGET" -q --error 2>/dev/null; then',
    '  echo "  PASS: No Semgrep findings"',
    '  PASS=$((PASS+1))',
    'else',
    '  echo "  FAIL: Semgrep findings detected"',
    '  FAIL=$((FAIL+1))',
    'fi',
    'echo ""',
    '',
    'echo "--- SCA: pip-audit ---"',
    'if [ -f "$TARGET/requirements.txt" ]; then',
    '  if pip-audit -r "$TARGET/requirements.txt" -q 2>/dev/null; then',
    '    echo "  PASS: No known vulnerable dependencies"',
    '    PASS=$((PASS+1))',
    '  else',
    '    echo "  FAIL: Vulnerable dependencies found"',
    '    FAIL=$((FAIL+1))',
    '  fi',
    'fi',
    'echo ""',
    '',
    'echo "--- Secrets: gitleaks ---"',
    'if gitleaks detect --source "$TARGET" --no-git -q 2>/dev/null; then',
    '  echo "  PASS: No secrets detected"',
    '  PASS=$((PASS+1))',
    'else',
    '  echo "  FAIL: Secrets found in source code"',
    '  FAIL=$((FAIL+1))',
    'fi',
    'echo ""',
    '',
    'echo "--- SBOM ---"',
    'syft dir:"$TARGET" -o spdx-json > "$REPORT_DIR/sbom.spdx.json" 2>/dev/null',
    'echo "  Generated: $REPORT_DIR/sbom.spdx.json"',
    'PASS=$((PASS+1))',
    'echo ""',
    '',
    'echo "==================================="',
    'echo "  Results: $PASS passed, $FAIL failed"',
    'echo "  Reports: $REPORT_DIR/"',
    'echo "==================================="',
    '',
    'exit $FAIL',
    'EOF',
    'chmod +x ~/appsec-lab/full-scan.sh',
    ])

    db.code_block([
    'cd ~/appsec-lab',
    'bash full-scan.sh vulnerable-app || true',
    ])
    db.expected_output([
    '===================================',
    '  VelocityDeploy Security Scan',
    '===================================',
    '',
    '--- SAST: Bandit ---',
    '  FAIL: SAST issues found',
    '',
    '--- SAST: Semgrep ---',
    '  FAIL: Semgrep findings detected',
    '',
    '--- SCA: pip-audit ---',
    '  FAIL: Vulnerable dependencies found',
    '',
    '--- Secrets: gitleaks ---',
    '  FAIL: Secrets found in source code',
    '',
    '--- SBOM ---',
    '  Generated: security-reports/sbom.spdx.json',
    '',
    '===================================',
    '  Results: 1 passed, 4 failed',
    '  Reports: security-reports/',
    '===================================',
    ])

    db.h2('8.2 \u2014 Tool Coverage Matrix')
    db.add_table(
    ['Vulnerability', 'Bandit', 'Semgrep', 'ZAP', 'pip-audit', 'gitleaks'],
    [
    ['SQL Injection', '\u2705', '\u2705', '\u2705', '', ''],
    ['Command Injection', '\u2705', '\u2705', '\u2705', '', ''],
    ['XSS', '', '\u2705', '\u2705', '', ''],
    ['Hardcoded Secrets', '\u2705', '\u2705', '', '', '\u2705'],
    ['Weak Crypto (MD5)', '\u2705', '\u2705', '', '', ''],
    ['Debug Mode', '\u2705', '\u2705', '', '', ''],
    ['Vulnerable Deps', '', '', '', '\u2705', ''],
    ['Missing Headers', '', '', '\u2705', '', ''],
    ['Git History Secrets', '', '', '', '', '\u2705'],
    ],
    )

    db.summary_list([
    'Combined script runs SAST + SCA + secret detection + SBOM generation',
    'No single tool catches everything \u2014 use all of them together',
    'DAST (ZAP) finds runtime issues SAST cannot detect',
    'SBOM provides transparency for downstream consumers',
    'Exit code reflects pass/fail for CI integration',
    ])

    # =====================================================================
    db.h1('Section 9 \u2014 Verification Checklist')

    db.add_table(['\u2610', 'Task', 'Evidence'], [
    ['\u2610', 'Bandit scan: 7 issues found', 'bandit output with B602, B608, B303, B105, B201'],
    ['\u2610', 'Semgrep scan: 8 findings with auto config', 'Template injection, SQLi, cmd injection, MD5'],
    ['\u2610', 'Custom Semgrep rules working', '2 custom VelocityDeploy rules triggered'],
    ['\u2610', 'pip-audit: 6 CVEs in old dependencies', 'CVEs for flask, jinja2, pyyaml, requests'],
    ['\u2610', 'pip-audit: 0 CVEs after fixing versions', 'No known vulnerabilities found'],
    ['\u2610', 'gitleaks: 2 secrets detected', 'GitHub PAT and generic API key'],
    ['\u2610', 'gitleaks pre-commit hook installed', 'pre-commit installed message'],
    ['\u2610', 'ZAP baseline scan completed', 'Header warnings reported'],
    ['\u2610', 'ZAP active scan found SQLi/XSS/CMDi', 'FAIL-NEW: 3 in ZAP output'],
    ['\u2610', 'SBOM generated (SPDX + CycloneDX)', 'sbom-spdx.json and sbom-cdx.json'],
    ['\u2610', 'SBOM scanned with Grype', 'Vulnerabilities found from SBOM'],
    ['\u2610', 'Full scan script ran against vulnerable app', '1 passed, 4 failed'],
    ['\u2610', 'Tool coverage matrix completed', 'Matrix shows which tool catches what'],
    ])

    db.h1('Key Takeaways')
    db.bullet('SAST (Bandit, Semgrep): finds code-level bugs without running the app')
    db.bullet('DAST (ZAP): finds runtime vulnerabilities by testing the live application')
    db.bullet('SCA (pip-audit): catches known CVEs in third-party dependencies')
    db.bullet('Secret detection (gitleaks): prevents credential leakage in source code')
    db.bullet('SBOM (Syft): provides software inventory for transparency and compliance')
    db.bullet('Defense-in-depth: no single tool catches everything \u2014 use the full toolkit')



    # Save
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    db.save(
        os.path.join(base, 'docx', '7.2_AppSec-Tooling-Project.docx'),
        os.path.join(base, 'markdown', '7.2_AppSec-Tooling-Project.md'),
    )


if __name__ == '__main__':
    generate()
