"""
Generates Module 6.3 — Container Runtime Protection
Cybersecurity Engineer & Architect Training Protocol
"""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from docx_helper import DocumentBuilder


def generate():
    db = DocumentBuilder()

    db.add_title('Module 5.3 \u2014 Container Runtime Protection')

    db.add_table(
    ['Field', 'Detail'],
    [
    ['Estimated Time', '2 \u2013 2.5 hours'],
    ['Difficulty', 'Advanced'],
    ['Prerequisites', 'Module 5.1 (Containers), Module 5.2 (Kubernetes)'],
    ['Scenario Company', 'CloudBite Analytics \u2014 data analytics SaaS'],
    ['Environment', 'Ubuntu 22.04 VM with Docker + minikube'],
    ['Tools', 'Falco, Cosign, Sigstore, Connaisseur/Kyverno'],
    ],
    )

    db.h1('Scenario')
    db.para(
    'CloudBite Analytics has hardened its containers and Kubernetes cluster '
    '(Modules 5.1\u20135.2). The final layer is runtime protection: detecting '
    'anomalous behavior inside running containers and ensuring only signed, '
    'verified images are deployed. You will deploy Falco for runtime threat '
    'detection and implement image signing with Cosign to establish a '
    'cryptographic chain of trust from build to deploy.'
    )

    db.h1('Learning Objectives')
    db.bullet('Install and configure Falco for container runtime security')
    db.bullet('Write custom Falco rules for organization-specific threats')
    db.bullet('Trigger and detect runtime anomalies (shell spawns, file access, network)')
    db.bullet('Sign container images with Cosign (keyless and key-based)')
    db.bullet('Verify image signatures before deployment')
    db.bullet('Implement admission control for signed-only images with Kyverno')
    db.bullet('Build an end-to-end secure image pipeline: build \u2192 scan \u2192 sign \u2192 deploy')

    # =====================================================================
    # SECTION 1 \u2014 Falco Installation
    # =====================================================================
    db.h1('Section 1 \u2014 Falco Installation & Setup')

    db.h2('1.1 \u2014 Install Falco on the Host')
    db.code_block([
    '# Add Falco repository',
    'curl -fsSL https://falco.org/repo/falcosecurity-packages.asc | \\',
    '  sudo gpg --dearmor -o /usr/share/keyrings/falco-archive-keyring.gpg',
    'echo "deb [signed-by=/usr/share/keyrings/falco-archive-keyring.gpg] https://download.falco.org/packages/deb stable main" | \\',
    '  sudo tee /etc/apt/sources.list.d/falcosecurity.list',
    '',
    'sudo apt-get update',
    'sudo apt-get install -y falco',
    'falco --version',
    ])
    db.expected_output([
    'falco version: 0.38.x',
    'Libs version:  0.17.x',
    'Plugin API:    3.6.x',
    'Driver:',
    '  API version: 7.2.0',
    '  Schema version: 2.0.0',
    '  Default driver: 7.2.0+driver',
    ])

    db.h2('1.2 \u2014 Start Falco')
    db.code_block([
    'sudo systemctl start falco',
    'sudo systemctl status falco | head -5',
    ])
    db.expected_output([
    '\u25cf falco.service - Falco: Container Native Runtime Security',
    '     Loaded: loaded (/lib/systemd/system/falco.service; disabled; vendor preset: enabled)',
    '     Active: active (running) since ...',
    ])

    db.h2('1.3 \u2014 Verify Falco Is Monitoring')
    db.code_block([
    '# Check Falco logs',
    'sudo journalctl -u falco --no-pager -n 10',
    ])
    db.expected_output([
    'Falco initialized with configuration file: /etc/falco/falco.yaml',
    'Loading rules from file: /etc/falco/falco_rules.yaml',
    'Loading rules from file: /etc/falco/falco_rules.local.yaml',
    'Falco engine started. 87 rules loaded.',
    ])

    db.summary_list([
    'Falco installed from official repository',
    'Running as systemd service monitoring kernel syscalls',
    '87 built-in rules loaded for common threat patterns',
    ])

    # =====================================================================
    # SECTION 2 \u2014 Falco Built-in Detection
    # =====================================================================
    db.h1('Section 2 \u2014 Falco Built-in Threat Detection')

    db.h2('2.1 \u2014 Launch a Test Container')
    db.code_block([
    'docker run -d --name falco-test python:3.11-slim sleep 3600',
    ])
    db.expected_output([
    '(container ID hash)',
    ])

    db.h2('2.2 \u2014 Trigger: Shell Spawned in Container')
    db.code_block([
    '# Open a shell inside the running container',
    'docker exec -it falco-test /bin/bash -c "echo shell-test"',
    ])
    db.expected_output([
    'shell-test',
    ])

    db.code_block([
    '# Check Falco alerts',
    'sudo grep "falco-test" /var/log/syslog | tail -5',
    ])
    db.expected_output([
    'Notice A shell was spawned in a container with an attached terminal',
    '  (user=root user_loginuid=-1 container_id=abc123',
    '   container_name=falco-test shell=bash parent=<NA>',
    '   cmdline=bash -c echo shell-test terminal=34816)',
    ])

    db.h2('2.3 \u2014 Trigger: Read Sensitive File')
    db.code_block([
    'docker exec falco-test cat /etc/shadow',
    ])

    db.code_block([
    'sudo grep "sensitive" /var/log/syslog | tail -3',
    ])
    db.expected_output([
    'Warning Sensitive file opened for reading by non-trusted program',
    '  (user=root program=cat command=cat /etc/shadow',
    '   file=/etc/shadow container_id=abc123 container_name=falco-test)',
    ])

    db.h2('2.4 \u2014 Trigger: Write to /etc')
    db.code_block([
    'docker exec falco-test sh -c "echo hacked >> /etc/passwd"',
    ])

    db.code_block([
    'sudo grep "etc" /var/log/syslog | grep falco-test | tail -3',
    ])
    db.expected_output([
    'Error File below /etc opened for writing (user=root command=sh -c echo hacked >> /etc/passwd',
    '  file=/etc/passwd container_id=abc123 container_name=falco-test)',
    ])

    db.h2('2.5 \u2014 Trigger: Unexpected Network Connection')
    db.code_block([
    'docker exec falco-test python3 -c "import urllib.request; urllib.request.urlopen(\'http://example.com\')"',
    ])

    db.code_block([
    'sudo grep "network" /var/log/syslog | grep falco-test | tail -3',
    ])
    db.expected_output([
    'Notice Unexpected outbound connection destination',
    '  (user=root command=python3 connection=X.X.X.X:80',
    '   container_id=abc123 container_name=falco-test)',
    ])

    db.code_block([
    '# Cleanup test container',
    'docker stop falco-test && docker rm falco-test',
    ])

    db.summary_list([
    'Falco detected shell spawn, sensitive file read, /etc write, outbound network',
    'Built-in rules cover common container threats without configuration',
    'Alerts include container name, user, command, and file details',
    ])

    # =====================================================================
    # SECTION 3 \u2014 Custom Falco Rules
    # =====================================================================
    db.h1('Section 3 \u2014 Custom Falco Rules')

    db.h2('3.1 \u2014 CloudBite Custom Rules')
    db.code_block([
    'sudo cat > /etc/falco/falco_rules.local.yaml << \'EOF\'',
    '# CloudBite Analytics custom rules',
    '',
    '- rule: CloudBite - Package Manager in Container',
    '  desc: Detect package manager execution inside a container',
    '  condition: >',
    '    spawned_process and container and',
    '    proc.name in (apt, apt-get, yum, dnf, apk, pip, pip3, npm)',
    '  output: >',
    '    Package manager executed in container',
    '    (user=%user.name command=%proc.cmdline container=%container.name',
    '     image=%container.image.repository)',
    '  priority: WARNING',
    '  tags: [container, software_mgmt, cloudbite]',
    '',
    '- rule: CloudBite - Crypto Mining Binary',
    '  desc: Detect known crypto mining process names',
    '  condition: >',
    '    spawned_process and container and',
    '    proc.name in (xmrig, minerd, cpuminer, ethminer, cgminer)',
    '  output: >',
    '    CRYPTO MINING DETECTED',
    '    (user=%user.name process=%proc.name command=%proc.cmdline',
    '     container=%container.name image=%container.image.repository)',
    '  priority: CRITICAL',
    '  tags: [container, cryptomining, cloudbite]',
    '',
    '- rule: CloudBite - Reverse Shell',
    '  desc: Detect potential reverse shell connections',
    '  condition: >',
    '    spawned_process and container and',
    '    ((proc.name in (bash, sh, dash, zsh) and',
    '      proc.cmdline contains "/dev/tcp") or',
    '     (proc.name = nc and proc.cmdline contains "-e") or',
    '     (proc.name = ncat and proc.cmdline contains "--exec"))',
    '  output: >',
    '    REVERSE SHELL DETECTED',
    '    (user=%user.name command=%proc.cmdline container=%container.name)',
    '  priority: CRITICAL',
    '  tags: [container, reverse_shell, mitre_execution, cloudbite]',
    '',
    '- rule: CloudBite - Kubernetes Service Account Access',
    '  desc: Detect access to K8s service account tokens',
    '  condition: >',
    '    open_read and container and',
    '    fd.name startswith /var/run/secrets/kubernetes.io',
    '  output: >',
    '    K8s service account token accessed',
    '    (user=%user.name command=%proc.cmdline file=%fd.name',
    '     container=%container.name)',
    '  priority: WARNING',
    '  tags: [container, kubernetes, credential_access, cloudbite]',
    'EOF',
    ])

    db.h2('3.2 \u2014 Reload Rules')
    db.code_block([
    'sudo systemctl restart falco',
    'sudo journalctl -u falco --no-pager -n 5',
    ])
    db.expected_output([
    'Loading rules from file: /etc/falco/falco_rules.local.yaml',
    'Falco engine started. 91 rules loaded.',
    ])

    db.h2('3.3 \u2014 Test Custom Rules')
    db.code_block([
    '# Launch test container',
    'docker run -d --name custom-test python:3.11-slim sleep 3600',
    '',
    '# Trigger: package manager',
    'docker exec custom-test pip3 install requests 2>/dev/null',
    ])

    db.code_block([
    'sudo grep "Package manager" /var/log/syslog | tail -3',
    ])
    db.expected_output([
    'Warning Package manager executed in container',
    '  (user=root command=pip3 install requests',
    '   container=custom-test image=python)',
    ])

    db.code_block([
    'docker stop custom-test && docker rm custom-test',
    ])

    db.summary_list([
    'Custom rules in falco_rules.local.yaml extend built-in detection',
    'CloudBite rules detect: package managers, crypto miners, reverse shells, SA token access',
    'Tags enable filtering and MITRE ATT&CK mapping',
    'Priority levels: CRITICAL for active threats, WARNING for suspicious activity',
    ])

    # =====================================================================
    # SECTION 4 \u2014 Falco Output Channels
    # =====================================================================
    db.h1('Section 4 \u2014 Falco Output & Alerting')

    db.h2('4.1 \u2014 Configure JSON Output')
    db.code_block([
    'sudo cat > /etc/falco/falco.yaml.d/cloudbite.yaml << \'EOF\'',
    'json_output: true',
    'json_include_output_property: true',
    'json_include_tags_property: true',
    '',
    'file_output:',
    '  enabled: true',
    '  keep_alive: false',
    '  filename: /var/log/falco/events.json',
    '',
    'stdout_output:',
    '  enabled: false',
    '',
    'syslog_output:',
    '  enabled: true',
    '',
    'http_output:',
    '  enabled: false',
    '  url: "http://localhost:9200/falco/_doc"',
    'EOF',
    '',
    'sudo mkdir -p /var/log/falco',
    'sudo systemctl restart falco',
    ])

    db.h2('4.2 \u2014 Verify JSON Output')
    db.code_block([
    '# Trigger an alert',
    'docker run --rm python:3.11-slim cat /etc/shadow 2>/dev/null',
    'sleep 2',
    '',
    '# Check JSON output',
    'sudo tail -1 /var/log/falco/events.json | python3 -m json.tool',
    ])

    db.expected_output([
    '{',
    '    "output": "Warning Sensitive file opened for reading...",',
    '    "priority": "Warning",',
    '    "rule": "Read sensitive file untrusted",',
    '    "time": "2024-01-15T10:30:45.123456789Z",',
    '    "output_fields": {',
    '        "container.id": "abc123",',
    '        "container.name": "busy_turing",',
    '        "evt.time": "...",',
    '        "proc.cmdline": "cat /etc/shadow",',
    '        "user.name": "root"',
    '    },',
    '    "tags": ["container", "filesystem", "mitre_credential_access"]',
    '}',
    ])

    db.summary_list([
    'JSON output enables log aggregation (ELK, Splunk, etc.)',
    'File output writes to /var/log/falco/events.json',
    'HTTP output can send alerts to SIEM or webhook endpoints',
    'Tags enable filtering and correlation in security dashboards',
    ])

    # =====================================================================
    # SECTION 5 \u2014 Image Signing with Cosign
    # =====================================================================
    db.h1('Section 5 \u2014 Image Signing with Cosign')

    db.h2('5.1 \u2014 Install Cosign')
    db.code_block([
    'curl -sLO https://github.com/sigstore/cosign/releases/latest/download/cosign-linux-amd64',
    'chmod +x cosign-linux-amd64 && sudo mv cosign-linux-amd64 /usr/local/bin/cosign',
    'cosign version',
    ])
    db.expected_output([
    '  ______   ______    _____   _   _____   __   _',
    ' / ___  | / __   |  / ____| | | /  ___|  \\ \\ | |',
    '| |   |_|| |  | |  | (___   | | | |  ___  \\\\\\| |',
    '| |    _ | |  | |   \\___ \\  | | | | |_  |  \\  |',
    '| |___| || |__| |  ____) | | | | |___| | |\\  |',
    ' \\_____/ \\______/ |_____/  |_|  \\_____/  |_| \\_|',
    'cosign v2.3.x',
    ])

    db.h2('5.2 \u2014 Generate Signing Keys')
    db.code_block([
    'mkdir -p ~/image-signing && cd ~/image-signing',
    'cosign generate-key-pair',
    ])
    db.expected_output([
    'Enter password for private key:',
    'Enter password for private key again:',
    'Private key written to cosign.key',
    'Public key written to cosign.pub',
    ])

    db.code_block([
    'ls -la ~/image-signing/',
    ])
    db.expected_output([
    '-rw-------  1 user user  649 Jan 15 10:30 cosign.key',
    '-rw-r--r--  1 user user  178 Jan 15 10:30 cosign.pub',
    ])

    db.h2('5.3 \u2014 Start a Local Registry')
    db.code_block([
    '# Run a local OCI registry for testing',
    'docker run -d -p 5555:5000 --name local-registry registry:2',
    '',
    '# Build and push the secure image from Module 5.1',
    'cd ~/container-lab',
    'docker build -f Dockerfile.secure -t localhost:5555/cloudbite/api:v1 .',
    'docker push localhost:5555/cloudbite/api:v1',
    ])
    db.expected_output([
    'The push refers to repository [localhost:5555/cloudbite/api]',
    'v1: digest: sha256:abc123... size: 1234',
    ])

    db.h2('5.4 \u2014 Sign the Image')
    db.code_block([
    'cd ~/image-signing',
    'cosign sign --key cosign.key localhost:5555/cloudbite/api:v1',
    ])
    db.expected_output([
    'Enter password for private key:',
    'Pushing signature to: localhost:5555/cloudbite/api',
    'Successfully signed localhost:5555/cloudbite/api@sha256:abc123...',
    ])

    db.h2('5.5 \u2014 Verify the Signature')
    db.code_block([
    'cosign verify --key cosign.pub localhost:5555/cloudbite/api:v1',
    ])
    db.expected_output([
    'Verification for localhost:5555/cloudbite/api:v1 --',
    'The following checks were performed on each of these signatures:',
    '  - The cosign claims were validated',
    '  - The signatures were verified against the specified public key',
    '',
    '[{"critical":{"identity":{"docker-reference":"localhost:5555/cloudbite/api"},',
    '  "image":{"docker-manifest-digest":"sha256:abc123..."},',
    '  "type":"cosign container image signature"},',
    '  "optional":null}]',
    ])

    db.h2('5.6 \u2014 Verify an Unsigned Image Fails')
    db.code_block([
    '# Push another image WITHOUT signing',
    'docker tag python:3.11-slim localhost:5555/cloudbite/unsigned:v1',
    'docker push localhost:5555/cloudbite/unsigned:v1',
    '',
    '# Try to verify (should fail)',
    'cosign verify --key cosign.pub localhost:5555/cloudbite/unsigned:v1 2>&1',
    ])
    db.expected_output([
    'Error: no matching signatures:',
    'failed to verify signature',
    ])

    db.summary_list([
    'Cosign generates ed25519 key pairs for image signing',
    'Signatures are stored alongside images in the OCI registry',
    'cosign verify validates the signature against the public key',
    'Unsigned images fail verification \u2014 providing cryptographic assurance',
    ])

    # =====================================================================
    # SECTION 6 \u2014 Admission Control for Signed Images
    # =====================================================================
    db.h1('Section 6 \u2014 Admission Control for Signed Images')

    db.h2('6.1 \u2014 Install Kyverno')
    db.code_block([
    '# Install Kyverno on minikube',
    'kubectl create -f https://github.com/kyverno/kyverno/releases/download/v1.12.0/install.yaml',
    '',
    '# Wait for Kyverno to be ready',
    'kubectl wait --for=condition=ready pod -l app.kubernetes.io/component=admission-controller \\',
    '  -n kyverno --timeout=120s',
    ])
    db.expected_output([
    'namespace/kyverno created',
    'serviceaccount/kyverno-admission-controller created',
    '...',
    'pod/kyverno-admission-controller-xxx condition met',
    ])

    db.h2('6.2 \u2014 Create Image Verification Policy')
    db.code_block([
    'cat > ~/k8s-security-lab/verify-images-policy.yaml << \'EOF\'',
    'apiVersion: kyverno.io/v1',
    'kind: ClusterPolicy',
    'metadata:',
    '  name: verify-image-signatures',
    'spec:',
    '  validationFailureAction: Enforce',
    '  background: false',
    '  rules:',
    '  - name: verify-cosign-signature',
    '    match:',
    '      any:',
    '      - resources:',
    '          kinds:',
    '          - Pod',
    '          namespaces:',
    '          - cloudbite-prod',
    '    verifyImages:',
    '    - imageReferences:',
    '      - "localhost:5555/cloudbite/*"',
    '      attestors:',
    '      - entries:',
    '        - keys:',
    '            publicKeys: |-',
    '              -----BEGIN PUBLIC KEY-----',
    '              <paste contents of cosign.pub here>',
    '              -----END PUBLIC KEY-----',
    'EOF',
    ])

    db.para('Replace the public key placeholder with your actual cosign.pub:')
    db.code_block([
    'export COSIGN_PUB=$(cat ~/image-signing/cosign.pub)',
    'envsubst < ~/k8s-security-lab/verify-images-policy.yaml | kubectl apply -f -',
    ])
    db.expected_output([
    'clusterpolicy.kyverno.io/verify-image-signatures created',
    ])

    db.h2('6.3 \u2014 Test: Deploy Signed Image (Allowed)')
    db.code_block([
    'cat > ~/k8s-security-lab/signed-pod.yaml << \'EOF\'',
    'apiVersion: v1',
    'kind: Pod',
    'metadata:',
    '  name: signed-app',
    '  namespace: cloudbite-prod',
    '  labels:',
    '    app: api',
    '    team: platform',
    'spec:',
    '  securityContext:',
    '    runAsNonRoot: true',
    '    runAsUser: 1000',
    '    seccompProfile:',
    '      type: RuntimeDefault',
    '  containers:',
    '  - name: app',
    '    image: localhost:5555/cloudbite/api:v1',
    '    securityContext:',
    '      allowPrivilegeEscalation: false',
    '      readOnlyRootFilesystem: true',
    '      capabilities:',
    '        drop: ["ALL"]',
    '    resources:',
    '      limits:',
    '        memory: "128Mi"',
    '        cpu: "250m"',
    'EOF',
    'kubectl apply -f ~/k8s-security-lab/signed-pod.yaml',
    ])
    db.expected_output([
    'pod/signed-app created',
    ])

    db.h2('6.4 \u2014 Test: Deploy Unsigned Image (Blocked)')
    db.code_block([
    'cat > ~/k8s-security-lab/unsigned-pod.yaml << \'EOF\'',
    'apiVersion: v1',
    'kind: Pod',
    'metadata:',
    '  name: unsigned-app',
    '  namespace: cloudbite-prod',
    '  labels:',
    '    app: api',
    '    team: platform',
    'spec:',
    '  securityContext:',
    '    runAsNonRoot: true',
    '    runAsUser: 1000',
    '    seccompProfile:',
    '      type: RuntimeDefault',
    '  containers:',
    '  - name: app',
    '    image: localhost:5555/cloudbite/unsigned:v1',
    '    securityContext:',
    '      allowPrivilegeEscalation: false',
    '      readOnlyRootFilesystem: true',
    '      capabilities:',
    '        drop: ["ALL"]',
    '    resources:',
    '      limits:',
    '        memory: "128Mi"',
    '        cpu: "250m"',
    'EOF',
    'kubectl apply -f ~/k8s-security-lab/unsigned-pod.yaml 2>&1',
    ])
    db.expected_output([
    'Error from server: error when creating "unsigned-pod.yaml":',
    'admission webhook "mutate.kyverno.svc-fail" denied the request:',
    'resource Pod/cloudbite-prod/unsigned-app was blocked due to the following policies:',
    '',
    'verify-image-signatures:',
    '  verify-cosign-signature: |',
    '    image verification failed for localhost:5555/cloudbite/unsigned:v1:',
    '    signature not found',
    ])

    db.note('\U0001f6e1\ufe0f', 'Only cryptographically signed images can be deployed to production \u2014 supply chain integrity enforced!')

    db.summary_list([
    'Kyverno enforces image signature verification at admission time',
    'Signed images are allowed; unsigned images are rejected',
    'Policy scoped to production namespace only',
    'Combined with Cosign, creates full build-to-deploy chain of trust',
    ])

    # =====================================================================
    # SECTION 7 \u2014 End-to-End Secure Pipeline
    # =====================================================================
    db.h1('Section 7 \u2014 End-to-End Secure Image Pipeline')

    db.para('Putting it all together: build, scan, sign, deploy.')

    db.h2('7.1 \u2014 Pipeline Script')
    db.code_block([
    'cat > ~/container-lab/secure-pipeline.sh << \'EOF\'',
    '#!/bin/bash',
    'set -euo pipefail',
    '',
    'IMAGE="localhost:5555/cloudbite/api"',
    'TAG="${1:-v2}"',
    'FULL="${IMAGE}:${TAG}"',
    '',
    'echo "=== Step 1: Lint Dockerfile ==="',
    'hadolint Dockerfile.secure',
    'echo "PASS: Dockerfile lint"',
    '',
    'echo ""',
    'echo "=== Step 2: Build Image ==="',
    'docker build -f Dockerfile.secure -t "${FULL}" .',
    'echo "PASS: Image built"',
    '',
    'echo ""',
    'echo "=== Step 3: Scan for Vulnerabilities ==="',
    'trivy image --severity HIGH,CRITICAL --exit-code 1 "${FULL}"',
    'echo "PASS: No HIGH/CRITICAL vulnerabilities"',
    '',
    'echo ""',
    'echo "=== Step 4: Check Image Efficiency ==="',
    'CI=true dive "${FULL}"',
    'echo "PASS: Image efficiency check"',
    '',
    'echo ""',
    'echo "=== Step 5: Push to Registry ==="',
    'docker push "${FULL}"',
    'echo "PASS: Image pushed"',
    '',
    'echo ""',
    'echo "=== Step 6: Sign Image ==="',
    'cosign sign --key ~/image-signing/cosign.key "${FULL}"',
    'echo "PASS: Image signed"',
    '',
    'echo ""',
    'echo "=== Step 7: Verify Signature ==="',
    'cosign verify --key ~/image-signing/cosign.pub "${FULL}"',
    'echo "PASS: Signature verified"',
    '',
    'echo ""',
    'echo "=== PIPELINE COMPLETE ==="',
    'echo "Image ${FULL} is ready for production deployment."',
    'EOF',
    'chmod +x ~/container-lab/secure-pipeline.sh',
    ])

    db.code_block([
    'cd ~/container-lab',
    'bash secure-pipeline.sh v2',
    ])

    db.expected_output([
    '=== Step 1: Lint Dockerfile ===',
    'PASS: Dockerfile lint',
    '',
    '=== Step 2: Build Image ===',
    'Successfully built abc123',
    'PASS: Image built',
    '',
    '=== Step 3: Scan for Vulnerabilities ===',
    'Total: 0 (HIGH: 0, CRITICAL: 0)',
    'PASS: No HIGH/CRITICAL vulnerabilities',
    '',
    '=== Step 4: Check Image Efficiency ===',
    'PASS: Image efficiency check',
    '',
    '=== Step 5: Push to Registry ===',
    'PASS: Image pushed',
    '',
    '=== Step 6: Sign Image ===',
    'PASS: Image signed',
    '',
    '=== Step 7: Verify Signature ===',
    'PASS: Signature verified',
    '',
    '=== PIPELINE COMPLETE ===',
    'Image localhost:5555/cloudbite/api:v2 is ready for production deployment.',
    ])

    db.h2('7.2 \u2014 Pipeline Stages Explained')
    db.add_table(
    ['Stage', 'Tool', 'Gate', 'Purpose'],
    [
    ['Lint', 'hadolint', 'Pass/Fail', 'Catch Dockerfile misconfigurations'],
    ['Build', 'Docker', 'Build succeeds', 'Create container image'],
    ['Scan', 'Trivy', 'No HIGH/CRITICAL', 'Find known vulnerabilities'],
    ['Efficiency', 'dive', 'Score threshold', 'Detect bloat and wasted layers'],
    ['Push', 'Docker', 'Push succeeds', 'Store in registry'],
    ['Sign', 'Cosign', 'Signature created', 'Cryptographic attestation'],
    ['Verify', 'Cosign', 'Signature valid', 'Confirm chain of trust'],
    ],
    )

    db.summary_list([
    '7-stage pipeline: lint \u2192 build \u2192 scan \u2192 efficiency \u2192 push \u2192 sign \u2192 verify',
    'Each stage gates the next: failures stop the pipeline',
    'Only signed, scanned, efficient images reach production',
    'Combined with Kyverno admission control, creates end-to-end security',
    ])

    # =====================================================================
    # SECTION 8 \u2014 Verification
    # =====================================================================
    db.h1('Section 8 \u2014 Verification Checklist')

    db.add_table(
    ['\u2610', 'Task', 'Evidence'],
    [
    ['\u2610', 'Falco installed and running', 'falco --version, systemctl status active'],
    ['\u2610', 'Falco detected shell spawn in container', 'Syslog alert with container name'],
    ['\u2610', 'Falco detected sensitive file read', '/etc/shadow access logged'],
    ['\u2610', 'Falco detected write to /etc', '/etc/passwd write alert'],
    ['\u2610', 'Custom Falco rules loaded (91+ rules)', 'journalctl showing rule count'],
    ['\u2610', 'Custom rule triggered (package manager)', 'pip3 install detected in syslog'],
    ['\u2610', 'Falco JSON output configured', '/var/log/falco/events.json with JSON entries'],
    ['\u2610', 'Cosign key pair generated', 'cosign.key and cosign.pub files'],
    ['\u2610', 'Image signed with Cosign', 'cosign sign success message'],
    ['\u2610', 'Signed image verified', 'cosign verify shows valid signature'],
    ['\u2610', 'Unsigned image fails verification', 'Error: no matching signatures'],
    ['\u2610', 'Kyverno installed and running', 'admission-controller pod ready'],
    ['\u2610', 'Signed image deployed to prod (allowed)', 'pod/signed-app created'],
    ['\u2610', 'Unsigned image blocked by Kyverno', 'admission webhook denied'],
    ['\u2610', 'End-to-end pipeline ran successfully', 'All 7 stages PASS'],
    ],
    )

    db.h1('Key Takeaways')
    db.bullet('Runtime detection (Falco) catches threats that static scanning misses')
    db.bullet('Custom Falco rules detect organization-specific attack patterns')
    db.bullet('Image signing (Cosign) provides cryptographic proof of image provenance')
    db.bullet('Admission control (Kyverno) enforces signed-only deployment in production')
    db.bullet('End-to-end pipeline: lint \u2192 build \u2192 scan \u2192 sign \u2192 verify \u2192 deploy')
    db.bullet('Defense-in-depth: build-time + deploy-time + runtime security')

    # ── Save ─────────────────────────────────────────────────────────────


    # Save
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    db.save(
        os.path.join(base, 'docx', '6.3_Container-Runtime-Protection-Project.docx'),
        os.path.join(base, 'markdown', '6.3_Container-Runtime-Protection-Project.md'),
    )


if __name__ == '__main__':
    generate()
