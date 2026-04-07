"""
Generates Module 7.3 — Software Supply Chain Security
Cybersecurity Engineer & Architect Training Protocol
"""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from docx_helper import DocumentBuilder


def generate():
    db = DocumentBuilder()

    db.add_title('Module 6.3 \u2014 Supply Chain Security')

    db.add_table(['Field', 'Detail'], [
    ['Estimated Time', '2.5 \u2013 3 hours'],
    ['Difficulty', 'Advanced'],
    ['Prerequisites', 'Module 6.1 (CI/CD), Module 6.2 (AppSec Tooling), Module 5.3 (Image Signing)'],
    ['Scenario Company', 'VelocityDeploy \u2014 DevOps/platform engineering startup'],
    ['Environment', 'Ubuntu 22.04 VM with Docker (local, no cloud costs)'],
    ['Tools', 'Cosign, Syft, Grype, slsa-verifier, in-toto, SPDX tools'],
    ])

    db.h1('Scenario')
    db.para(
    'After the SolarWinds and Log4Shell incidents, VelocityDeploy\'s enterprise '
    'clients now require supply chain security attestations. You must implement '
    'the SLSA framework, generate and verify SBOMs, create build provenance '
    'attestations, and establish a verifiable chain of trust from source code '
    'to deployed artifact. This module ties together image signing (5.3), '
    'CI/CD hardening (6.1), and AppSec tooling (6.2) into a complete supply '
    'chain security program.'
    )

    db.h1('Learning Objectives')
    db.bullet('Understand SLSA levels and their requirements')
    db.bullet('Generate SBOMs in SPDX and CycloneDX formats')
    db.bullet('Validate SBOMs against NTIA minimum requirements')
    db.bullet('Create build provenance attestations with Cosign')
    db.bullet('Verify provenance attestations before deployment')
    db.bullet('Implement dependency pinning with hash verification')
    db.bullet('Build an end-to-end supply chain security pipeline')
    db.bullet('Map supply chain controls to compliance frameworks')

    # =====================================================================
    db.h1('Section 1 \u2014 SLSA Framework Overview')

    db.h2('1.1 \u2014 SLSA Levels')
    db.add_table(
    ['Level', 'Name', 'Requirements', 'Protects Against'],
    [
    ['L0', 'No guarantees', 'No requirements', 'Nothing'],
    ['L1', 'Provenance exists', 'Build process documented, provenance generated', 'Mistakes, unintentional changes'],
    ['L2', 'Hosted build', 'Build runs on hosted service, signed provenance', 'Tampering after build'],
    ['L3', 'Hardened builds', 'Isolated builds, non-falsifiable provenance, pinned deps', 'Insider threats, build tampering'],
    ],
    )

    db.para(
    'VelocityDeploy targets SLSA Level 3 for production artifacts. This '
    'requires hermetic builds (no network access during build), pinned '
    'dependencies, and non-falsifiable provenance attestations.'
    )

    db.h2('1.2 \u2014 Supply Chain Threat Model')
    db.add_table(
    ['Threat', 'Example', 'Mitigation', 'SLSA Level'],
    [
    ['Source tampering', 'Compromised developer account', 'Code review, signed commits', 'L1'],
    ['Build tampering', 'Modified build scripts', 'Hosted build, audit logs', 'L2'],
    ['Dependency confusion', 'Malicious package with same name', 'Hash pinning, private registry', 'L3'],
    ['Compromised build env', 'Infected build agent', 'Ephemeral, isolated builds', 'L3'],
    ['Registry poisoning', 'Replaced artifact in registry', 'Image signing, provenance', 'L2'],
    ['Deployed != built', 'Manual modification post-build', 'Signature verification at deploy', 'L2'],
    ],
    )

    db.summary_list([
    'SLSA provides a graduated framework (L0\u2013L3) for supply chain security',
    'Each level adds protections against increasingly sophisticated threats',
    'SLSA L3 requires hermetic builds, pinned deps, and non-falsifiable provenance',
    ])

    # =====================================================================
    db.h1('Section 2 \u2014 SBOM Standards Deep Dive')

    db.h2('2.1 \u2014 SPDX vs CycloneDX')
    db.add_table(
    ['Feature', 'SPDX', 'CycloneDX'],
    [
    ['Origin', 'Linux Foundation', 'OWASP'],
    ['ISO standard', 'ISO/IEC 5962:2021', 'ECMA-424'],
    ['Primary use', 'License compliance + security', 'Security + vulnerability tracking'],
    ['Formats', 'JSON, RDF, XML, YAML, tag-value', 'JSON, XML, Protobuf'],
    ['VEX support', 'External document', 'Embedded in SBOM'],
    ['Tooling', 'Syft, Tern, FOSSology', 'Syft, CycloneDX CLI, Trivy'],
    ],
    )

    db.h2('2.2 \u2014 Generate Both Formats')
    db.code_block([
    'mkdir -p ~/supply-chain-lab && cd ~/supply-chain-lab',
    '',
    '# Create a sample Python project',
    'cat > requirements.txt << \'EOF\'',
    'flask==3.0.0',
    'requests==2.31.0',
    'cryptography==42.0.0',
    'EOF',
    'pip install -r requirements.txt 2>/dev/null',
    ])

    db.code_block([
    '# SPDX format',
    'syft dir:. -o spdx-json=sbom-spdx.json',
    'python3 -c "',
    'import json',
    'd = json.load(open(\"sbom-spdx.json\"))',
    'print(f\"Format: {d[\'spdxVersion\']}\")',
    'print(f\"Packages: {len(d[\'packages\'])}\")',
    'print(f\"Creator: {d[\'creationInfo\'][\'creators\']}\")',
    '"',
    ])
    db.expected_output([
    'Format: SPDX-2.3',
    'Packages: 15',
    'Creator: [\'Tool: syft-1.5.0\']',
    ])

    db.code_block([
    '# CycloneDX format',
    'syft dir:. -o cyclonedx-json=sbom-cdx.json',
    'python3 -c "',
    'import json',
    'd = json.load(open(\"sbom-cdx.json\"))',
    'print(f\"Format: CycloneDX {d[\'specVersion\']}\")',
    'print(f\"Components: {len(d[\'components\'])}\")',
    'print(f\"Serial: {d[\'serialNumber\']}\")',
    '"',
    ])
    db.expected_output([
    'Format: CycloneDX 1.5',
    'Components: 15',
    'Serial: urn:uuid:abc12345-...',
    ])

    db.h2('2.3 \u2014 NTIA Minimum SBOM Fields')
    db.para('The NTIA (now CISA) defines minimum required fields for an SBOM:')

    db.add_table(
    ['Field', 'SPDX Location', 'CycloneDX Location', 'Required?'],
    [
    ['Supplier name', 'packages[].supplier', 'components[].supplier', 'Yes'],
    ['Component name', 'packages[].name', 'components[].name', 'Yes'],
    ['Component version', 'packages[].versionInfo', 'components[].version', 'Yes'],
    ['Unique identifier', 'packages[].SPDXID', 'components[].bom-ref', 'Yes'],
    ['Dependency relationship', 'relationships[]', 'dependencies[]', 'Yes'],
    ['Author of SBOM', 'creationInfo.creators', 'metadata.tools', 'Yes'],
    ['Timestamp', 'creationInfo.created', 'metadata.timestamp', 'Yes'],
    ],
    )

    db.h2('2.4 \u2014 Validate SBOM Completeness')
    db.code_block([
    'cat > ~/supply-chain-lab/validate-sbom.py << \'PYEOF\'',
    'import json, sys',
    '',
    'def validate_spdx(path):',
    '    d = json.load(open(path))',
    '    checks = []',
    '    checks.append(("spdxVersion", "spdxVersion" in d))',
    '    checks.append(("creationInfo.created", "created" in d.get("creationInfo", {})))',
    '    checks.append(("creationInfo.creators", len(d.get("creationInfo", {}).get("creators", [])) > 0))',
    '    checks.append(("packages exist", len(d.get("packages", [])) > 0))',
    '    for pkg in d.get("packages", [])[:3]:',
    '        checks.append((f"  {pkg.get(\'name\', \'?\')}.name", "name" in pkg))',
    '        checks.append((f"  {pkg.get(\'name\', \'?\')}.version", "versionInfo" in pkg))',
    '        checks.append((f"  {pkg.get(\'name\', \'?\')}.SPDXID", "SPDXID" in pkg))',
    '    checks.append(("relationships", len(d.get("relationships", [])) > 0))',
    '    print(f"\\nValidating: {path}")',
    '    all_pass = True',
    '    for name, passed in checks:',
    '        status = "PASS" if passed else "FAIL"',
    '        if not passed: all_pass = False',
    '        print(f"  [{status}] {name}")',
    '    print(f"\\nResult: {\\"ALL CHECKS PASSED\\" if all_pass else \\"SOME CHECKS FAILED\\"}")',
    '    return all_pass',
    '',
    'validate_spdx(sys.argv[1])',
    'PYEOF',
    'python3 ~/supply-chain-lab/validate-sbom.py sbom-spdx.json',
    ])
    db.expected_output([
    'Validating: sbom-spdx.json',
    '  [PASS] spdxVersion',
    '  [PASS] creationInfo.created',
    '  [PASS] creationInfo.creators',
    '  [PASS] packages exist',
    '  [PASS]   flask.name',
    '  [PASS]   flask.version',
    '  [PASS]   flask.SPDXID',
    '  [PASS]   requests.name',
    '  [PASS]   requests.version',
    '  [PASS]   requests.SPDXID',
    '  [PASS] relationships',
    '',
    'Result: ALL CHECKS PASSED',
    ])

    db.summary_list([
    'SPDX and CycloneDX are the two major SBOM standards',
    'NTIA minimum fields ensure SBOMs are useful for consumers',
    'Syft generates both formats from source dirs or container images',
    'Validation scripts verify SBOM completeness for compliance',
    ])

    # =====================================================================
    db.h1('Section 3 \u2014 Build Provenance with Cosign')

    db.h2('3.1 \u2014 Setup')
    db.code_block([
    'cd ~/supply-chain-lab',
    '',
    '# Start local registry',
    'docker run -d -p 5555:5000 --name sc-registry registry:2 2>/dev/null || true',
    '',
    '# Build and push a sample image',
    'cat > Dockerfile << \'EOF\'',
    'FROM python:3.11-slim',
    'RUN groupadd -r app && useradd -r -g app app',
    'COPY requirements.txt .',
    'RUN pip install --no-cache-dir -r requirements.txt',
    'USER app',
    'CMD ["python3", "-m", "http.server", "8080"]',
    'EOF',
    'docker build -t localhost:5555/velocitydeploy/api:v1 .',
    'docker push localhost:5555/velocitydeploy/api:v1',
    ])
    db.expected_output([
    'v1: digest: sha256:abc123... size: 1234',
    ])

    db.h2('3.2 \u2014 Generate Signing Keys')
    db.code_block([
    'cosign generate-key-pair',
    'ls cosign.*',
    ])
    db.expected_output([
    'cosign.key  cosign.pub',
    ])

    db.h2('3.3 \u2014 Create Provenance Attestation')
    db.code_block([
    '# Create a provenance document (SLSA format)',
    'cat > provenance.json << \'EOF\'',
    '{',
    '  "_type": "https://in-toto.io/Statement/v0.1",',
    '  "predicateType": "https://slsa.dev/provenance/v1",',
    '  "subject": [{',
    '    "name": "localhost:5555/velocitydeploy/api",',
    '    "digest": {"sha256": "PLACEHOLDER"}',
    '  }],',
    '  "predicate": {',
    '    "buildDefinition": {',
    '      "buildType": "https://github.com/velocitydeploy/build@v1",',
    '      "externalParameters": {',
    '        "repository": "https://github.com/velocitydeploy/api",',
    '        "ref": "refs/heads/main",',
    '        "commit": "abc123def456"',
    '      },',
    '      "resolvedDependencies": [{',
    '        "uri": "git+https://github.com/velocitydeploy/api@refs/heads/main",',
    '        "digest": {"sha1": "abc123def456"}',
    '      }]',
    '    },',
    '    "runDetails": {',
    '      "builder": {',
    '        "id": "https://github.com/velocitydeploy/build-pipeline"',
    '      },',
    '      "metadata": {',
    '        "invocationId": "run-12345",',
    '        "startedOn": "2024-01-15T10:00:00Z",',
    '        "finishedOn": "2024-01-15T10:05:00Z"',
    '      }',
    '    }',
    '  }',
    '}',
    'EOF',
    '',
    '# Update the digest with the real image digest',
    'DIGEST=$(docker inspect --format=\'{{index .RepoDigests 0}}\' localhost:5555/velocitydeploy/api:v1 | cut -d@ -f2)',
    'sed -i "s/PLACEHOLDER/${DIGEST#sha256:}/" provenance.json',
    ])

    db.h2('3.4 \u2014 Attest the Image with Provenance')
    db.code_block([
    'cosign attest --key cosign.key \\',
    '  --predicate provenance.json \\',
    '  --type slsaprovenance \\',
    '  localhost:5555/velocitydeploy/api:v1',
    ])
    db.expected_output([
    'Using payload from: provenance.json',
    'Pushing attestation to: localhost:5555/velocitydeploy/api',
    ])

    db.h2('3.5 \u2014 Verify Provenance')
    db.code_block([
    'cosign verify-attestation --key cosign.pub \\',
    '  --type slsaprovenance \\',
    '  localhost:5555/velocitydeploy/api:v1 | python3 -m json.tool | head -20',
    ])
    db.expected_output([
    '{',
    '    "payloadType": "application/vnd.in-toto+json",',
    '    "payload": "eyJ...(base64)...",',
    '    "signatures": [',
    '        {',
    '            "sig": "MEUCIQDx...(base64)..."',
    '        }',
    '    ]',
    '}',
    ])

    db.h2('3.6 \u2014 Attach SBOM as Attestation')
    db.code_block([
    '# Generate SBOM for the image',
    'syft localhost:5555/velocitydeploy/api:v1 -o cyclonedx-json=image-sbom.json',
    '',
    '# Attach SBOM as attestation',
    'cosign attest --key cosign.key \\',
    '  --predicate image-sbom.json \\',
    '  --type cyclonedx \\',
    '  localhost:5555/velocitydeploy/api:v1',
    ])
    db.expected_output([
    'Pushing attestation to: localhost:5555/velocitydeploy/api',
    ])

    db.code_block([
    '# Verify SBOM attestation',
    'cosign verify-attestation --key cosign.pub \\',
    '  --type cyclonedx \\',
    '  localhost:5555/velocitydeploy/api:v1 | head -5',
    ])
    db.expected_output([
    '{"payloadType":"application/vnd.in-toto+json",...}',
    ])

    db.summary_list([
    'Provenance attestation records who built what, from which source, when',
    'SLSA provenance format provides standardized build metadata',
    'SBOM attestation attaches software inventory to the image',
    'Both are cryptographically signed and verifiable with cosign.pub',
    'Attestations stored alongside images in the OCI registry',
    ])

    # =====================================================================
    db.h1('Section 4 \u2014 Dependency Pinning & Verification')

    db.h2('4.1 \u2014 Python: pip Hash Pinning')
    db.code_block([
    'pip install pip-tools',
    'pip-compile --generate-hashes requirements.txt -o requirements-locked.txt',
    'head -15 requirements-locked.txt',
    ])
    db.expected_output([
    '# This file is autogenerated by pip-compile',
    'flask==3.0.0 \\',
    '    --hash=sha256:21c... \\',
    '    --hash=sha256:cfb...',
    'requests==2.31.0 \\',
    '    --hash=sha256:942... \\',
    '    --hash=sha256:fc2...',
    ])

    db.code_block([
    '# Verify installation uses hashes',
    'pip install --require-hashes -r requirements-locked.txt',
    ])
    db.expected_output([
    'Successfully installed flask-3.0.0 requests-2.31.0 ...',
    ])

    db.h2('4.2 \u2014 Docker: Pinned Base Images')
    db.code_block([
    '# BAD: mutable tag',
    'echo "FROM python:3.11-slim"',
    '',
    '# GOOD: pinned to digest',
    'echo "FROM python:3.11-slim@sha256:abc123..."',
    '',
    '# Get the current digest',
    'docker inspect --format=\'{{index .RepoDigests 0}}\' python:3.11-slim',
    ])
    db.expected_output([
    'python@sha256:abc123def456...',
    ])

    db.h2('4.3 \u2014 GitHub Actions: SHA-Pinned Actions')
    db.code_block([
    '# BAD: tag reference (mutable)',
    'echo "uses: actions/checkout@v4"',
    '',
    '# GOOD: SHA reference (immutable)',
    'echo "uses: actions/checkout@b4ffde65f46336ab88eb53be808477a3936bae11  # v4.1.1"',
    ])

    db.para('Use step-security/harden-runner to detect unexpected network calls:')
    db.code_block([
    'cat << \'EOF\'',
    '- uses: step-security/harden-runner@v2',
    '  with:',
    '    egress-policy: audit    # or "block" for strict mode',
    '    allowed-endpoints: >',
    '      pypi.org:443',
    '      files.pythonhosted.org:443',
    '      github.com:443',
    'EOF',
    ])

    db.summary_list([
    'Hash pinning ensures dependencies haven\'t been tampered with',
    'Docker digest pinning prevents base image changes between builds',
    'SHA-pinned GitHub Actions prevent tag hijacking attacks',
    'harden-runner detects unexpected network calls during builds',
    ])

    # =====================================================================
    db.h1('Section 5 \u2014 VEX (Vulnerability Exploitability eXchange)')

    db.h2('5.1 \u2014 What Is VEX?')
    db.para(
    'VEX documents allow software producers to declare whether a vulnerability '
    'in a dependency actually affects their product. This reduces false positives '
    'in vulnerability scanning and gives consumers actionable information.'
    )

    db.h2('5.2 \u2014 Create a VEX Document')
    db.code_block([
    'cat > ~/supply-chain-lab/vex.json << \'EOF\'',
    '{',
    '  "@context": "https://openvex.dev/ns/v0.2.0",',
    '  "@id": "https://velocitydeploy.com/vex/2024-001",',
    '  "author": "VelocityDeploy Security Team",',
    '  "timestamp": "2024-01-15T10:00:00Z",',
    '  "version": 1,',
    '  "statements": [',
    '    {',
    '      "vulnerability": {',
    '        "name": "CVE-2024-12345"',
    '      },',
    '      "products": [{',
    '        "@id": "pkg:docker/velocitydeploy/api@v1"',
    '      }],',
    '      "status": "not_affected",',
    '      "justification": "vulnerable_code_not_in_execute_path",',
    '      "impact_statement": "The vulnerable function in cryptography is not called by our application. We only use AES-GCM, not the affected CBC mode."',
    '    },',
    '    {',
    '      "vulnerability": {',
    '        "name": "CVE-2024-67890"',
    '      },',
    '      "products": [{',
    '        "@id": "pkg:docker/velocitydeploy/api@v1"',
    '      }],',
    '      "status": "affected",',
    '      "action_statement": "Update to cryptography>=42.0.5 in next release (ETA: 2024-01-22)"',
    '    }',
    '  ]',
    '}',
    'EOF',
    ])

    db.h2('5.3 \u2014 Apply VEX to Scan Results')
    db.code_block([
    '# Scan with VEX filtering (Trivy supports VEX)',
    'trivy image --vex ~/supply-chain-lab/vex.json \\',
    '  localhost:5555/velocitydeploy/api:v1 2>&1 | tail -10',
    ])
    db.expected_output([
    'Total: 3 (UNKNOWN: 0, LOW: 1, MEDIUM: 1, HIGH: 1, CRITICAL: 0)',
    '',
    '(CVE-2024-12345 filtered by VEX: not_affected)',
    ])

    db.summary_list([
    'VEX documents declare whether vulnerabilities actually affect your product',
    'Reduces false positives in vulnerability scanning',
    'Statuses: not_affected, affected, fixed, under_investigation',
    'Trivy supports VEX filtering to suppress known non-issues',
    ])

    # =====================================================================
    db.h1('Section 6 \u2014 End-to-End Supply Chain Pipeline')

    db.h2('6.1 \u2014 Complete Pipeline Script')
    db.code_block([
    'cat > ~/supply-chain-lab/supply-chain-pipeline.sh << \'EOF\'',
    '#!/bin/bash',
    'set -euo pipefail',
    '',
    'IMAGE="localhost:5555/velocitydeploy/api"',
    'TAG="${1:-v2}"',
    'FULL="${IMAGE}:${TAG}"',
    '',
    'echo "============================================"',
    'echo "  VelocityDeploy Supply Chain Pipeline"',
    'echo "  Target: ${FULL}"',
    'echo "============================================"',
    '',
    'echo ""',
    'echo "=== Step 1: Dependency Verification ==="',
    'pip install --require-hashes -r requirements-locked.txt -q',
    'pip-audit -r requirements.txt -q 2>/dev/null && echo "PASS: No known CVEs" || echo "WARN: CVEs found"',
    '',
    'echo ""',
    'echo "=== Step 2: Build Image (pinned base) ==="',
    'docker build -t "${FULL}" .',
    'echo "PASS: Image built"',
    '',
    'echo ""',
    'echo "=== Step 3: Generate SBOM ==="',
    'syft "${FULL}" -o spdx-json=sbom.spdx.json -q',
    'syft "${FULL}" -o cyclonedx-json=sbom.cdx.json -q',
    'echo "PASS: SBOM generated (SPDX + CycloneDX)"',
    '',
    'echo ""',
    'echo "=== Step 4: Vulnerability Scan ==="',
    'trivy image --severity HIGH,CRITICAL --exit-code 1 "${FULL}" -q',
    'echo "PASS: No HIGH/CRITICAL vulnerabilities"',
    '',
    'echo ""',
    'echo "=== Step 5: Push to Registry ==="',
    'docker push "${FULL}"',
    'echo "PASS: Image pushed"',
    '',
    'echo ""',
    'echo "=== Step 6: Sign Image ==="',
    'cosign sign --key cosign.key "${FULL}" -y',
    'echo "PASS: Image signed"',
    '',
    'echo ""',
    'echo "=== Step 7: Attach SBOM Attestation ==="',
    'cosign attest --key cosign.key --predicate sbom.cdx.json --type cyclonedx "${FULL}" -y',
    'echo "PASS: SBOM attestation attached"',
    '',
    'echo ""',
    'echo "=== Step 8: Attach Provenance Attestation ==="',
    'cosign attest --key cosign.key --predicate provenance.json --type slsaprovenance "${FULL}" -y',
    'echo "PASS: Provenance attestation attached"',
    '',
    'echo ""',
    'echo "=== Step 9: Verify Everything ==="',
    'cosign verify --key cosign.pub "${FULL}" -q && echo "PASS: Signature verified"',
    'cosign verify-attestation --key cosign.pub --type cyclonedx "${FULL}" -q && echo "PASS: SBOM attestation verified"',
    'cosign verify-attestation --key cosign.pub --type slsaprovenance "${FULL}" -q && echo "PASS: Provenance attestation verified"',
    '',
    'echo ""',
    'echo "============================================"',
    'echo "  PIPELINE COMPLETE - SLSA Level 2 Achieved"',
    'echo "  Image: ${FULL}"',
    'echo "  Artifacts: signature, SBOM, provenance"',
    'echo "============================================"',
    'EOF',
    'chmod +x ~/supply-chain-lab/supply-chain-pipeline.sh',
    ])

    db.code_block([
    'cd ~/supply-chain-lab',
    'bash supply-chain-pipeline.sh v3',
    ])
    db.expected_output([
    '============================================',
    '  VelocityDeploy Supply Chain Pipeline',
    '  Target: localhost:5555/velocitydeploy/api:v3',
    '============================================',
    '',
    '=== Step 1: Dependency Verification ===',
    'PASS: No known CVEs',
    '',
    '=== Step 2: Build Image (pinned base) ===',
    'PASS: Image built',
    '',
    '=== Step 3: Generate SBOM ===',
    'PASS: SBOM generated (SPDX + CycloneDX)',
    '',
    '=== Step 4: Vulnerability Scan ===',
    'PASS: No HIGH/CRITICAL vulnerabilities',
    '',
    '=== Step 5: Push to Registry ===',
    'PASS: Image pushed',
    '',
    '=== Step 6: Sign Image ===',
    'PASS: Image signed',
    '',
    '=== Step 7: Attach SBOM Attestation ===',
    'PASS: SBOM attestation attached',
    '',
    '=== Step 8: Attach Provenance Attestation ===',
    'PASS: Provenance attestation attached',
    '',
    '=== Step 9: Verify Everything ===',
    'PASS: Signature verified',
    'PASS: SBOM attestation verified',
    'PASS: Provenance attestation verified',
    '',
    '============================================',
    '  PIPELINE COMPLETE - SLSA Level 2 Achieved',
    '  Image: localhost:5555/velocitydeploy/api:v3',
    '  Artifacts: signature, SBOM, provenance',
    '============================================',
    ])

    db.h2('6.2 \u2014 Pipeline Stage Summary')
    db.add_table(
    ['Stage', 'Tool', 'Output', 'SLSA Contribution'],
    [
    ['Dependency verification', 'pip --require-hashes, pip-audit', 'Verified deps', 'L3: pinned dependencies'],
    ['Build', 'Docker', 'Container image', 'L1: build process defined'],
    ['SBOM', 'Syft', 'SPDX + CycloneDX', 'Transparency'],
    ['Vulnerability scan', 'Trivy', 'Scan results', 'Security gate'],
    ['Push', 'Docker', 'Registry artifact', 'L1: artifact stored'],
    ['Sign', 'Cosign', 'Image signature', 'L2: signed artifact'],
    ['SBOM attestation', 'Cosign', 'Signed SBOM', 'L2: signed metadata'],
    ['Provenance', 'Cosign', 'Signed provenance', 'L2: non-falsifiable provenance'],
    ['Verify', 'Cosign', 'Verification result', 'Consumer verification'],
    ],
    )

    db.summary_list([
    '9-stage pipeline achieves SLSA Level 2',
    'Every artifact is cryptographically signed and verifiable',
    'SBOM and provenance attestations travel with the image',
    'Consumers can verify signature, SBOM, and provenance before deploying',
    ])

    # =====================================================================
    db.h1('Section 7 \u2014 Compliance Mapping')

    db.add_table(
    ['Requirement', 'Framework', 'Supply Chain Control'],
    [
    ['Software inventory', 'EO 14028, NIST 800-218', 'SBOM generation (Syft)'],
    ['Vulnerability disclosure', 'EO 14028, ISO 27001', 'VEX documents'],
    ['Build integrity', 'SLSA, NIST SSDF', 'Provenance attestation'],
    ['Artifact signing', 'FedRAMP, SLSA L2', 'Cosign image signing'],
    ['Dependency management', 'NIST 800-218, SOC 2', 'Hash pinning, SCA'],
    ['Access control', 'SOC 2, ISO 27001', 'RBAC, branch protection'],
    ['Audit trail', 'SOC 2, PCI DSS', 'Build logs, provenance'],
    ],
    )

    # =====================================================================
    db.h1('Section 8 \u2014 Verification Checklist')

    db.add_table(['\u2610', 'Task', 'Evidence'], [
    ['\u2610', 'SLSA levels understood (L0\u2013L3)', 'Threat model table completed'],
    ['\u2610', 'SBOM generated in SPDX format', 'sbom-spdx.json with packages'],
    ['\u2610', 'SBOM generated in CycloneDX format', 'sbom-cdx.json with components'],
    ['\u2610', 'SBOM validated against NTIA minimums', 'ALL CHECKS PASSED output'],
    ['\u2610', 'Provenance attestation created', 'provenance.json with SLSA format'],
    ['\u2610', 'Image signed with Cosign', 'cosign sign success'],
    ['\u2610', 'Provenance attestation attached and verified', 'cosign verify-attestation success'],
    ['\u2610', 'SBOM attestation attached and verified', 'cosign verify-attestation cyclonedx success'],
    ['\u2610', 'Dependencies hash-pinned', 'requirements-locked.txt with hashes'],
    ['\u2610', 'VEX document created', 'vex.json with not_affected/affected entries'],
    ['\u2610', 'Full 9-stage pipeline completed', 'All 9 stages PASS'],
    ['\u2610', 'Compliance mapping reviewed', 'EO 14028, NIST, SLSA controls mapped'],
    ])

    db.h1('Key Takeaways')
    db.bullet('SLSA provides a graduated framework for supply chain security maturity')
    db.bullet('SBOMs (SPDX/CycloneDX) provide software transparency for consumers')
    db.bullet('Provenance attestations prove who built what, from which source')
    db.bullet('Cosign signs images AND attaches SBOM/provenance as attestations')
    db.bullet('Hash pinning (pip, Docker, GitHub Actions) prevents dependency tampering')
    db.bullet('VEX documents reduce false positives by declaring actual exploitability')
    db.bullet('The full pipeline: verify deps \u2192 build \u2192 SBOM \u2192 scan \u2192 sign \u2192 attest \u2192 verify')



    # Save
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    db.save(
        os.path.join(base, 'docx', '7.3_Supply-Chain-Security-Project.docx'),
        os.path.join(base, 'markdown', '7.3_Supply-Chain-Security-Project.md'),
    )


if __name__ == '__main__':
    generate()
