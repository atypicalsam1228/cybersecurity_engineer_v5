"""
Generates Module 6.1 — Container Fundamentals & Security
Cybersecurity Engineer & Architect Training Protocol
"""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from docx_helper import DocumentBuilder


def generate():
    db = DocumentBuilder()

    db.add_title('Module 5.1 \u2014 Container Fundamentals & Security')

    db.add_table(
    ['Field', 'Detail'],
    [
    ['Estimated Time', '2.5 \u2013 3 hours'],
    ['Difficulty', 'Intermediate'],
    ['Prerequisites', 'Module 1.1 (Linux Admin), Module 1.2 (Linux Hardening)'],
    ['Scenario Company', 'CloudBite Analytics \u2014 data analytics SaaS platform'],
    ['Environment', 'Ubuntu 22.04 VM with Docker installed (local, no cloud costs)'],
    ['Tools', 'Docker, Trivy, Grype, hadolint, dive'],
    ],
    )

    db.h1('Scenario')
    db.para(
    'CloudBite Analytics is migrating its monolithic data pipeline to '
    'containerized microservices. As the security engineer, you must ensure '
    'containers follow security best practices: minimal images, non-root '
    'users, read-only filesystems, kernel-level isolation (seccomp, AppArmor), '
    'and vulnerability-free images. You will build, harden, scan, and '
    'validate containers for production deployment.'
    )

    db.h1('Learning Objectives')
    db.bullet('Build Docker images using security-focused best practices')
    db.bullet('Implement multi-stage builds to minimize attack surface')
    db.bullet('Run containers as non-root with read-only filesystems')
    db.bullet('Apply seccomp profiles and AppArmor policies to containers')
    db.bullet('Scan images with Trivy and Grype for vulnerabilities')
    db.bullet('Lint Dockerfiles with hadolint for configuration issues')
    db.bullet('Inspect image layers with dive for secrets and bloat')
    db.bullet('Build a hardened container pipeline from Dockerfile to runtime')

    # =====================================================================
    # SECTION 1 \u2014 Lab Setup
    # =====================================================================
    db.h1('Section 1 \u2014 Lab Setup')

    db.h2('1.1 \u2014 Install Docker')
    db.code_block([
    '# Install Docker (if not already installed)',
    'curl -fsSL https://get.docker.com | sudo sh',
    'sudo usermod -aG docker $USER',
    'newgrp docker',
    'docker --version',
    ])
    db.expected_output([
    'Docker version 24.0.x, build ...',
    ])

    db.h2('1.2 \u2014 Install Security Tools')

    db.h3('Trivy (container scanner)')
    db.code_block([
    'sudo apt-get install -y wget apt-transport-https gnupg lsb-release',
    'wget -qO - https://aquasecurity.github.io/trivy-repo/deb/public.key | sudo apt-key add -',
    'echo "deb https://aquasecurity.github.io/trivy-repo/deb $(lsb_release -sc) main" | sudo tee /etc/apt/sources.list.d/trivy.list',
    'sudo apt-get update && sudo apt-get install -y trivy',
    'trivy --version',
    ])
    db.expected_output([
    'Version: 0.52.x',
    ])

    db.h3('Grype (alternative scanner)')
    db.code_block([
    'curl -sSfL https://raw.githubusercontent.com/anchore/grype/main/install.sh | sudo sh -s -- -b /usr/local/bin',
    'grype version',
    ])
    db.expected_output([
    'Application:  grype',
    'Version:      0.79.x',
    ])

    db.h3('hadolint (Dockerfile linter)')
    db.code_block([
    'wget -O hadolint https://github.com/hadolint/hadolint/releases/latest/download/hadolint-Linux-x86_64',
    'chmod +x hadolint && sudo mv hadolint /usr/local/bin/',
    'hadolint --version',
    ])
    db.expected_output([
    'Haskell Dockerfile Linter v2.12.x',
    ])

    db.h3('dive (image layer inspector)')
    db.code_block([
    'DIVE_VERSION=$(curl -sL "https://api.github.com/repos/wagoodman/dive/releases/latest" | grep \'"tag_name"\' | sed -E \'s/.*"v([^"]+)".*/\\1/\')',
    'curl -OL "https://github.com/wagoodman/dive/releases/download/v${DIVE_VERSION}/dive_${DIVE_VERSION}_linux_amd64.deb"',
    'sudo dpkg -i dive_*.deb',
    'dive --version',
    ])
    db.expected_output([
    'dive 0.12.x',
    ])

    db.code_block([
    'mkdir -p ~/container-lab && cd ~/container-lab',
    ])

    db.summary_list([
    'Docker, Trivy, Grype, hadolint, and dive installed',
    'Working directory: ~/container-lab',
    ])

    # =====================================================================
    # SECTION 2 \u2014 Insecure Container (Baseline)
    # =====================================================================
    db.h1('Section 2 \u2014 Building an Insecure Container (Baseline)')
    db.para(
    'First, build a deliberately insecure container to understand the risks. '
    'You will then harden it step by step.'
    )

    db.h2('2.1 \u2014 Insecure Dockerfile')
    db.code_block([
    'cat > ~/container-lab/Dockerfile.insecure << \'EOF\'',
    '# BAD: Using latest tag',
    'FROM ubuntu:latest',
    '',
    '# BAD: Running apt without cleanup',
    'RUN apt-get update && apt-get install -y \\',
    '    python3 python3-pip curl wget vim net-tools \\',
    '    && pip3 install flask requests',
    '',
    '# BAD: Copying everything (might include secrets)',
    'COPY . /app',
    '',
    '# BAD: No USER directive (runs as root)',
    'WORKDIR /app',
    '',
    '# BAD: Exposing unnecessary port',
    'EXPOSE 5000 22',
    '',
    '# BAD: Using shell form',
    'CMD python3 app.py',
    'EOF',
    ])

    db.h2('2.2 \u2014 Sample Application')
    db.code_block([
    'cat > ~/container-lab/app.py << \'EOF\'',
    'from flask import Flask, jsonify',
    'import os',
    'import socket',
    '',
    'app = Flask(__name__)',
    '',
    '@app.route("/health")',
    'def health():',
    '    return jsonify({',
    '        "status": "healthy",',
    '        "hostname": socket.gethostname(),',
    '        "user": os.getenv("USER", "unknown"),',
    '        "uid": os.getuid()',
    '    })',
    '',
    '@app.route("/")',
    'def index():',
    '    return jsonify({"service": "CloudBite Analytics API", "version": "1.0"})',
    '',
    'if __name__ == "__main__":',
    '    app.run(host="0.0.0.0", port=5000)',
    'EOF',
    ])

    db.h2('2.3 \u2014 Build and Inspect')
    db.code_block([
    'cd ~/container-lab',
    'docker build -f Dockerfile.insecure -t cloudbite-insecure:v1 .',
    'docker images cloudbite-insecure:v1 --format "{{.Repository}}:{{.Tag}} {{.Size}}"',
    ])

    db.expected_output([
    'cloudbite-insecure:v1 450MB',
    ])

    db.code_block([
    '# Check: what user does it run as?',
    'docker run --rm cloudbite-insecure:v1 whoami',
    ])
    db.expected_output([
    'root',
    ])

    db.code_block([
    '# Check: can it write to the filesystem?',
    'docker run --rm cloudbite-insecure:v1 touch /etc/pwned',
    'echo "Exit code: $?"',
    ])
    db.expected_output([
    'Exit code: 0',
    ])

    db.note('\u26a0\ufe0f', 'Running as root with a writable filesystem means a container escape could compromise the host.')

    db.summary_list([
    'Insecure container runs as root (UID 0)',
    'Writable filesystem allows modification of system files',
    'Image is 450MB \u2014 huge attack surface',
    'No .dockerignore, latest tag, unnecessary packages installed',
    ])

    # =====================================================================
    # SECTION 3 \u2014 Dockerfile Linting with hadolint
    # =====================================================================
    db.h1('Section 3 \u2014 Dockerfile Linting with hadolint')

    db.h2('3.1 \u2014 Lint the Insecure Dockerfile')
    db.code_block([
    'hadolint ~/container-lab/Dockerfile.insecure',
    ])

    db.expected_output([
    'Dockerfile.insecure:2 DL3007 warning: Using latest is prone to errors',
    'Dockerfile.insecure:5 DL3008 warning: Pin versions in apt-get install',
    'Dockerfile.insecure:5 DL3009 info: Delete the apt-get lists after installing',
    'Dockerfile.insecure:6 DL3013 warning: Pin versions in pip install',
    'Dockerfile.insecure:9 DL3020 error: Use COPY instead of ADD for files and folders',
    'Dockerfile.insecure:15 DL3025 warning: Use arguments JSON notation for CMD',
    ])

    db.h2('3.2 \u2014 hadolint Configuration')
    db.code_block([
    'cat > ~/container-lab/.hadolint.yaml << \'EOF\'',
    'ignored:',
    '  - DL3008   # Allow unpinned apt versions in dev',
    '',
    'trustedRegistries:',
    '  - docker.io',
    '  - gcr.io',
    '  - ghcr.io',
    '',
    'override:',
    '  warning:',
    '    - DL3025  # Promote CMD JSON notation to warning',
    'EOF',
    'hadolint --config ~/container-lab/.hadolint.yaml ~/container-lab/Dockerfile.insecure',
    ])

    db.expected_output([
    'Dockerfile.insecure:2 DL3007 warning: Using latest is prone to errors',
    'Dockerfile.insecure:6 DL3013 warning: Pin versions in pip install',
    'Dockerfile.insecure:15 DL3025 warning: Use arguments JSON notation for CMD',
    ])

    db.summary_list([
    'hadolint catches common Dockerfile issues before build',
    '.hadolint.yaml customizes rules per project',
    'Integrates into CI pipelines for automated linting',
    ])

    # =====================================================================
    # SECTION 4 \u2014 Multi-Stage Build & Hardened Dockerfile
    # =====================================================================
    db.h1('Section 4 \u2014 Multi-Stage Build & Hardened Dockerfile')

    db.h2('4.1 \u2014 Create .dockerignore')
    db.code_block([
    'cat > ~/container-lab/.dockerignore << \'EOF\'',
    '.git',
    '.env',
    '*.pyc',
    '__pycache__',
    'Dockerfile*',
    'docker-compose*',
    '.hadolint.yaml',
    '*.md',
    '.vscode',
    'tests/',
    'EOF',
    ])

    db.h2('4.2 \u2014 Secure Dockerfile')
    db.code_block([
    'cat > ~/container-lab/Dockerfile.secure << \'EOF\'',
    '# Stage 1: Build dependencies',
    'FROM python:3.11-slim AS builder',
    '',
    'WORKDIR /build',
    'COPY requirements.txt .',
    'RUN pip install --no-cache-dir --prefix=/install -r requirements.txt',
    '',
    '# Stage 2: Production image',
    'FROM python:3.11-slim',
    '',
    '# Security: Create non-root user',
    'RUN groupadd -r appuser && useradd -r -g appuser -d /app -s /sbin/nologin appuser',
    '',
    '# Security: Copy only built dependencies',
    'COPY --from=builder /install /usr/local',
    '',
    '# Security: Copy only application code',
    'COPY --chown=appuser:appuser app.py /app/',
    '',
    'WORKDIR /app',
    '',
    '# Security: Run as non-root',
    'USER appuser',
    '',
    '# Security: Only expose needed port',
    'EXPOSE 5000',
    '',
    '# Security: Use exec form for proper signal handling',
    'CMD ["python3", "app.py"]',
    '',
    '# Security: Health check',
    'HEALTHCHECK --interval=30s --timeout=3s --retries=3 \\',
    '  CMD python3 -c "import urllib.request; urllib.request.urlopen(\'http://localhost:5000/health\')" || exit 1',
    'EOF',
    ])

    db.code_block([
    'cat > ~/container-lab/requirements.txt << \'EOF\'',
    'flask==3.0.0',
    'requests==2.31.0',
    'EOF',
    ])

    db.h2('4.3 \u2014 Build Secure Image')
    db.code_block([
    'cd ~/container-lab',
    'docker build -f Dockerfile.secure -t cloudbite-secure:v1 .',
    'docker images cloudbite-secure:v1 --format "{{.Repository}}:{{.Tag}} {{.Size}}"',
    ])

    db.expected_output([
    'cloudbite-secure:v1 145MB',
    ])

    db.code_block([
    '# Verify: runs as non-root',
    'docker run --rm cloudbite-secure:v1 whoami',
    ])
    db.expected_output([
    'appuser',
    ])

    db.code_block([
    '# Verify: cannot write to system files',
    'docker run --rm cloudbite-secure:v1 sh -c "touch /etc/pwned 2>&1 || echo BLOCKED"',
    ])
    db.expected_output([
    'BLOCKED',
    ])

    db.h2('4.4 \u2014 Compare Image Sizes')
    db.code_block([
    'docker images --format "table {{.Repository}}:{{.Tag}}\t{{.Size}}" | grep cloudbite',
    ])
    db.expected_output([
    'REPOSITORY:TAG              SIZE',
    'cloudbite-insecure:v1       450MB',
    'cloudbite-secure:v1         145MB',
    ])

    db.note('\U0001f4a1', '68% size reduction means fewer packages, fewer vulnerabilities, and smaller attack surface.')

    db.summary_list([
    'Multi-stage build: build deps in stage 1, copy only artifacts to stage 2',
    'Non-root user (appuser) prevents privilege escalation',
    '.dockerignore excludes secrets, tests, and build files',
    'Pinned versions for reproducibility and security',
    'Image size reduced from 450MB to 145MB',
    ])

    # =====================================================================
    # SECTION 5 \u2014 Image Scanning with Trivy
    # =====================================================================
    db.h1('Section 5 \u2014 Image Scanning with Trivy')

    db.h2('5.1 \u2014 Scan the Insecure Image')
    db.code_block([
    'trivy image cloudbite-insecure:v1',
    ])

    db.expected_output([
    'cloudbite-insecure:v1 (ubuntu 22.04)',
    '',
    'Total: 127 (UNKNOWN: 2, LOW: 45, MEDIUM: 52, HIGH: 22, CRITICAL: 6)',
    '',
    '\u250c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2510',
    '\u2502 Library          \u2502 Severity  \u2502 CVE      \u2502 Fixed Version \u2502',
    '\u251c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u253c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u253c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u253c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2524',
    '\u2502 libssl3          \u2502 CRITICAL  \u2502 CVE-...  \u2502 3.0.x         \u2502',
    '\u2502 curl             \u2502 HIGH      \u2502 CVE-...  \u2502 7.88.x        \u2502',
    '\u2502 ...              \u2502           \u2502          \u2502               \u2502',
    '\u2514\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2518',
    ])

    db.h2('5.2 \u2014 Scan the Secure Image')
    db.code_block([
    'trivy image cloudbite-secure:v1',
    ])

    db.expected_output([
    'cloudbite-secure:v1 (debian 12.4)',
    '',
    'Total: 18 (UNKNOWN: 0, LOW: 8, MEDIUM: 7, HIGH: 3, CRITICAL: 0)',
    ])

    db.note('\U0001f4a1', '127 vulnerabilities \u2192 18 \u2014 an 86% reduction just from using slim images and multi-stage builds.')

    db.h2('5.3 \u2014 Trivy Severity Filtering and Exit Codes')
    db.code_block([
    '# Fail CI if HIGH or CRITICAL vulnerabilities exist',
    'trivy image --severity HIGH,CRITICAL --exit-code 1 cloudbite-secure:v1',
    'echo "Exit code: $?"',
    ])

    db.expected_output([
    'Total: 3 (HIGH: 3, CRITICAL: 0)',
    'Exit code: 1',
    ])

    db.h2('5.4 \u2014 Trivy Output Formats')
    db.code_block([
    '# JSON for programmatic parsing',
    'trivy image -f json -o trivy-results.json cloudbite-secure:v1',
    '',
    '# SARIF for GitHub Security tab',
    'trivy image -f sarif -o trivy.sarif cloudbite-secure:v1',
    '',
    '# Table with only fixable vulnerabilities',
    'trivy image --ignore-unfixed cloudbite-secure:v1',
    ])

    db.expected_output([
    'Total: 5 (showing only vulnerabilities with fixes available)',
    ])

    db.summary_list([
    'Trivy scans OS packages and language dependencies',
    'Secure image has 86% fewer vulnerabilities than insecure',
    '--exit-code 1 fails CI pipelines on threshold violations',
    'SARIF output integrates with GitHub Security tab',
    ])

    # =====================================================================
    # SECTION 6 \u2014 Image Scanning with Grype
    # =====================================================================
    db.h1('Section 6 \u2014 Image Scanning with Grype')

    db.h2('6.1 \u2014 Scan with Grype')
    db.code_block([
    'grype cloudbite-insecure:v1',
    ])

    db.expected_output([
    'NAME              INSTALLED  FIXED-IN  TYPE  VULNERABILITY  SEVERITY',
    'libssl3           3.0.2      3.0.13    deb   CVE-2024-...   Critical',
    'curl              7.81.0     7.88.1    deb   CVE-2023-...   High',
    'python3           3.10.6     3.10.14   deb   CVE-2024-...   Medium',
    '... (120+ results)',
    ])

    db.h2('6.2 \u2014 Compare Grype vs Trivy')
    db.code_block([
    '# Count findings from each scanner',
    'echo "=== Trivy ==="',
    'trivy image -q --severity HIGH,CRITICAL cloudbite-insecure:v1 2>/dev/null | tail -1',
    'echo ""',
    'echo "=== Grype ==="',
    'grype -q cloudbite-insecure:v1 2>/dev/null | grep -c -E "(High|Critical)"',
    ])

    db.expected_output([
    '=== Trivy ===',
    'Total: 28 (HIGH: 22, CRITICAL: 6)',
    '',
    '=== Grype ===',
    '26',
    ])

    db.h2('6.3 \u2014 Grype with SBOM')
    db.code_block([
    '# Generate SBOM with Syft (comes with Grype)',
    'curl -sSfL https://raw.githubusercontent.com/anchore/syft/main/install.sh | sudo sh -s -- -b /usr/local/bin',
    'syft cloudbite-secure:v1 -o spdx-json > sbom.spdx.json',
    '',
    '# Scan the SBOM instead of the image',
    'grype sbom:sbom.spdx.json',
    ])

    db.expected_output([
    'NAME        INSTALLED  FIXED-IN  TYPE    VULNERABILITY  SEVERITY',
    'flask       3.0.0      3.0.1     python  CVE-...        Medium',
    '... (18 results)',
    ])

    db.summary_list([
    'Grype provides a second opinion on image vulnerabilities',
    'Trivy and Grype may find slightly different issues',
    'SBOM-based scanning decouples scanning from image access',
    'Using multiple scanners provides defense-in-depth',
    ])

    # =====================================================================
    # SECTION 7 \u2014 Image Layer Inspection with dive
    # =====================================================================
    db.h1('Section 7 \u2014 Image Layer Inspection with dive')

    db.h2('7.1 \u2014 Inspect Insecure Image')
    db.code_block([
    '# Non-interactive mode for CI',
    'CI=true dive cloudbite-insecure:v1',
    ])

    db.expected_output([
    'Analyzing image...',
    '  efficiency: 87.2%',
    '  wastedBytes: 58324123',
    '  userWastedPercent: 12.8%',
    '',
    'Results:',
    '  FAIL - highestUserWastedPercent: too high (12.8% > 10%)',
    '  PASS - highestWastedBytes: 58MB < 100MB',
    '  PASS - lowestEfficiency: 87.2% > 80%',
    ])

    db.h2('7.2 \u2014 Inspect Secure Image')
    db.code_block([
    'CI=true dive cloudbite-secure:v1',
    ])

    db.expected_output([
    'Analyzing image...',
    '  efficiency: 98.1%',
    '  wastedBytes: 2841234',
    '  userWastedPercent: 1.9%',
    '',
    'Results:',
    '  PASS - highestUserWastedPercent: 1.9% < 10%',
    '  PASS - highestWastedBytes: 2.8MB < 100MB',
    '  PASS - lowestEfficiency: 98.1% > 80%',
    ])

    db.summary_list([
    'dive inspects individual image layers for waste and efficiency',
    'CI mode (CI=true) provides pass/fail for automated pipelines',
    'Secure image: 98% efficient vs insecure: 87% efficient',
    ])

    # =====================================================================
    # SECTION 8 \u2014 Runtime Security (seccomp, AppArmor, read-only)
    # =====================================================================
    db.h1('Section 8 \u2014 Runtime Security Controls')

    db.h2('8.1 \u2014 Read-Only Filesystem')
    db.code_block([
    '# Run with read-only filesystem',
    'docker run --rm --read-only \\',
    '  --tmpfs /tmp:rw,noexec,nosuid \\',
    '  cloudbite-secure:v1 sh -c "touch /etc/test 2>&1 || echo BLOCKED; touch /tmp/test && echo TMP_OK"',
    ])

    db.expected_output([
    'BLOCKED',
    'TMP_OK',
    ])

    db.h2('8.2 \u2014 Drop All Capabilities')
    db.code_block([
    '# Run with no Linux capabilities',
    'docker run --rm --cap-drop=ALL cloudbite-secure:v1 \\',
    '  python3 -c "import os; print(f\'UID: {os.getuid()}, can chown: \', end=\'\'); os.chown(\'/app/app.py\', 0, 0)" 2>&1 || echo "PERMISSION DENIED"',
    ])

    db.expected_output([
    'UID: 1000, can chown: PERMISSION DENIED',
    ])

    db.h2('8.3 \u2014 Custom seccomp Profile')
    db.code_block([
    'cat > ~/container-lab/seccomp-profile.json << \'EOF\'',
    '{',
    '  "defaultAction": "SCMP_ACT_ERRNO",',
    '  "architectures": ["SCMP_ARCH_X86_64"],',
    '  "syscalls": [',
    '    {',
    '      "names": [',
    '        "read", "write", "open", "close", "stat", "fstat",',
    '        "lstat", "poll", "lseek", "mmap", "mprotect", "munmap",',
    '        "brk", "rt_sigaction", "rt_sigprocmask", "ioctl",',
    '        "access", "pipe", "select", "sched_yield", "mremap",',
    '        "clone", "execve", "exit", "wait4", "kill", "uname",',
    '        "fcntl", "flock", "fsync", "fdatasync", "getcwd",',
    '        "chdir", "rename", "mkdir", "rmdir", "link", "unlink",',
    '        "readlink", "chmod", "getuid", "getgid", "geteuid",',
    '        "getegid", "setuid", "setgid", "getpid", "getppid",',
    '        "socket", "connect", "accept", "sendto", "recvfrom",',
    '        "bind", "listen", "getsockname", "getpeername",',
    '        "setsockopt", "getsockopt", "futex", "epoll_create",',
    '        "epoll_ctl", "epoll_wait", "openat", "newfstatat",',
    '        "set_tid_address", "set_robust_list", "getrandom",',
    '        "pread64", "pwrite64", "arch_prctl", "exit_group",',
    '        "clock_gettime", "clock_nanosleep", "nanosleep",',
    '        "sigaltstack", "getdents64", "dup", "dup2", "pipe2",',
    '        "epoll_create1", "eventfd2", "accept4", "madvise",',
    '        "recvmsg", "sendmsg", "writev", "readv", "prlimit64",',
    '        "rseq", "close_range"',
    '      ],',
    '      "action": "SCMP_ACT_ALLOW"',
    '    }',
    '  ]',
    '}',
    'EOF',
    ])

    db.code_block([
    '# Run with custom seccomp profile',
    'docker run --rm \\',
    '  --security-opt seccomp=~/container-lab/seccomp-profile.json \\',
    '  cloudbite-secure:v1 python3 -c "print(\'App running with restricted syscalls\')"',
    ])

    db.expected_output([
    'App running with restricted syscalls',
    ])

    db.h2('8.4 \u2014 AppArmor Profile')
    db.code_block([
    'cat > ~/container-lab/cloudbite-apparmor << \'EOF\'',
    '#include <tunables/global>',
    '',
    'profile cloudbite-container flags=(attach_disconnected,mediate_deleted) {',
    '  #include <abstractions/base>',
    '  #include <abstractions/python>',
    '',
    '  # Allow reading application files',
    '  /app/** r,',
    '  /app/app.py r,',
    '',
    '  # Allow Python execution',
    '  /usr/bin/python3* ix,',
    '  /usr/lib/python3/** r,',
    '',
    '  # Allow network access',
    '  network inet stream,',
    '  network inet dgram,',
    '',
    '  # Deny sensitive file access',
    '  deny /etc/shadow r,',
    '  deny /etc/passwd w,',
    '  deny /proc/*/mem rw,',
    '',
    '  # Deny mount operations',
    '  deny mount,',
    '  deny umount,',
    '}',
    'EOF',
    '',
    '# Load the profile',
    'sudo apparmor_parser -r ~/container-lab/cloudbite-apparmor',
    ])

    db.expected_output([
    '(no output means success)',
    ])

    db.code_block([
    '# Run with AppArmor profile',
    'docker run --rm \\',
    '  --security-opt apparmor=cloudbite-container \\',
    '  cloudbite-secure:v1 python3 -c "print(\'Running with AppArmor protection\')"',
    ])

    db.expected_output([
    'Running with AppArmor protection',
    ])

    db.h2('8.5 \u2014 Full Hardened Run Command')
    db.code_block([
    'docker run -d \\',
    '  --name cloudbite-app \\',
    '  --read-only \\',
    '  --tmpfs /tmp:rw,noexec,nosuid,size=64m \\',
    '  --cap-drop=ALL \\',
    '  --security-opt=no-new-privileges:true \\',
    '  --security-opt seccomp=~/container-lab/seccomp-profile.json \\',
    '  --memory=256m \\',
    '  --cpus=0.5 \\',
    '  --pids-limit=50 \\',
    '  --restart=unless-stopped \\',
    '  -p 5000:5000 \\',
    '  cloudbite-secure:v1',
    '',
    'docker ps --format "table {{.Names}}\t{{.Status}}\t{{.Ports}}"',
    ])

    db.expected_output([
    'NAMES            STATUS         PORTS',
    'cloudbite-app    Up 2 seconds   0.0.0.0:5000->5000/tcp',
    ])

    db.code_block([
    '# Test the hardened container',
    'curl -s http://localhost:5000/health | python3 -m json.tool',
    ])

    db.expected_output([
    '{',
    '    "hostname": "a1b2c3d4e5f6",',
    '    "status": "healthy",',
    '    "uid": 1000,',
    '    "user": "unknown"',
    '}',
    ])

    db.code_block([
    '# Cleanup',
    'docker stop cloudbite-app && docker rm cloudbite-app',
    ])

    db.summary_list([
    '--read-only prevents filesystem tampering',
    '--cap-drop=ALL removes all Linux capabilities',
    '--no-new-privileges prevents privilege escalation via setuid',
    'Custom seccomp profile limits available syscalls',
    'AppArmor profile restricts file and network access',
    'Resource limits (memory, CPU, PIDs) prevent DoS',
    ])

    # =====================================================================
    # SECTION 9 \u2014 Docker Compose Security
    # =====================================================================
    db.h1('Section 9 \u2014 Docker Compose with Security Defaults')

    db.code_block([
    'cat > ~/container-lab/docker-compose.yml << \'EOF\'',
    'version: "3.9"',
    '',
    'services:',
    '  api:',
    '    build:',
    '      context: .',
    '      dockerfile: Dockerfile.secure',
    '    ports:',
    '      - "5000:5000"',
    '    read_only: true',
    '    tmpfs:',
    '      - /tmp:rw,noexec,nosuid,size=64m',
    '    cap_drop:',
    '      - ALL',
    '    security_opt:',
    '      - no-new-privileges:true',
    '    deploy:',
    '      resources:',
    '        limits:',
    '          memory: 256M',
    '          cpus: "0.5"',
    '        reservations:',
    '          memory: 128M',
    '    healthcheck:',
    '      test: ["CMD", "python3", "-c", "import urllib.request; urllib.request.urlopen(\'http://localhost:5000/health\')"]',
    '      interval: 30s',
    '      timeout: 3s',
    '      retries: 3',
    '    restart: unless-stopped',
    'EOF',
    ])

    db.code_block([
    'cd ~/container-lab',
    'docker compose up -d',
    'docker compose ps',
    ])

    db.expected_output([
    'NAME                COMMAND              SERVICE   STATUS    PORTS',
    'container-lab-api-1 python3 app.py       api       running   0.0.0.0:5000->5000/tcp',
    ])

    db.code_block([
    'docker compose down',
    ])

    db.summary_list([
    'Docker Compose applies security controls declaratively',
    'read_only, cap_drop, security_opt, resource limits all set',
    'Health checks enable automated container recovery',
    ])

    # =====================================================================
    # SECTION 10 \u2014 Verification Checklist
    # =====================================================================
    db.h1('Section 10 \u2014 Verification Checklist')
    db.para('Confirm you have completed all tasks in this module:')

    db.add_table(
    ['\u2610', 'Task', 'Evidence'],
    [
    ['\u2610', 'Docker, Trivy, Grype, hadolint, dive installed', 'Version output for each tool'],
    ['\u2610', 'Built insecure container (runs as root, 450MB)', 'docker images output, whoami = root'],
    ['\u2610', 'Linted Dockerfile with hadolint', 'DL3007, DL3008, DL3025 warnings'],
    ['\u2610', 'Built secure multi-stage image (145MB)', 'docker images showing size reduction'],
    ['\u2610', 'Confirmed non-root user (appuser)', 'whoami output in secure container'],
    ['\u2610', 'Scanned with Trivy (127 \u2192 18 vulns)', 'Trivy output for both images'],
    ['\u2610', 'Scanned with Grype', 'Grype output with severity counts'],
    ['\u2610', 'Inspected layers with dive', 'Efficiency scores for both images'],
    ['\u2610', 'Ran container with --read-only', 'Write to /etc blocked, /tmp allowed'],
    ['\u2610', 'Applied --cap-drop=ALL', 'Permission denied on chown'],
    ['\u2610', 'Created custom seccomp profile', 'seccomp-profile.json, container runs'],
    ['\u2610', 'Created AppArmor profile', 'apparmor_parser loaded profile'],
    ['\u2610', 'Full hardened run with all controls', 'curl health check returns UID 1000'],
    ['\u2610', 'Docker Compose with security defaults', 'docker compose ps showing healthy container'],
    ],
    )

    db.h1('Key Takeaways')
    db.bullet('Build-time security: multi-stage builds, .dockerignore, pinned versions, non-root USER')
    db.bullet('Scan-time security: Trivy + Grype for vulnerabilities, hadolint for Dockerfile, dive for layers')
    db.bullet('Run-time security: read-only FS, drop capabilities, seccomp, AppArmor, resource limits')
    db.bullet('Defense-in-depth: apply controls at every stage of the container lifecycle')
    db.bullet('Smaller images = fewer vulnerabilities = smaller attack surface')

    # ── Save ─────────────────────────────────────────────────────────────


    # Save
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    db.save(
        os.path.join(base, 'docx', '6.1_Container-Security-Project.docx'),
        os.path.join(base, 'markdown', '6.1_Container-Security-Project.md'),
    )


if __name__ == '__main__':
    generate()
