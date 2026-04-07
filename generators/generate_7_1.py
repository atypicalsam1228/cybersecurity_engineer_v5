"""
Generates Module 7.1 — CI/CD Pipeline Security
Cybersecurity Engineer & Architect Training Protocol
"""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from docx_helper import DocumentBuilder


def generate():
    db = DocumentBuilder()

    db.add_title('Module 6.1 \u2014 CI/CD Pipeline Security')

    db.add_table(['Field', 'Detail'], [
    ['Estimated Time', '2.5 \u2013 3 hours'],
    ['Difficulty', 'Intermediate-Advanced'],
    ['Prerequisites', 'Module 4.1 (Terraform), Module 5.1 (Containers)'],
    ['Scenario Company', 'VelocityDeploy \u2014 DevOps/platform engineering startup'],
    ['Environment', 'Ubuntu 22.04 VM with act (local GH Actions runner), Git'],
    ['Tools', 'GitHub Actions, act, git, OIDC concepts'],
    ])

    db.h1('Scenario')
    db.para(
    'VelocityDeploy builds deployment automation tools for enterprise clients. '
    'Their CI/CD pipelines handle sensitive credentials, build artifacts, and '
    'production deployments. After a competitor suffered a CI/CD supply chain '
    'attack, VelocityDeploy\u2019s security team has been tasked with hardening '
    'all pipelines. You will secure GitHub Actions workflows, implement '
    'proper secrets management, configure runner isolation, and build '
    'security gates into the deployment pipeline.'
    )

    db.h1('Learning Objectives')
    db.bullet('Identify and remediate common CI/CD security vulnerabilities')
    db.bullet('Harden GitHub Actions workflows (permissions, pinned actions, environment protection)')
    db.bullet('Implement secrets management with environment-scoped secrets')
    db.bullet('Configure OIDC authentication for cloud providers (no long-lived keys)')
    db.bullet('Set up branch protection rules and required status checks')
    db.bullet('Build security scanning gates into CI/CD pipelines')
    db.bullet('Implement runner isolation and self-hosted runner security')
    db.bullet('Create a CI/CD security checklist for production pipelines')

    # =====================================================================
    db.h1('Section 1 \u2014 Lab Setup')

    db.h2('1.1 \u2014 Install act (Local GitHub Actions Runner)')
    db.code_block([
    'curl -s https://raw.githubusercontent.com/nektos/act/master/install.sh | sudo bash',
    'act --version',
    ])
    db.expected_output(['act version 0.2.x'])

    db.h2('1.2 \u2014 Create Project Repository')
    db.code_block([
    'mkdir -p ~/cicd-security-lab',
    'cd ~/cicd-security-lab',
    'git init',
    'mkdir -p .github/workflows src tests',
    '',
    '# Simple Python app to build/test',
    'cat > src/app.py << \'PYEOF\'',
    'def add(a, b):',
    '    return a + b',
    '',
    'def health():',
    '    return {"status": "healthy", "version": "1.0.0"}',
    'PYEOF',
    '',
    'cat > tests/test_app.py << \'PYEOF\'',
    'import sys',
    'sys.path.insert(0, "src")',
    'from app import add, health',
    '',
    'def test_add():',
    '    assert add(2, 3) == 5',
    '',
    'def test_health():',
    '    result = health()',
    '    assert result["status"] == "healthy"',
    'PYEOF',
    '',
    'cat > requirements.txt << \'EOF\'',
    'pytest==8.0.0',
    'flask==3.0.0',
    'EOF',
    '',
    'git add . && git commit -m "Initial commit"',
    ])
    db.expected_output([
    '[main (root-commit) abc1234] Initial commit',
    ' 4 files changed, 20 insertions(+)',
    ])

    db.summary_list([
    'act installed for local GitHub Actions testing',
    'Sample Python project with tests initialized',
    'Git repository ready for workflow development',
    ])

    # =====================================================================
    db.h1('Section 2 \u2014 Insecure Pipeline (Baseline)')

    db.h2('2.1 \u2014 Create an Insecure Workflow')
    db.code_block([
    'cat > .github/workflows/insecure.yml << \'EOF\'',
    'name: Insecure CI',
    '',
    '# BAD: Trigger on all events',
    'on: [push, pull_request, pull_request_target]',
    '',
    'jobs:',
    '  build:',
    '    runs-on: ubuntu-latest',
    '    # BAD: No permissions block (defaults to read-write all)',
    '    steps:',
    '      # BAD: Unpinned action (uses tag, not SHA)',
    '      - uses: actions/checkout@v4',
    '',
    '      # BAD: Uses user-controlled input in run command',
    '      - name: Greet PR author',
    '        run: echo "Hello ${{ github.event.pull_request.title }}"',
    '',
    '      - uses: actions/setup-python@v5',
    '        with:',
    '          python-version: "3.11"',
    '',
    '      # BAD: pip install without hash verification',
    '      - run: pip install -r requirements.txt',
    '',
    '      - run: pytest tests/',
    '',
    '      # BAD: Hardcoded secret in workflow',
    '      - name: Deploy',
    '        run: |',
    '          curl -X POST https://api.velocitydeploy.com/deploy \\',
    '            -H "Authorization: Bearer ghp_FAKE_TOKEN_12345" \\',
    '            -d \'{"version": "latest"}\'',
    'EOF',
    ])

    db.h2('2.2 \u2014 Identify Vulnerabilities')
    db.add_table(
    ['#', 'Vulnerability', 'Risk', 'CWE'],
    [
    ['1', 'pull_request_target trigger', 'Attacker can run code with write access via forked PR', 'CWE-284'],
    ['2', 'No permissions block', 'Workflow has read-write to repo, packages, deployments', 'CWE-250'],
    ['3', 'Unpinned actions (tag ref)', 'Tag can be moved to malicious commit', 'CWE-829'],
    ['4', 'Script injection via PR title', 'Attacker puts shell commands in PR title', 'CWE-78'],
    ['5', 'No pip hash verification', 'Dependency confusion / typosquatting attacks', 'CWE-494'],
    ['6', 'Hardcoded secret', 'Token visible to anyone with repo read access', 'CWE-798'],
    ],
    )

    db.note('\u26a0\ufe0f', 'Each vulnerability is exploitable in real-world attacks. GitHub Actions supply chain attacks are increasingly common.')

    db.summary_list([
    'Six distinct vulnerabilities identified in the insecure workflow',
    'pull_request_target is the most dangerous: runs fork code with repo write access',
    'Hardcoded secrets are the most common: visible in git history forever',
    ])

    # =====================================================================
    db.h1('Section 3 \u2014 Hardened Workflow')

    db.h2('3.1 \u2014 Secure CI Workflow')
    db.code_block([
    'cat > .github/workflows/secure-ci.yml << \'EOF\'',
    'name: Secure CI',
    '',
    '# SECURE: Only trigger on push/PR to specific branches',
    'on:',
    '  push:',
    '    branches: [main, develop]',
    '  pull_request:',
    '    branches: [main]',
    '',
    '# SECURE: Minimal top-level permissions',
    'permissions:',
    '  contents: read',
    '',
    'jobs:',
    '  lint-and-test:',
    '    runs-on: ubuntu-latest',
    '    timeout-minutes: 10',
    '    # SECURE: Job-level permissions (most restrictive)',
    '    permissions:',
    '      contents: read',
    '    steps:',
    '      # SECURE: Pinned to full commit SHA',
    '      - uses: actions/checkout@b4ffde65f46336ab88eb53be808477a3936bae11  # v4.1.1',
    '',
    '      - uses: actions/setup-python@0a5c61591373683505ea898e09a3ea4f39ef2b9c  # v5.0.0',
    '        with:',
    '          python-version: "3.11"',
    '          cache: "pip"',
    '',
    '      # SECURE: Install with hash verification',
    '      - name: Install dependencies',
    '        run: pip install --require-hashes -r requirements-locked.txt',
    '',
    '      - name: Run tests',
    '        run: pytest tests/ --tb=short -q',
    '',
    '  security-scan:',
    '    runs-on: ubuntu-latest',
    '    timeout-minutes: 10',
    '    permissions:',
    '      contents: read',
    '      security-events: write   # For SARIF upload only',
    '    needs: [lint-and-test]',
    '    steps:',
    '      - uses: actions/checkout@b4ffde65f46336ab88eb53be808477a3936bae11',
    '',
    '      # SECURE: Reference PR title safely via env var',
    '      - name: Log PR info',
    '        env:',
    '          PR_TITLE: ${{ github.event.pull_request.title }}',
    '        run: echo "Processing PR: ${PR_TITLE}"',
    '',
    '      - name: Run Trivy',
    '        uses: aquasecurity/trivy-action@d710a1a3e62ead4ab893f2d9fcf42a0e21b5da22  # v0.18.0',
    '        with:',
    '          scan-type: fs',
    '          scan-ref: .',
    '          severity: HIGH,CRITICAL',
    '          exit-code: 1',
    '',
    '  deploy:',
    '    runs-on: ubuntu-latest',
    '    timeout-minutes: 15',
    '    needs: [lint-and-test, security-scan]',
    '    if: github.ref == \'refs/heads/main\' && github.event_name == \'push\'',
    '    # SECURE: Requires environment approval',
    '    environment:',
    '      name: production',
    '      url: https://app.velocitydeploy.com',
    '    permissions:',
    '      contents: read',
    '      id-token: write   # For OIDC',
    '    steps:',
    '      - uses: actions/checkout@b4ffde65f46336ab88eb53be808477a3936bae11',
    '',
    '      # SECURE: OIDC authentication (no long-lived secrets)',
    '      - name: Configure AWS credentials via OIDC',
    '        uses: aws-actions/configure-aws-credentials@e3dd6a429d7300a6a4c196c26e071d42e0343502  # v4.0.2',
    '        with:',
    '          role-to-assume: arn:aws:iam::123456789012:role/github-deploy',
    '          aws-region: us-east-1',
    '',
    '      # SECURE: Deploy using environment secret',
    '      - name: Deploy',
    '        env:',
    '          DEPLOY_TOKEN: ${{ secrets.DEPLOY_TOKEN }}',
    '        run: |',
    '          echo "Deploying version ${GITHUB_SHA::8} to production"',
    '          # Use $DEPLOY_TOKEN securely via env var',
    'EOF',
    ])

    db.h2('3.2 \u2014 Comparison: Insecure vs Secure')
    db.add_table(
    ['Aspect', 'Insecure', 'Secure'],
    [
    ['Trigger', 'push, PR, PR_target', 'push (main/develop), PR (main only)'],
    ['Permissions', 'Default (read-write all)', 'contents: read (minimal)'],
    ['Action refs', 'Tag (v4)', 'Full SHA (immutable)'],
    ['User input', 'Direct in run:', 'Via env: block (no injection)'],
    ['Dependencies', 'pip install (no verification)', '--require-hashes (pinned)'],
    ['Secrets', 'Hardcoded in workflow', 'Environment secrets + OIDC'],
    ['Deploy gate', 'None', 'Environment approval required'],
    ['Timeout', 'None (infinite)', '10-15 minutes'],
    ],
    )

    db.summary_list([
    'Minimal permissions: contents: read at top, specific permissions per job',
    'SHA-pinned actions prevent tag hijacking',
    'Environment variables prevent script injection',
    'OIDC eliminates long-lived cloud credentials',
    'Environment protection gates require approval for production deploys',
    ])

    # =====================================================================
    db.h1('Section 4 \u2014 Secrets Management')

    db.h2('4.1 \u2014 GitHub Secrets Hierarchy')
    db.add_table(
    ['Level', 'Scope', 'Use Case', 'Security'],
    [
    ['Organization', 'All repos in org', 'Shared registry creds', 'Org admin controls'],
    ['Repository', 'Single repo', 'API keys, tokens', 'Repo admin controls'],
    ['Environment', 'Specific environment', 'Prod deploy creds', 'Requires reviewer approval'],
    ],
    )

    db.h2('4.2 \u2014 Create Locked Requirements (Hash Pinning)')
    db.code_block([
    'cd ~/cicd-security-lab',
    'pip install pip-tools',
    'pip-compile --generate-hashes requirements.txt -o requirements-locked.txt',
    'head -20 requirements-locked.txt',
    ])
    db.expected_output([
    '#',
    '# This file is autogenerated by pip-compile with Python 3.11',
    '#',
    'flask==3.0.0 \\',
    '    --hash=sha256:21c... \\',
    '    --hash=sha256:cfb...',
    'pytest==8.0.0 \\',
    '    --hash=sha256:1af... \\',
    '    --hash=sha256:516...',
    '...',
    ])

    db.h2('4.3 \u2014 Secrets Rotation Script')
    db.code_block([
    'cat > ~/cicd-security-lab/scripts/rotate-secrets.sh << \'EOF\'',
    '#!/bin/bash',
    'set -euo pipefail',
    '',
    'echo "=== Secret Rotation Checklist ==="',
    'echo ""',
    'echo "1. Generate new credential in target service"',
    'echo "2. Update GitHub secret:"',
    'echo "   gh secret set DEPLOY_TOKEN --env production < new-token.txt"',
    'echo "3. Verify deployment still works"',
    'echo "4. Revoke old credential in target service"',
    'echo "5. Delete local token file:"',
    'echo "   shred -u new-token.txt"',
    'echo ""',
    'echo "Secrets to rotate:"',
    'echo "  - DEPLOY_TOKEN (every 90 days)"',
    'echo "  - REGISTRY_PASSWORD (every 90 days)"',
    'echo "  - SIGNING_KEY_PASSWORD (every 180 days)"',
    'EOF',
    'chmod +x ~/cicd-security-lab/scripts/rotate-secrets.sh',
    'bash ~/cicd-security-lab/scripts/rotate-secrets.sh',
    ])

    db.expected_output([
    '=== Secret Rotation Checklist ===',
    '',
    '1. Generate new credential in target service',
    '2. Update GitHub secret:',
    '   gh secret set DEPLOY_TOKEN --env production < new-token.txt',
    '3. Verify deployment still works',
    '4. Revoke old credential in target service',
    '5. Delete local token file:',
    '   shred -u new-token.txt',
    '',
    'Secrets to rotate:',
    '  - DEPLOY_TOKEN (every 90 days)',
    '  - REGISTRY_PASSWORD (every 90 days)',
    '  - SIGNING_KEY_PASSWORD (every 180 days)',
    ])

    db.summary_list([
    'Environment-scoped secrets are the most secure level',
    'Hash-pinned dependencies prevent supply chain tampering',
    'Rotate secrets on a regular schedule (90/180 days)',
    'Use shred to securely delete local copies of secrets',
    ])

    # =====================================================================
    db.h1('Section 5 \u2014 OIDC Authentication')

    db.h2('5.1 \u2014 How OIDC Replaces Static Credentials')
    db.add_table(
    ['Aspect', 'Static Keys', 'OIDC'],
    [
    ['Credential type', 'Long-lived access key + secret', 'Short-lived JWT token (15 min)'],
    ['Storage', 'GitHub secret (encrypted at rest)', 'No storage needed'],
    ['Rotation', 'Manual, every 90 days', 'Automatic, every run'],
    ['Blast radius', 'Key valid until revoked', 'Token expires in 15 minutes'],
    ['Audit', 'Hard to attribute to specific run', 'JWT contains repo, branch, SHA'],
    ],
    )

    db.h2('5.2 \u2014 AWS OIDC Trust Policy (Reference)')
    db.code_block([
    '# AWS IAM Trust Policy for GitHub Actions OIDC',
    'cat << \'EOF\'',
    '{',
    '  "Version": "2012-10-17",',
    '  "Statement": [',
    '    {',
    '      "Effect": "Allow",',
    '      "Principal": {',
    '        "Federated": "arn:aws:iam::123456789012:oidc-provider/token.actions.githubusercontent.com"',
    '      },',
    '      "Action": "sts:AssumeRoleWithWebIdentity",',
    '      "Condition": {',
    '        "StringEquals": {',
    '          "token.actions.githubusercontent.com:aud": "sts.amazonaws.com"',
    '        },',
    '        "StringLike": {',
    '          "token.actions.githubusercontent.com:sub": "repo:VelocityDeploy/app:ref:refs/heads/main"',
    '        }',
    '      }',
    '    }',
    '  ]',
    '}',
    'EOF',
    ])

    db.note('\U0001f4a1', 'The sub condition restricts OIDC to the main branch only \u2014 feature branches cannot assume the deployment role.')

    db.h2('5.3 \u2014 OIDC Workflow Example')
    db.code_block([
    'cat > .github/workflows/oidc-deploy.yml << \'EOF\'',
    'name: OIDC Deploy',
    '',
    'on:',
    '  push:',
    '    branches: [main]',
    '',
    'permissions:',
    '  id-token: write    # Required for OIDC',
    '  contents: read',
    '',
    'jobs:',
    '  deploy:',
    '    runs-on: ubuntu-latest',
    '    environment: production',
    '    steps:',
    '      - uses: actions/checkout@b4ffde65f46336ab88eb53be808477a3936bae11',
    '',
    '      - name: Configure AWS via OIDC',
    '        uses: aws-actions/configure-aws-credentials@e3dd6a429d7300a6a4c196c26e071d42e0343502',
    '        with:',
    '          role-to-assume: arn:aws:iam::123456789012:role/github-deploy',
    '          aws-region: us-east-1',
    '',
    '      - name: Verify identity',
    '        run: aws sts get-caller-identity',
    'EOF',
    ])

    db.summary_list([
    'OIDC provides short-lived tokens scoped to specific repo/branch',
    'No long-lived credentials stored in GitHub secrets',
    'Trust policy restricts which repos/branches can assume the role',
    'id-token: write permission required for OIDC token generation',
    ])

    # =====================================================================
    db.h1('Section 6 \u2014 Branch Protection & Environment Rules')

    db.h2('6.1 \u2014 Branch Protection Rules')
    db.code_block([
    '# Configure branch protection via GitHub CLI',
    'cat << \'EOF\'',
    '# Run these commands against your GitHub repo:',
    '',
    '# Require PR reviews before merging to main',
    'gh api repos/{owner}/{repo}/branches/main/protection \\',
    '  -X PUT \\',
    '  -f required_pull_request_reviews[required_approving_review_count]=1 \\',
    '  -f required_pull_request_reviews[dismiss_stale_reviews]=true \\',
    '  -f required_pull_request_reviews[require_code_owner_reviews]=true \\',
    '  -f required_status_checks[strict]=true \\',
    '  -f "required_status_checks[contexts][]=lint-and-test" \\',
    '  -f "required_status_checks[contexts][]=security-scan" \\',
    '  -f enforce_admins=true \\',
    '  -f restrictions=null \\',
    '  -f allow_force_pushes=false \\',
    '  -f allow_deletions=false',
    'EOF',
    ])

    db.h2('6.2 \u2014 Branch Protection Checklist')
    db.add_table(
    ['\u2610', 'Rule', 'Purpose'],
    [
    ['\u2610', 'Require pull request reviews (1+)', 'No direct pushes; code reviewed before merge'],
    ['\u2610', 'Dismiss stale reviews on new commits', 'Prevent approving then pushing malicious code'],
    ['\u2610', 'Require CODEOWNERS review', 'Security team must approve security-sensitive files'],
    ['\u2610', 'Require status checks to pass', 'Tests and security scans must pass before merge'],
    ['\u2610', 'Require branches to be up to date', 'Prevent merging stale branches'],
    ['\u2610', 'Enforce for admins', 'No one can bypass protections'],
    ['\u2610', 'Disable force pushes', 'Prevent history rewriting on main'],
    ['\u2610', 'Disable branch deletion', 'Protect main branch from accidental deletion'],
    ],
    )

    db.h2('6.3 \u2014 CODEOWNERS File')
    db.code_block([
    'cat > ~/cicd-security-lab/.github/CODEOWNERS << \'EOF\'',
    '# Security team must review CI/CD changes',
    '.github/workflows/    @velocitydeploy/security-team',
    '.github/CODEOWNERS    @velocitydeploy/security-team',
    '',
    '# Security team reviews IaC changes',
    'terraform/            @velocitydeploy/security-team @velocitydeploy/infra-team',
    '',
    '# Security reviews Dockerfiles',
    'Dockerfile*           @velocitydeploy/security-team',
    'docker-compose*       @velocitydeploy/security-team',
    'EOF',
    ])

    db.summary_list([
    'Branch protection prevents direct pushes to main',
    'Required status checks gate merges on tests + security scans',
    'CODEOWNERS requires security team review for CI/CD and IaC changes',
    'Enforce for admins ensures no one can bypass protections',
    ])

    # =====================================================================
    db.h1('Section 7 \u2014 Runner Security')

    db.h2('7.1 \u2014 Self-Hosted Runner Hardening')
    db.add_table(
    ['Control', 'Implementation', 'Risk Mitigated'],
    [
    ['Ephemeral runners', '--ephemeral flag: new runner per job', 'Persistent compromise'],
    ['Runner groups', 'Limit which repos can use runners', 'Lateral movement'],
    ['Network isolation', 'Private subnet, no internet egress', 'Data exfiltration'],
    ['Minimal tooling', 'Only install required tools', 'Attack surface reduction'],
    ['Non-root execution', 'Run runner service as dedicated user', 'Privilege escalation'],
    ['Disk cleanup', 'Clean workspace after each job', 'Secret leakage between jobs'],
    ],
    )

    db.h2('7.2 \u2014 Runner Cleanup Script')
    db.code_block([
    'cat > ~/cicd-security-lab/scripts/runner-cleanup.sh << \'EOF\'',
    '#!/bin/bash',
    'set -euo pipefail',
    '',
    '# Clean up after CI/CD job completion',
    'WORKSPACE="${RUNNER_WORKSPACE:-/tmp/runner}"',
    '',
    'echo "[cleanup] Removing workspace: ${WORKSPACE}"',
    'rm -rf "${WORKSPACE}"/*',
    '',
    'echo "[cleanup] Clearing Docker cache"',
    'docker system prune -f 2>/dev/null || true',
    '',
    'echo "[cleanup] Clearing pip cache"',
    'rm -rf ~/.cache/pip',
    '',
    'echo "[cleanup] Clearing npm cache"',
    'rm -rf ~/.npm/_cacache',
    '',
    'echo "[cleanup] Removing stale credentials"',
    'rm -f ~/.aws/credentials 2>/dev/null || true',
    'rm -f ~/.docker/config.json 2>/dev/null || true',
    '',
    'echo "[cleanup] Done"',
    'EOF',
    'chmod +x ~/cicd-security-lab/scripts/runner-cleanup.sh',
    'bash ~/cicd-security-lab/scripts/runner-cleanup.sh',
    ])
    db.expected_output([
    '[cleanup] Removing workspace: /tmp/runner',
    '[cleanup] Clearing Docker cache',
    '[cleanup] Clearing pip cache',
    '[cleanup] Clearing npm cache',
    '[cleanup] Removing stale credentials',
    '[cleanup] Done',
    ])

    db.summary_list([
    'Ephemeral runners eliminate persistence between jobs',
    'Workspace cleanup removes secrets, caches, and credentials',
    'Runner groups restrict which repos can use sensitive runners',
    'Non-root execution limits privilege escalation impact',
    ])

    # =====================================================================
    db.h1('Section 8 \u2014 Full Security Pipeline')

    db.h2('8.1 \u2014 Complete Secure Pipeline')
    db.code_block([
    'cat > .github/workflows/full-secure-pipeline.yml << \'EOF\'',
    'name: Full Secure Pipeline',
    '',
    'on:',
    '  push:',
    '    branches: [main]',
    '  pull_request:',
    '    branches: [main]',
    '',
    'permissions:',
    '  contents: read',
    '',
    'env:',
    '  PYTHON_VERSION: "3.11"',
    '',
    'jobs:',
    '  # Stage 1: Code Quality',
    '  lint:',
    '    runs-on: ubuntu-latest',
    '    timeout-minutes: 5',
    '    permissions:',
    '      contents: read',
    '    steps:',
    '      - uses: actions/checkout@b4ffde65f46336ab88eb53be808477a3936bae11',
    '      - uses: actions/setup-python@0a5c61591373683505ea898e09a3ea4f39ef2b9c',
    '        with:',
    '          python-version: ${{ env.PYTHON_VERSION }}',
    '      - run: pip install ruff',
    '      - run: ruff check src/',
    '',
    '  # Stage 2: Unit Tests',
    '  test:',
    '    runs-on: ubuntu-latest',
    '    timeout-minutes: 10',
    '    permissions:',
    '      contents: read',
    '    steps:',
    '      - uses: actions/checkout@b4ffde65f46336ab88eb53be808477a3936bae11',
    '      - uses: actions/setup-python@0a5c61591373683505ea898e09a3ea4f39ef2b9c',
    '        with:',
    '          python-version: ${{ env.PYTHON_VERSION }}',
    '      - run: pip install --require-hashes -r requirements-locked.txt',
    '      - run: pytest tests/ --tb=short -q',
    '',
    '  # Stage 3: Security Scanning',
    '  sast:',
    '    runs-on: ubuntu-latest',
    '    timeout-minutes: 10',
    '    permissions:',
    '      contents: read',
    '      security-events: write',
    '    needs: [lint, test]',
    '    steps:',
    '      - uses: actions/checkout@b4ffde65f46336ab88eb53be808477a3936bae11',
    '      - name: Run Bandit (SAST)',
    '        run: |',
    '          pip install bandit',
    '          bandit -r src/ -f sarif -o bandit.sarif || true',
    '      - name: Upload SARIF',
    '        if: always()',
    '        uses: github/codeql-action/upload-sarif@v3',
    '        with:',
    '          sarif_file: bandit.sarif',
    '',
    '  dependency-check:',
    '    runs-on: ubuntu-latest',
    '    timeout-minutes: 10',
    '    permissions:',
    '      contents: read',
    '    needs: [lint, test]',
    '    steps:',
    '      - uses: actions/checkout@b4ffde65f46336ab88eb53be808477a3936bae11',
    '      - name: Check for known vulnerabilities',
    '        run: |',
    '          pip install pip-audit',
    '          pip-audit -r requirements.txt',
    '',
    '  # Stage 4: Container Build & Scan',
    '  container:',
    '    runs-on: ubuntu-latest',
    '    timeout-minutes: 15',
    '    permissions:',
    '      contents: read',
    '    needs: [sast, dependency-check]',
    '    steps:',
    '      - uses: actions/checkout@b4ffde65f46336ab88eb53be808477a3936bae11',
    '      - name: Build image',
    '        run: docker build -t app:${{ github.sha }} .',
    '      - name: Scan image',
    '        uses: aquasecurity/trivy-action@d710a1a3e62ead4ab893f2d9fcf42a0e21b5da22',
    '        with:',
    '          image-ref: app:${{ github.sha }}',
    '          severity: HIGH,CRITICAL',
    '          exit-code: 1',
    '',
    '  # Stage 5: Deploy (main only)',
    '  deploy:',
    '    if: github.ref == \'refs/heads/main\' && github.event_name == \'push\'',
    '    runs-on: ubuntu-latest',
    '    timeout-minutes: 15',
    '    needs: [container]',
    '    environment: production',
    '    permissions:',
    '      contents: read',
    '      id-token: write',
    '    steps:',
    '      - uses: actions/checkout@b4ffde65f46336ab88eb53be808477a3936bae11',
    '      - name: Configure AWS via OIDC',
    '        uses: aws-actions/configure-aws-credentials@e3dd6a429d7300a6a4c196c26e071d42e0343502',
    '        with:',
    '          role-to-assume: ${{ vars.AWS_DEPLOY_ROLE }}',
    '          aws-region: us-east-1',
    '      - name: Deploy',
    '        env:',
    '          DEPLOY_TOKEN: ${{ secrets.DEPLOY_TOKEN }}',
    '        run: echo "Deploying ${GITHUB_SHA::8} to production"',
    'EOF',
    ])

    db.h2('8.2 \u2014 Pipeline Flow')
    db.add_table(
    ['Stage', 'Job', 'Gate', 'Blocks Deploy?'],
    [
    ['1', 'lint', 'ruff passes', 'Yes'],
    ['2', 'test', 'pytest passes', 'Yes'],
    ['3a', 'sast', 'Bandit scan', 'Yes'],
    ['3b', 'dependency-check', 'pip-audit clean', 'Yes'],
    ['4', 'container', 'Trivy: no HIGH/CRIT', 'Yes'],
    ['5', 'deploy', 'Environment approval', 'N/A (final)'],
    ],
    )

    db.summary_list([
    '5-stage pipeline: lint \u2192 test \u2192 security scan \u2192 container scan \u2192 deploy',
    'Each stage gates the next: any failure blocks deployment',
    'SAST (Bandit) and dependency audit run in parallel after tests',
    'Container image scanned before deploy',
    'Production deploy requires environment approval + OIDC',
    ])

    # =====================================================================
    db.h1('Section 9 \u2014 CI/CD Security Audit Script')

    db.code_block([
    'cat > ~/cicd-security-lab/scripts/audit-workflows.sh << \'EOF\'',
    '#!/bin/bash',
    'set -euo pipefail',
    '',
    'echo "=== CI/CD Security Audit ==="',
    'echo ""',
    '',
    'WORKFLOWS=$(find .github/workflows -name "*.yml" -o -name "*.yaml" 2>/dev/null)',
    '',
    'for wf in $WORKFLOWS; do',
    '  echo "--- Auditing: $wf ---"',
    '  ',
    '  # Check for permissions block',
    '  if ! grep -q "permissions:" "$wf"; then',
    '    echo "  [FAIL] No permissions block found"',
    '  else',
    '    echo "  [PASS] Permissions block present"',
    '  fi',
    '  ',
    '  # Check for unpinned actions',
    '  if grep -E "uses:.*@v[0-9]" "$wf" | grep -v "#" > /dev/null 2>&1; then',
    '    echo "  [WARN] Unpinned actions found (using tag instead of SHA)"',
    '    grep -n "uses:.*@v[0-9]" "$wf" | head -3',
    '  else',
    '    echo "  [PASS] All actions appear to be SHA-pinned"',
    '  fi',
    '  ',
    '  # Check for script injection',
    '  if grep -E "run:.*\\$\\{\\{" "$wf" > /dev/null 2>&1; then',
    '    echo "  [WARN] Potential script injection: expression in run:"',
    '    grep -n "run:.*\\$\\{\\{" "$wf" | head -3',
    '  else',
    '    echo "  [PASS] No direct expression use in run: blocks"',
    '  fi',
    '  ',
    '  # Check for pull_request_target',
    '  if grep -q "pull_request_target" "$wf"; then',
    '    echo "  [FAIL] pull_request_target trigger found (dangerous)"',
    '  else',
    '    echo "  [PASS] No pull_request_target trigger"',
    '  fi',
    '  ',
    '  # Check for hardcoded secrets',
    '  if grep -iE "(password|token|key|secret).*=.*[a-zA-Z0-9]{20,}" "$wf" | grep -v "\\${{" > /dev/null 2>&1; then',
    '    echo "  [FAIL] Possible hardcoded secret detected"',
    '  else',
    '    echo "  [PASS] No hardcoded secrets detected"',
    '  fi',
    '  ',
    '  echo ""',
    'done',
    'EOF',
    'chmod +x ~/cicd-security-lab/scripts/audit-workflows.sh',
    'cd ~/cicd-security-lab && bash scripts/audit-workflows.sh',
    ])

    db.expected_output([
    '=== CI/CD Security Audit ===',
    '',
    '--- Auditing: .github/workflows/insecure.yml ---',
    '  [FAIL] No permissions block found',
    '  [WARN] Unpinned actions found (using tag instead of SHA)',
    '    5:      - uses: actions/checkout@v4',
    '  [WARN] Potential script injection: expression in run:',
    '  [FAIL] Possible hardcoded secret detected',
    '',
    '--- Auditing: .github/workflows/secure-ci.yml ---',
    '  [PASS] Permissions block present',
    '  [PASS] All actions appear to be SHA-pinned',
    '  [PASS] No direct expression use in run: blocks',
    '  [PASS] No pull_request_target trigger',
    '  [PASS] No hardcoded secrets detected',
    ])

    # =====================================================================
    db.h1('Section 10 \u2014 Verification Checklist')

    db.add_table(['\u2610', 'Task', 'Evidence'], [
    ['\u2610', 'Identified 6 vulnerabilities in insecure workflow', 'Vulnerability table completed'],
    ['\u2610', 'Created hardened workflow with minimal permissions', 'secure-ci.yml with contents: read'],
    ['\u2610', 'Actions pinned to full SHA (not tags)', 'SHA hashes in uses: directives'],
    ['\u2610', 'Script injection mitigated via env: block', 'PR_TITLE in env, not in run:'],
    ['\u2610', 'Hash-pinned dependencies (requirements-locked.txt)', '--require-hashes in pip install'],
    ['\u2610', 'OIDC trust policy created (reference)', 'AWS trust policy with sub condition'],
    ['\u2610', 'Branch protection checklist completed', '8 rules documented'],
    ['\u2610', 'CODEOWNERS file created', 'Security team reviews CI/CD files'],
    ['\u2610', 'Runner cleanup script tested', 'cleanup.sh output shown'],
    ['\u2610', 'Full 5-stage secure pipeline created', 'full-secure-pipeline.yml'],
    ['\u2610', 'CI/CD audit script passes on secure workflow', 'All PASS in audit output'],
    ['\u2610', 'CI/CD audit script catches insecure workflow', 'FAIL/WARN in audit output'],
    ])

    db.h1('Key Takeaways')
    db.bullet('Principle of least privilege: minimal permissions per job, not per workflow')
    db.bullet('Pin actions to SHA, not tags \u2014 tags can be moved to malicious commits')
    db.bullet('Never put user-controlled input directly in run: blocks \u2014 use env: instead')
    db.bullet('OIDC > static credentials: short-lived, scoped, auditable')
    db.bullet('Environment protection gates require human approval for production deploys')
    db.bullet('Audit workflows regularly: the audit script catches common misconfigurations')



    # Save
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    db.save(
        os.path.join(base, 'docx', '7.1_CICD-Pipeline-Security-Project.docx'),
        os.path.join(base, 'markdown', '7.1_CICD-Pipeline-Security-Project.md'),
    )


if __name__ == '__main__':
    generate()
