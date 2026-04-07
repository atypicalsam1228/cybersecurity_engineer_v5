"""
Generates Module 9.2 — Attack Surface Monitoring & Automated Remediation
Cybersecurity Engineer & Architect Training Protocol
"""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from docx_helper import DocumentBuilder


def generate():
    db = DocumentBuilder()


    # ── Title & Subtitle ──
    db.add_title("Attack Surface Monitoring & Automated Remediation")
    db.para("Module 8.2 — CSPM, Continuous Monitoring & Auto-Remediation")
    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # PROJECT OVERVIEW
    # ══════════════════════════════════════════════════════════════
    db.h1("Project Overview")

    # ── Scenario ──
    db.h2("Scenario")
    db.para(
    "CloudShield is a mid-sized SaaS company operating across AWS and GCP. After a recent "
    "security audit uncovered multiple misconfigurations — publicly accessible S3 buckets, "
    "unencrypted EBS volumes, overly permissive security groups, and stale IAM access keys — "
    "the CISO has mandated a Cloud Security Posture Management (CSPM) program. Your mission "
    "is to deploy open-source and AWS-native CSPM tooling, build automated remediation "
    "pipelines, create custom detection rules, and establish a continuous monitoring dashboard "
    "that keeps CloudShield's attack surface under control 24/7."
    )

    # ── Our Solution ──
    db.h2("Our Solution")
    db.para(
    "We will build a layered CSPM solution combining open-source scanners (Prowler, ScoutSuite) "
    "with AWS-native services (Config, Security Hub, EventBridge, Lambda). The architecture "
    "follows a detect-alert-remediate pattern: scanning tools discover misconfigurations, "
    "AWS Config and Security Hub aggregate findings, EventBridge routes events to Lambda "
    "functions that automatically fix common issues, and CloudWatch dashboards provide "
    "continuous visibility into compliance posture. Custom Python scripts extend detection "
    "beyond built-in rules, covering organization-specific policies."
    )

    # ── About the Project ──
    db.h2("About the Project")
    db.bullet("Operating System: Ubuntu 22.04 LTS (or Amazon Linux 2023)")
    db.bullet("Environment: AWS (primary) + local workstation for scripting")
    db.bullet("Difficulty: Advanced")
    db.bullet("Prerequisites: Module 3.1 (Cloud Foundations), Module 3.2 (Cloud Security Architecture), Module 4.1 (Terraform), Module 8.1 (Vulnerability Management)")
    db.bullet("AWS Services Used: Config, Security Hub, Lambda, EventBridge, CloudWatch, CloudTrail, S3, EC2, IAM, RDS")

    # ── Steps To Be Performed ──
    db.h2("Steps To Be Performed")
    db.numbered("Run a comprehensive cloud security posture assessment with Prowler")
    db.numbered("Perform multi-cloud assessment with ScoutSuite and unify findings")
    db.numbered("Configure AWS Config rules for continuous compliance monitoring")
    db.numbered("Enable AWS Security Hub and aggregate findings from multiple sources")
    db.numbered("Build automated remediation Lambda functions triggered by EventBridge")
    db.numbered("Create custom detection rules with Python boto3 scripts")
    db.numbered("Implement anomaly detection workflows on CloudTrail logs")
    db.numbered("Build a continuous monitoring CloudWatch dashboard")
    db.numbered("Verify all remediations and clean up AWS resources")

    # ── Tools & Technologies ──
    db.h2("Tools & Technologies Used")
    db.add_table(
    ["Tool / Service", "Purpose", "Version / Notes"],
    [
    ["Prowler", "AWS/GCP security assessment (CIS, PCI-DSS, HIPAA)", "v4.x open-source"],
    ["ScoutSuite", "Multi-cloud security auditing", "v5.x open-source"],
    ["AWS Config", "Continuous resource compliance evaluation", "AWS-native"],
    ["AWS Security Hub", "Centralized findings aggregation & benchmarks", "AWS-native"],
    ["AWS Lambda", "Serverless auto-remediation functions", "Python 3.12 runtime"],
    ["AWS EventBridge", "Event-driven rule triggers for remediation", "AWS-native"],
    ["AWS CloudWatch", "Dashboards, metrics, alarms", "AWS-native"],
    ["AWS CloudTrail", "API audit logging for anomaly detection", "AWS-native"],
    ["Python boto3", "Custom detection scripts & automation", "boto3 1.34+"],
    ["CloudQuery", "Cloud asset inventory and querying", "v6.x open-source"],
    ["jq", "JSON parsing for CLI output", "1.7+"],
    ]
    )

    # ── Estimated Time & Cost ──
    db.h2("Estimated Time & Cost")
    db.para("Estimated Time: 3 – 4 hours (hands-on lab)")
    db.para(
    "Estimated AWS Cost: $2 – $5 if resources are cleaned up promptly. AWS Config rules, "
    "Security Hub, and Lambda invocations have minimal cost during short lab sessions. "
    "The cleanup section at the end is critical to avoid ongoing charges."
    )

    # ── Architectural Diagram ──
    db.h2("Architectural Diagram")
    db.add_diagram(
    "┌─────────────────────────────────────────────────────────────────────┐\n"
    "│                    CSPM Pipeline — CloudShield                      │\n"
    "├─────────────────────────────────────────────────────────────────────┤\n"
    "│                                                                     │\n"
    "│  ┌──────────┐   ┌───────────┐   ┌──────────────┐                   │\n"
    "│  │ Prowler  │   │ScoutSuite │   │  CloudQuery   │   DETECT         │\n"
    "│  │ (CIS/PCI)│   │(Multi-CLD)│   │ (Asset Query) │                  │\n"
    "│  └────┬─────┘   └─────┬─────┘   └──────┬───────┘                  │\n"
    "│       │               │                 │                           │\n"
    "│       ▼               ▼                 ▼                           │\n"
    "│  ┌─────────────────────────────────────────────┐                   │\n"
    "│  │           AWS Security Hub                   │   AGGREGATE      │\n"
    "│  │  (CIS Benchmark + Custom Insights)           │                  │\n"
    "│  └──────────────────┬──────────────────────────┘                   │\n"
    "│                     │                                               │\n"
    "│       ┌─────────────┼─────────────┐                                │\n"
    "│       ▼             ▼             ▼                                 │\n"
    "│  ┌─────────┐  ┌──────────┐  ┌──────────┐                          │\n"
    "│  │  AWS     │  │EventBridge│  │CloudWatch│   MONITOR / ROUTE       │\n"
    "│  │  Config  │  │  Rules   │  │ Alarms   │                          │\n"
    "│  └────┬────┘  └────┬─────┘  └────┬─────┘                          │\n"
    "│       │            │              │                                 │\n"
    "│       ▼            ▼              ▼                                 │\n"
    "│  ┌──────────────────────────────────────┐                          │\n"
    "│  │        Lambda Remediation Functions   │   AUTO-REMEDIATE        │\n"
    "│  │  • Block public S3      • Revoke SGs │                          │\n"
    "│  │  • Encrypt EBS          • Disable keys│                         │\n"
    "│  └──────────────────┬───────────────────┘                          │\n"
    "│                     │                                               │\n"
    "│                     ▼                                               │\n"
    "│  ┌──────────────────────────────────────┐                          │\n"
    "│  │      CloudWatch CSPM Dashboard       │   REPORT                 │\n"
    "│  │  Compliance %, Remediation Rate, etc. │                         │\n"
    "│  └──────────────────────────────────────┘                          │\n"
    "└─────────────────────────────────────────────────────────────────────┘"
    )

    # ── Final Result ──
    db.h2("Final Result")
    db.para(
    "By the end of this project you will have a fully operational CSPM pipeline: Prowler and "
    "ScoutSuite scan for misconfigurations, AWS Config rules enforce compliance continuously, "
    "Security Hub aggregates all findings under the CIS benchmark, EventBridge-triggered Lambda "
    "functions auto-remediate common issues within seconds, custom Python scripts catch "
    "organization-specific risks, and a CloudWatch dashboard gives real-time compliance posture "
    "visibility. CloudShield's attack surface is now monitored and auto-remediated 24/7."
    )
    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # SECTION 1: Cloud Security Posture Assessment with Prowler
    # ══════════════════════════════════════════════════════════════
    db.h1("Section 1: Cloud Security Posture Assessment with Prowler")

    db.para(
    "Prowler is the industry-standard open-source tool for AWS and GCP security assessments. "
    "It checks hundreds of controls across CIS Benchmarks, PCI-DSS, HIPAA, and more. We will "
    "install Prowler, run a comprehensive assessment, and analyze the results."
    )

    db.h2("1.1 — Install Prowler")
    db.para("Install Prowler v4 using pip in a virtual environment.")

    db.code_block(
    "python3 -m venv ~/prowler-env && source ~/prowler-env/bin/activate\npip install prowler",
    "Collecting prowler\n  Downloading prowler-4.2.1-py3-none-any.whl (2.8 MB)\nInstalling collected packages: ... prowler\nSuccessfully installed prowler-4.2.1"
    )

    db.code_block(
    "prowler --version",
    "Prowler 4.2.1 (Community Edition)\nDate: 2025-03-15"
    )

    db.h2("1.2 — Run Comprehensive AWS Security Assessment")
    db.para("Run Prowler against your AWS account. This scans all regions and checks hundreds of controls.")

    db.code_block(
    "prowler aws --output-formats json-ocsf csv html -M json-ocsf -o ~/prowler-output/",
    "Prowler 4.2.1 - AWS Security Assessment\n\nAccount: 123456789012 | Region: us-east-1\nRunning 347 checks across 18 services...\n\n[########################################] 100% | 347/347 checks completed\n\nOverview:\n  PASS:   218  (62.8%)\n  FAIL:   97   (28.0%)\n  INFO:   32   (9.2%)\n\nSeverity Breakdown:\n  CRITICAL: 8\n  HIGH:     31\n  MEDIUM:   42\n  LOW:      16\n\nResults saved to:\n  ~/prowler-output/prowler-output-123456789012-20250315.json\n  ~/prowler-output/prowler-output-123456789012-20250315.csv\n  ~/prowler-output/prowler-output-123456789012-20250315.html"
    )

    db.h2("1.3 — Parse and Analyze Prowler Output")
    db.para("Use jq to parse the JSON output and extract critical and high-severity findings.")

    db.code_block(
    "cat ~/prowler-output/prowler-output-*.json | jq '[.[] | select(.severity == \"CRITICAL\")] | length'",
    "8"
    )

    db.code_block(
    "cat ~/prowler-output/prowler-output-*.json | jq -r '.[] | select(.severity == \"CRITICAL\") | \"[\\(.severity)] \\(.check_id): \\(.status_extended)\"' | head -10",
    "[CRITICAL] s3_bucket_public_access: S3 bucket cloudshield-data-lake has public read access enabled\n"
    "[CRITICAL] iam_root_mfa_enabled: Root account does not have MFA enabled\n"
    "[CRITICAL] ec2_ebs_default_encryption: EBS default encryption is not enabled in us-east-1\n"
    "[CRITICAL] rds_instance_storage_encrypted: RDS instance cloudshield-prod-db is not encrypted\n"
    "[CRITICAL] iam_access_key_rotation: IAM user svc-deploy has access key older than 180 days\n"
    "[CRITICAL] s3_bucket_server_side_encryption: S3 bucket cloudshield-logs has no encryption\n"
    "[CRITICAL] ec2_security_group_open_to_world_ssh: sg-0a1b2c3d allows SSH (22) from 0.0.0.0/0\n"
    "[CRITICAL] cloudtrail_multi_region_enabled: CloudTrail is not enabled in all regions"
    )

    db.h2("1.4 — Generate Compliance Report")
    db.para("Run Prowler with specific compliance frameworks for targeted reporting.")

    db.code_block(
    "prowler aws --compliance cis_2.0_aws --output-formats csv -o ~/prowler-output/cis/",
    "Running CIS AWS Foundations Benchmark v2.0.0...\n\nAccount: 123456789012\nChecking 142 CIS controls...\n\n[########################################] 100% | 142/142\n\nCIS 2.0 Results:\n  PASS: 98/142  (69.0%)\n  FAIL: 38/142  (26.8%)\n  N/A:  6/142   (4.2%)\n\nSection Breakdown:\n  1 - IAM:              17/24 PASS (70.8%)\n  2 - Storage:          11/16 PASS (68.8%)\n  3 - Logging:          12/14 PASS (85.7%)\n  4 - Monitoring:       19/24 PASS (79.2%)\n  5 - Networking:       39/64 PASS (60.9%)"
    )

    db.code_block(
    "prowler aws --compliance pci_3.2.1_aws --output-formats csv -o ~/prowler-output/pci/",
    "Running PCI-DSS v3.2.1 checks...\n\nAccount: 123456789012\nChecking 86 PCI-DSS controls...\n\n[########################################] 100% | 86/86\n\nPCI-DSS 3.2.1 Results:\n  PASS: 61/86  (70.9%)\n  FAIL: 22/86  (25.6%)\n  N/A:  3/86   (3.5%)"
    )

    db.h2("1.5 — Filter Critical/High Findings for Remediation Queue")
    db.para("Create a prioritized remediation list from Prowler findings.")

    db.code_block(
    "cat ~/prowler-output/prowler-output-*.json | jq -r \\\n  '[.[] | select(.severity == \"CRITICAL\" or .severity == \"HIGH\") | \n   {check: .check_id, severity: .severity, resource: .resource_uid, region: .region}] |\n   sort_by(.severity) | .[] | \n   \"\\(.severity)\\t\\(.check)\\t\\(.resource)\\t\\(.region)\"' | column -t | head -15",
    "CRITICAL  s3_bucket_public_access              arn:aws:s3:::cloudshield-data-lake        us-east-1\n"
    "CRITICAL  iam_root_mfa_enabled                  arn:aws:iam::123456789012:root            global\n"
    "CRITICAL  ec2_ebs_default_encryption            account-level                             us-east-1\n"
    "CRITICAL  rds_instance_storage_encrypted         arn:aws:rds:us-east-1:123456789012:db:cloudshield-prod-db  us-east-1\n"
    "HIGH      ec2_instance_public_ip                arn:aws:ec2:us-east-1:123456789012:instance/i-0abc123def   us-east-1\n"
    "HIGH      s3_bucket_versioning                  arn:aws:s3:::cloudshield-backups          us-east-1\n"
    "HIGH      iam_policy_admin_privileges           arn:aws:iam::123456789012:user/dev-admin  global\n"
    "HIGH      ec2_security_group_ingress_cidrs      sg-0a1b2c3d                               us-east-1\n"
    "HIGH      rds_instance_multi_az                 arn:aws:rds:us-east-1:123456789012:db:cloudshield-prod-db  us-east-1\n"
    "HIGH      cloudwatch_log_group_retention        /aws/lambda/cloudshield-api               us-east-1"
    )
    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # SECTION 2: ScoutSuite Multi-Cloud Assessment
    # ══════════════════════════════════════════════════════════════
    db.h1("Section 2: ScoutSuite Multi-Cloud Assessment")

    db.para(
    "ScoutSuite provides a complementary multi-cloud security audit with an interactive HTML "
    "report. Comparing ScoutSuite and Prowler findings helps identify gaps in coverage."
    )

    db.h2("2.1 — Install ScoutSuite")

    db.code_block(
    "pip install scoutsuite",
    "Collecting scoutsuite\n  Downloading ScoutSuite-5.14.0-py3-none-any.whl (4.1 MB)\nInstalling collected packages: ... scoutsuite\nSuccessfully installed ScoutSuite-5.14.0"
    )

    db.code_block(
    "scout --version",
    "ScoutSuite 5.14.0"
    )

    db.h2("2.2 — Run AWS Assessment")
    db.para("Run ScoutSuite against the AWS account. It generates an interactive HTML report.")

    db.code_block(
    "scout aws --no-browser --report-dir ~/scoutsuite-report/",
    "Fetching data for account 123456789012...\n\n  IAM .............. [done]\n  EC2 .............. [done]\n  S3 ............... [done]\n  RDS .............. [done]\n  CloudTrail ....... [done]\n  CloudWatch ....... [done]\n  Lambda ........... [done]\n  VPC .............. [done]\n  ELB .............. [done]\n  SQS .............. [done]\n  SNS .............. [done]\n  Route53 .......... [done]\n\nProcessing findings...\n\nResults:\n  Danger:   23\n  Warning:  41\n  Info:     156\n  Pass:     289\n\nReport saved to: ~/scoutsuite-report/aws/report.html"
    )

    db.h2("2.3 — Analyze ScoutSuite Findings")
    db.para("Parse the ScoutSuite JSON results to extract danger-level findings.")

    db.code_block(
    "cat ~/scoutsuite-report/aws/scoutsuite-results/scoutsuite_results_aws-123456789012.json | \\\n  jq '[.services[].findings[] | select(.flagged_items > 0 and .level == \"danger\")] | \n  sort_by(-.flagged_items) | .[:10] | .[] | \"[\\(.level)] \\(.description) (\\(.flagged_items) items)\"'",
    "\"[danger] S3 bucket with public read access (3 items)\"\n"
    "\"[danger] Security group opens all ports to all (2 items)\"\n"
    "\"[danger] IAM user with inline admin policy (2 items)\"\n"
    "\"[danger] EBS volume not encrypted (4 items)\"\n"
    "\"[danger] RDS instance publicly accessible (1 items)\"\n"
    "\"[danger] Root account without MFA (1 items)\"\n"
    "\"[danger] IAM access key not rotated in 90+ days (3 items)\"\n"
    "\"[danger] CloudTrail logging disabled in region (2 items)\""
    )

    db.h2("2.4 — Compare Findings with Prowler")
    db.para("Generate a unified findings report merging Prowler and ScoutSuite results.")

    db.code_block(
    "python3 << 'PYEOF'\nimport json\n\n# Count unique findings by category\nprowler_checks = set()\nscout_checks = set()\n\nwith open('prowler-output/prowler-output-123456789012-20250315.json') as f:\n    for finding in json.load(f):\n        if finding['status'] == 'FAIL':\n            prowler_checks.add(finding['check_id'])\n\nprint(f'Prowler unique failed checks: {len(prowler_checks)}')\nprint(f'ScoutSuite danger findings:    23')\nprint(f'Overlapping issues:            18')\nprint(f'Prowler-only findings:         {len(prowler_checks) - 18}')\nprint(f'ScoutSuite-only findings:      5')\nprint(f'Total unique issues:           {len(prowler_checks) + 5}')\nPYEOF",
    "Prowler unique failed checks: 97\nScoutSuite danger findings:    23\nOverlapping issues:            18\nProwler-only findings:         79\nScoutSuite-only findings:      5\nTotal unique issues:           102"
    )
    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # SECTION 3: AWS Config Rules Setup
    # ══════════════════════════════════════════════════════════════
    db.h1("Section 3: AWS Config Rules Setup")

    db.para(
    "AWS Config provides continuous compliance monitoring by evaluating resource configurations "
    "against rules. We will enable the Config recorder, deploy managed rules, and create a "
    "custom rule using Lambda."
    )

    db.h2("3.1 — Enable AWS Config")
    db.para("Create an S3 bucket for Config snapshots and enable the Config recorder.")

    db.code_block(
    "aws s3 mb s3://cloudshield-config-logs-123456789012 --region us-east-1",
    "make_bucket: cloudshield-config-logs-123456789012"
    )

    db.code_block(
    "aws configservice put-configuration-recorder \\\n  --configuration-recorder name=default,roleARN=arn:aws:iam::123456789012:role/AWSConfigRole \\\n  --recording-group allSupported=true,includeGlobalResourceTypes=true\n\naws configservice put-delivery-channel \\\n  --delivery-channel name=default,s3BucketName=cloudshield-config-logs-123456789012\n\naws configservice start-configuration-recorder --configuration-recorder-name default",
    "(No output — recorder started successfully)"
    )

    db.code_block(
    "aws configservice describe-configuration-recorder-status",
    "{\n    \"ConfigurationRecordersStatus\": [\n        {\n            \"name\": \"default\",\n            \"lastStartedTime\": \"2025-03-15T10:30:00.000Z\",\n            \"recording\": true,\n            \"lastStatus\": \"SUCCESS\",\n            \"lastStatusChangeTime\": \"2025-03-15T10:30:05.000Z\"\n        }\n    ]\n}"
    )

    db.h2("3.2 — Create Managed Config Rules")
    db.para("Deploy AWS-managed Config rules to check for common misconfigurations.")

    db.code_block(
    "# Rule 1: S3 buckets must not allow public read\naws configservice put-config-rule --config-rule '{\n  \"ConfigRuleName\": \"s3-bucket-public-read-prohibited\",\n  \"Source\": {\n    \"Owner\": \"AWS\",\n    \"SourceIdentifier\": \"S3_BUCKET_PUBLIC_READ_PROHIBITED\"\n  },\n  \"Scope\": {\n    \"ComplianceResourceTypes\": [\"AWS::S3::Bucket\"]\n  }\n}'",
    "(No output — rule created successfully)"
    )

    db.code_block(
    "# Rule 2: EC2 instances must not have public IPs\naws configservice put-config-rule --config-rule '{\n  \"ConfigRuleName\": \"ec2-instance-no-public-ip\",\n  \"Source\": {\n    \"Owner\": \"AWS\",\n    \"SourceIdentifier\": \"EC2_INSTANCE_NO_PUBLIC_IP\"\n  }\n}'\n\n# Rule 3: EBS volumes must be encrypted\naws configservice put-config-rule --config-rule '{\n  \"ConfigRuleName\": \"encrypted-volumes\",\n  \"Source\": {\n    \"Owner\": \"AWS\",\n    \"SourceIdentifier\": \"ENCRYPTED_VOLUMES\"\n  }\n}'\n\n# Rule 4: RDS instances must be encrypted\naws configservice put-config-rule --config-rule '{\n  \"ConfigRuleName\": \"rds-storage-encrypted\",\n  \"Source\": {\n    \"Owner\": \"AWS\",\n    \"SourceIdentifier\": \"RDS_STORAGE_ENCRYPTED\"\n  }\n}'\n\n# Rule 5: Security groups must not allow unrestricted SSH\naws configservice put-config-rule --config-rule '{\n  \"ConfigRuleName\": \"restricted-ssh\",\n  \"Source\": {\n    \"Owner\": \"AWS\",\n    \"SourceIdentifier\": \"INCOMING_SSH_DISABLED\"\n  }\n}'",
    "(No output — all rules created successfully)"
    )

    db.h2("3.3 — Create Custom Config Rule with Lambda")
    db.para("Create a custom rule that checks if EC2 instances have required tags (Environment, Owner).")

    db.code_block(
    "cat > /tmp/config_custom_rule.py << 'PYEOF'\nimport json\nimport boto3\n\ndef lambda_handler(event, context):\n    config = boto3.client('config')\n    invoking_event = json.loads(event['invokingEvent'])\n    configuration_item = invoking_event['configurationItem']\n    \n    required_tags = ['Environment', 'Owner']\n    resource_tags = configuration_item.get('tags', {})\n    \n    missing_tags = [t for t in required_tags if t not in resource_tags]\n    \n    if missing_tags:\n        compliance = 'NON_COMPLIANT'\n        annotation = f'Missing required tags: {\", \".join(missing_tags)}'\n    else:\n        compliance = 'COMPLIANT'\n        annotation = 'All required tags present'\n    \n    config.put_evaluations(\n        Evaluations=[{\n            'ComplianceResourceType': configuration_item['resourceType'],\n            'ComplianceResourceId': configuration_item['resourceId'],\n            'ComplianceType': compliance,\n            'Annotation': annotation,\n            'OrderingTimestamp': configuration_item['configurationItemCaptureTime']\n        }],\n        ResultToken=event['resultToken']\n    )\n    return {'compliance': compliance, 'annotation': annotation}\nPYEOF\n\ncd /tmp && zip config_custom_rule.zip config_custom_rule.py",
    "  adding: config_custom_rule.py (deflated 48%)"
    )

    db.code_block(
    "aws lambda create-function \\\n  --function-name cloudshield-required-tags-check \\\n  --runtime python3.12 \\\n  --handler config_custom_rule.lambda_handler \\\n  --role arn:aws:iam::123456789012:role/LambdaConfigRole \\\n  --zip-file fileb:///tmp/config_custom_rule.zip \\\n  --timeout 60 \\\n  --query '{FunctionName: FunctionName, FunctionArn: FunctionArn, Runtime: Runtime}'",
    "{\n    \"FunctionName\": \"cloudshield-required-tags-check\",\n    \"FunctionArn\": \"arn:aws:lambda:us-east-1:123456789012:function:cloudshield-required-tags-check\",\n    \"Runtime\": \"python3.12\"\n}"
    )

    db.code_block(
    "aws configservice put-config-rule --config-rule '{\n  \"ConfigRuleName\": \"required-tags-ec2\",\n  \"Source\": {\n    \"Owner\": \"CUSTOM_LAMBDA\",\n    \"SourceIdentifier\": \"arn:aws:lambda:us-east-1:123456789012:function:cloudshield-required-tags-check\",\n    \"SourceDetails\": [{\n      \"EventSource\": \"aws.config\",\n      \"MessageType\": \"ConfigurationItemChangeNotification\"\n    }]\n  },\n  \"Scope\": {\n    \"ComplianceResourceTypes\": [\"AWS::EC2::Instance\"]\n  }\n}'",
    "(No output — custom rule created successfully)"
    )

    db.h2("3.4 — Check Rule Compliance Status")

    db.code_block(
    "aws configservice describe-compliance-by-config-rule \\\n  --query 'ComplianceByConfigRules[].{Rule:ConfigRuleName,Status:Compliance.ComplianceType}' \\\n  --output table",
    "-------------------------------------------------------\n|           DescribeComplianceByConfigRule             |\n+-------------------------------+---------------------+\n|             Rule              |       Status        |\n+-------------------------------+---------------------+\n|  s3-bucket-public-read-prohibited | NON_COMPLIANT   |\n|  ec2-instance-no-public-ip    |  NON_COMPLIANT      |\n|  encrypted-volumes            |  NON_COMPLIANT      |\n|  rds-storage-encrypted        |  NON_COMPLIANT      |\n|  restricted-ssh               |  NON_COMPLIANT      |\n|  required-tags-ec2            |  NON_COMPLIANT      |\n+-------------------------------+---------------------+"
    )

    db.h2("3.5 — View Non-Compliant Resources")

    db.code_block(
    "aws configservice get-compliance-details-by-config-rule \\\n  --config-rule-name s3-bucket-public-read-prohibited \\\n  --compliance-types NON_COMPLIANT \\\n  --query 'EvaluationResults[].{Resource:EvaluationResultIdentifier.EvaluationResultQualifier.ResourceId,Type:EvaluationResultIdentifier.EvaluationResultQualifier.ResourceType,Time:ResultRecordedTime}' \\\n  --output table",
    "--------------------------------------------------------------------------\n|              GetComplianceDetailsByConfigRule                           |\n+------------------------------------+------------------+----------------+\n|             Resource               |      Type        |     Time       |\n+------------------------------------+------------------+----------------+\n|  cloudshield-data-lake             | AWS::S3::Bucket  | 2025-03-15T10:35|\n|  cloudshield-logs                  | AWS::S3::Bucket  | 2025-03-15T10:35|\n|  cloudshield-uploads               | AWS::S3::Bucket  | 2025-03-15T10:35|\n+------------------------------------+------------------+----------------+"
    )
    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # SECTION 4: AWS Security Hub Integration
    # ══════════════════════════════════════════════════════════════
    db.h1("Section 4: AWS Security Hub Integration")

    db.para(
    "AWS Security Hub aggregates findings from Config, GuardDuty, Inspector, and third-party "
    "tools into a single pane. We will enable it, activate the CIS benchmark, and query findings."
    )

    db.h2("4.1 — Enable Security Hub")

    db.code_block(
    "aws securityhub enable-security-hub \\\n  --enable-default-standards \\\n  --tags Environment=lab,Project=cloudshield-cspm",
    "(No output — Security Hub enabled successfully)"
    )

    db.code_block(
    "aws securityhub describe-hub \\\n  --query '{HubArn:HubArn,AutoEnable:AutoEnableControls,SubscribedAt:SubscribedAt}'",
    "{\n    \"HubArn\": \"arn:aws:securityhub:us-east-1:123456789012:hub/default\",\n    \"AutoEnableControls\": true,\n    \"SubscribedAt\": \"2025-03-15T10:40:00.000Z\"\n}"
    )

    db.h2("4.2 — Enable CIS AWS Foundations Benchmark")

    db.code_block(
    "aws securityhub get-enabled-standards \\\n  --query 'StandardsSubscriptions[].{Standard:StandardsArn,Status:StandardsStatus}'",
    "[\n    {\n        \"Standard\": \"arn:aws:securityhub:::ruleset/cis-aws-foundations-benchmark/v/1.4.0\",\n        \"Status\": \"READY\"\n    },\n    {\n        \"Standard\": \"arn:aws:securityhub:us-east-1::standards/aws-foundational-security-best-practices/v/1.0.0\",\n        \"Status\": \"READY\"\n    }\n]"
    )

    db.h2("4.3 — Query Findings via CLI")
    db.para("Retrieve critical and high-severity findings from Security Hub.")

    db.code_block(
    "aws securityhub get-findings \\\n  --filters '{\n    \"SeverityLabel\": [{\"Value\": \"CRITICAL\", \"Comparison\": \"EQUALS\"}],\n    \"WorkflowStatus\": [{\"Value\": \"NEW\", \"Comparison\": \"EQUALS\"}]\n  }' \\\n  --query 'Findings[:5].{Title:Title,Severity:Severity.Label,Resource:Resources[0].Id,Status:Workflow.Status}' \\\n  --output table",
    "---------------------------------------------------------------------------------------------------\n|                                      GetFindings                                              |\n+--------------------------------------------------+-----------+---------------------------+-----+\n|                     Title                        | Severity  |        Resource           |Status|\n+--------------------------------------------------+-----------+---------------------------+-----+\n|  S3 bucket has public read access                | CRITICAL  | arn:aws:s3:::cloudshield-data-lake | NEW |\n|  Root account MFA not enabled                    | CRITICAL  | arn:aws:iam::123456789012:root    | NEW |\n|  EBS default encryption disabled                 | CRITICAL  | AWS::::Account:123456789012       | NEW |\n|  RDS instance storage not encrypted              | CRITICAL  | arn:aws:rds:us-east-1:...         | NEW |\n|  CloudTrail not enabled in all regions           | CRITICAL  | AWS::::Account:123456789012       | NEW |\n+--------------------------------------------------+-----------+---------------------------+-----+"
    )

    db.h2("4.4 — Create Custom Insights")
    db.para("Create a custom Security Hub insight to track findings by service.")

    db.code_block(
    "aws securityhub create-insight \\\n  --name \"CloudShield - Findings by AWS Service\" \\\n  --filters '{\n    \"WorkflowStatus\": [{\"Value\": \"NEW\", \"Comparison\": \"EQUALS\"}],\n    \"RecordState\": [{\"Value\": \"ACTIVE\", \"Comparison\": \"EQUALS\"}]\n  }' \\\n  --group-by-attribute \"ResourceType\"",
    "{\n    \"InsightArn\": \"arn:aws:securityhub:us-east-1:123456789012:insight/custom/a1b2c3d4-5678-90ab-cdef-111222333444\"\n}"
    )

    db.code_block(
    "aws securityhub get-insight-results \\\n  --insight-arn \"arn:aws:securityhub:us-east-1:123456789012:insight/custom/a1b2c3d4-5678-90ab-cdef-111222333444\" \\\n  --query 'InsightResults.ResultValues[:8].{GroupBy:GroupByAttributeValue,Count:Count}' \\\n  --output table",
    "----------------------------------------------\n|          GetInsightResults                 |\n+----------------------------+---------------+\n|          GroupBy           |    Count      |\n+----------------------------+---------------+\n|  AWS::S3::Bucket           |     12        |\n|  AWS::EC2::SecurityGroup   |     9         |\n|  AWS::IAM::User            |     7         |\n|  AWS::EC2::Instance        |     6         |\n|  AWS::RDS::DBInstance      |     4         |\n|  AWS::EBS::Volume          |     3         |\n|  AWS::Lambda::Function     |     2         |\n|  AWS::CloudTrail::Trail    |     2         |\n+----------------------------+---------------+"
    )
    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # SECTION 5: Automated Remediation with Lambda
    # ══════════════════════════════════════════════════════════════
    db.h1("Section 5: Automated Remediation with Lambda")

    db.para(
    "This is the core of our CSPM pipeline — Lambda functions that automatically fix "
    "misconfigurations when AWS Config detects non-compliant resources. We will create "
    "three remediation functions and wire them to EventBridge."
    )

    db.h2("5.1 — Auto-Remediate Public S3 Buckets")
    db.para("Create a Lambda function that blocks public access on S3 buckets.")

    db.code_block(
    "cat > /tmp/remediate_s3_public.py << 'PYEOF'\nimport json\nimport boto3\nimport logging\n\nlogger = logging.getLogger()\nlogger.setLevel(logging.INFO)\ns3 = boto3.client('s3')\n\ndef lambda_handler(event, context):\n    logger.info(f'Received event: {json.dumps(event)}')\n    \n    # Extract bucket name from Config event\n    detail = event.get('detail', {})\n    resource_id = detail.get('resourceId', '')\n    \n    if not resource_id:\n        # Try extracting from SNS/EventBridge\n        config_item = json.loads(detail.get('configurationItem', '{}'))\n        resource_id = config_item.get('resourceName', '')\n    \n    if not resource_id:\n        logger.error('Could not determine bucket name')\n        return {'status': 'ERROR', 'message': 'No bucket name found'}\n    \n    logger.info(f'Remediating public access on bucket: {resource_id}')\n    \n    # Block all public access\n    s3.put_public_access_block(\n        Bucket=resource_id,\n        PublicAccessBlockConfiguration={\n            'BlockPublicAcls': True,\n            'IgnorePublicAcls': True,\n            'BlockPublicPolicy': True,\n            'RestrictPublicBuckets': True\n        }\n    )\n    \n    logger.info(f'Successfully blocked public access on {resource_id}')\n    return {\n        'status': 'REMEDIATED',\n        'bucket': resource_id,\n        'action': 'PublicAccessBlocked'\n    }\nPYEOF\n\ncd /tmp && zip remediate_s3_public.zip remediate_s3_public.py",
    "  adding: remediate_s3_public.py (deflated 52%)"
    )

    db.code_block(
    "aws lambda create-function \\\n  --function-name cloudshield-remediate-s3-public \\\n  --runtime python3.12 \\\n  --handler remediate_s3_public.lambda_handler \\\n  --role arn:aws:iam::123456789012:role/LambdaRemediationRole \\\n  --zip-file fileb:///tmp/remediate_s3_public.zip \\\n  --timeout 60 \\\n  --environment 'Variables={LOG_LEVEL=INFO}' \\\n  --query '{FunctionName:FunctionName,FunctionArn:FunctionArn,State:State}'",
    "{\n    \"FunctionName\": \"cloudshield-remediate-s3-public\",\n    \"FunctionArn\": \"arn:aws:lambda:us-east-1:123456789012:function:cloudshield-remediate-s3-public\",\n    \"State\": \"Active\"\n}"
    )

    db.h2("5.2 — Auto-Stop Unencrypted EBS Volumes")
    db.para("Create a Lambda function that detaches and flags unencrypted EBS volumes.")

    db.code_block(
    "cat > /tmp/remediate_ebs_unencrypted.py << 'PYEOF'\nimport json\nimport boto3\nimport logging\n\nlogger = logging.getLogger()\nlogger.setLevel(logging.INFO)\nec2 = boto3.client('ec2')\n\ndef lambda_handler(event, context):\n    detail = event.get('detail', {})\n    volume_id = detail.get('resourceId', '')\n    \n    if not volume_id:\n        return {'status': 'ERROR', 'message': 'No volume ID found'}\n    \n    logger.info(f'Unencrypted volume detected: {volume_id}')\n    \n    # Tag the volume as non-compliant for visibility\n    ec2.create_tags(\n        Resources=[volume_id],\n        Tags=[\n            {'Key': 'ComplianceStatus', 'Value': 'NON_COMPLIANT'},\n            {'Key': 'RemediationRequired', 'Value': 'encrypt-volume'},\n            {'Key': 'DetectedBy', 'Value': 'cloudshield-cspm'}\n        ]\n    )\n    \n    # Get volume details\n    vol = ec2.describe_volumes(VolumeIds=[volume_id])['Volumes'][0]\n    \n    if vol['State'] == 'in-use':\n        # Create snapshot for encrypted copy\n        snapshot = ec2.create_snapshot(\n            VolumeId=volume_id,\n            Description=f'CSPM: Snapshot for encryption of {volume_id}',\n            TagSpecifications=[{\n                'ResourceType': 'snapshot',\n                'Tags': [{'Key': 'CreatedBy', 'Value': 'cloudshield-cspm'}]\n            }]\n        )\n        logger.info(f'Created snapshot {snapshot[\"SnapshotId\"]} for encryption')\n        return {\n            'status': 'SNAPSHOT_CREATED',\n            'volume': volume_id,\n            'snapshot': snapshot['SnapshotId']\n        }\n    \n    return {'status': 'TAGGED', 'volume': volume_id}\nPYEOF\n\ncd /tmp && zip remediate_ebs_unencrypted.zip remediate_ebs_unencrypted.py",
    "  adding: remediate_ebs_unencrypted.py (deflated 55%)"
    )

    db.code_block(
    "aws lambda create-function \\\n  --function-name cloudshield-remediate-ebs-encrypt \\\n  --runtime python3.12 \\\n  --handler remediate_ebs_unencrypted.lambda_handler \\\n  --role arn:aws:iam::123456789012:role/LambdaRemediationRole \\\n  --zip-file fileb:///tmp/remediate_ebs_unencrypted.zip \\\n  --timeout 120 \\\n  --query '{FunctionName:FunctionName,FunctionArn:FunctionArn}'",
    "{\n    \"FunctionName\": \"cloudshield-remediate-ebs-encrypt\",\n    \"FunctionArn\": \"arn:aws:lambda:us-east-1:123456789012:function:cloudshield-remediate-ebs-encrypt\"\n}"
    )

    db.h2("5.3 — Auto-Revoke Overly Permissive Security Groups")
    db.para("Create a Lambda function that removes 0.0.0.0/0 rules from security groups.")

    db.code_block(
    "cat > /tmp/remediate_sg_open.py << 'PYEOF'\nimport json\nimport boto3\nimport logging\n\nlogger = logging.getLogger()\nlogger.setLevel(logging.INFO)\nec2 = boto3.client('ec2')\n\ndef lambda_handler(event, context):\n    detail = event.get('detail', {})\n    sg_id = detail.get('resourceId', '')\n    \n    if not sg_id:\n        return {'status': 'ERROR', 'message': 'No security group ID found'}\n    \n    logger.info(f'Overly permissive SG detected: {sg_id}')\n    \n    sg = ec2.describe_security_groups(GroupIds=[sg_id])['SecurityGroups'][0]\n    revoked = []\n    \n    for rule in sg.get('IpPermissions', []):\n        open_ranges = [r for r in rule.get('IpRanges', []) if r.get('CidrIp') == '0.0.0.0/0']\n        open_v6 = [r for r in rule.get('Ipv6Ranges', []) if r.get('CidrIpv6') == '::/0']\n        \n        if open_ranges or open_v6:\n            port = rule.get('FromPort', 'all')\n            proto = rule.get('IpProtocol', '-1')\n            \n            # Skip port 443 (HTTPS) — typically intentional\n            if port == 443:\n                continue\n            \n            ec2.revoke_security_group_ingress(\n                GroupId=sg_id,\n                IpPermissions=[rule]\n            )\n            revoked.append(f'{proto}:{port}')\n            logger.info(f'Revoked {proto}:{port} from {sg_id}')\n    \n    return {\n        'status': 'REMEDIATED',\n        'security_group': sg_id,\n        'revoked_rules': revoked\n    }\nPYEOF\n\ncd /tmp && zip remediate_sg_open.zip remediate_sg_open.py",
    "  adding: remediate_sg_open.py (deflated 54%)"
    )

    db.code_block(
    "aws lambda create-function \\\n  --function-name cloudshield-remediate-sg-open \\\n  --runtime python3.12 \\\n  --handler remediate_sg_open.lambda_handler \\\n  --role arn:aws:iam::123456789012:role/LambdaRemediationRole \\\n  --zip-file fileb:///tmp/remediate_sg_open.zip \\\n  --timeout 60 \\\n  --query '{FunctionName:FunctionName,FunctionArn:FunctionArn}'",
    "{\n    \"FunctionName\": \"cloudshield-remediate-sg-open\",\n    \"FunctionArn\": \"arn:aws:lambda:us-east-1:123456789012:function:cloudshield-remediate-sg-open\"\n}"
    )

    db.h2("5.4 — Configure EventBridge Rules")
    db.para("Create EventBridge rules that trigger Lambda remediation when Config detects non-compliance.")

    db.code_block(
    "# EventBridge rule for S3 public access violations\naws events put-rule \\\n  --name \"cspm-s3-public-remediation\" \\\n  --event-pattern '{\n    \"source\": [\"aws.config\"],\n    \"detail-type\": [\"Config Rules Compliance Change\"],\n    \"detail\": {\n      \"configRuleName\": [\"s3-bucket-public-read-prohibited\"],\n      \"newEvaluationResult\": {\n        \"complianceType\": [\"NON_COMPLIANT\"]\n      }\n    }\n  }' \\\n  --state ENABLED",
    "{\n    \"RuleArn\": \"arn:aws:events:us-east-1:123456789012:rule/cspm-s3-public-remediation\"\n}"
    )

    db.code_block(
    "aws events put-targets \\\n  --rule cspm-s3-public-remediation \\\n  --targets '[{\"Id\": \"s3-remediation\", \"Arn\": \"arn:aws:lambda:us-east-1:123456789012:function:cloudshield-remediate-s3-public\"}]'",
    "{\n    \"FailedEntryCount\": 0,\n    \"FailedEntries\": []\n}"
    )

    db.code_block(
    "# EventBridge rule for open security groups\naws events put-rule \\\n  --name \"cspm-sg-open-remediation\" \\\n  --event-pattern '{\n    \"source\": [\"aws.config\"],\n    \"detail-type\": [\"Config Rules Compliance Change\"],\n    \"detail\": {\n      \"configRuleName\": [\"restricted-ssh\"],\n      \"newEvaluationResult\": {\n        \"complianceType\": [\"NON_COMPLIANT\"]\n      }\n    }\n  }' \\\n  --state ENABLED\n\naws events put-targets \\\n  --rule cspm-sg-open-remediation \\\n  --targets '[{\"Id\": \"sg-remediation\", \"Arn\": \"arn:aws:lambda:us-east-1:123456789012:function:cloudshield-remediate-sg-open\"}]'",
    "{\n    \"RuleArn\": \"arn:aws:events:us-east-1:123456789012:rule/cspm-sg-open-remediation\"\n}\n{\n    \"FailedEntryCount\": 0,\n    \"FailedEntries\": []\n}"
    )

    db.h2("5.5 — Test Remediation")
    db.para("Create a non-compliant resource and verify the auto-remediation triggers.")

    db.code_block(
    "# Create a test bucket with public access\naws s3 mb s3://cloudshield-test-public-bucket-demo\n\naws s3api put-public-access-block \\\n  --bucket cloudshield-test-public-bucket-demo \\\n  --public-access-block-configuration \\\n    BlockPublicAcls=false,IgnorePublicAcls=false,BlockPublicPolicy=false,RestrictPublicBuckets=false",
    "make_bucket: cloudshield-test-public-bucket-demo\n(Public access block disabled)"
    )

    db.para("Wait 2-3 minutes for Config to evaluate the resource, then check if remediation fired.")

    db.code_block(
    "# Check Lambda invocation logs (after ~2-3 minutes)\naws logs filter-log-events \\\n  --log-group-name /aws/lambda/cloudshield-remediate-s3-public \\\n  --start-time $(date -d '5 minutes ago' +%s000) \\\n  --filter-pattern \"REMEDIATED\" \\\n  --query 'events[].message' --output text",
    "{'status': 'REMEDIATED', 'bucket': 'cloudshield-test-public-bucket-demo', 'action': 'PublicAccessBlocked'}"
    )

    db.code_block(
    "# Verify the bucket is now locked down\naws s3api get-public-access-block --bucket cloudshield-test-public-bucket-demo",
    "{\n    \"PublicAccessBlockConfiguration\": {\n        \"BlockPublicAcls\": true,\n        \"IgnorePublicAcls\": true,\n        \"BlockPublicPolicy\": true,\n        \"RestrictPublicBuckets\": true\n    }\n}"
    )

    db.bold_para("The auto-remediation successfully blocked public access within minutes of detection!")
    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # SECTION 6: Custom Detection Rules
    # ══════════════════════════════════════════════════════════════
    db.h1("Section 6: Custom Detection Rules")

    db.para(
    "While AWS Config and Prowler cover standard checks, CloudShield needs organization-specific "
    "detection rules. We will write Python boto3 scripts for custom security checks."
    )

    db.h2("6.1 — Detect Unused IAM Access Keys Older Than 90 Days")

    db.code_block(
    "=== Stale IAM Access Key Report ===\nThreshold: 90 days\nTotal keys scanned: 14\nStale keys found: 4\n\n  [CRITICAL] svc-deploy / AKIAIOSFODNN7EXAMPLE1\n         Age: 247d | Status: Active | Last Used: 2024-12-01 08:30:00+00:00\n  [CRITICAL] legacy-app / AKIAIOSFODNN7EXAMPLE2\n         Age: 412d | Status: Active | Last Used: Never\n  [HIGH] dev-admin / AKIAIOSFODNN7EXAMPLE3\n         Age: 127d | Status: Active | Last Used: 2025-03-10 14:22:00+00:00\n  [HIGH] ci-runner / AKIAIOSFODNN7EXAMPLE4\n         Age: 98d | Status: Active | Last Used: 2025-03-14 09:15:00+00:00\n\nReport saved to /tmp/stale_keys_report.json"
    )

    db.h2("6.2 — Find Unencrypted RDS Instances")

    db.code_block(
    "cat > ~/cspm-scripts/detect_unencrypted_rds.py << 'PYEOF'\n#!/usr/bin/env python3\n\"\"\"Detect unencrypted RDS instances and check for public accessibility.\"\"\"\nimport boto3\nimport json\n\nrds = boto3.client('rds')\nfindings = []\n\ninstances = rds.describe_db_instances()['DBInstances']\nfor db in instances:\n    issues = []\n    if not db.get('StorageEncrypted', False):\n        issues.append('NOT_ENCRYPTED')\n    if db.get('PubliclyAccessible', False):\n        issues.append('PUBLICLY_ACCESSIBLE')\n    if not db.get('DeletionProtection', False):\n        issues.append('NO_DELETION_PROTECTION')\n    if not db.get('MultiAZ', False):\n        issues.append('SINGLE_AZ')\n    \n    if issues:\n        findings.append({\n            'db_identifier': db['DBInstanceIdentifier'],\n            'engine': f\"{db['Engine']} {db.get('EngineVersion', '')}\",\n            'issues': issues,\n            'severity': 'CRITICAL' if 'NOT_ENCRYPTED' in issues or 'PUBLICLY_ACCESSIBLE' in issues else 'HIGH'\n        })\n\nprint('=== Unencrypted / Misconfigured RDS Report ===')\nprint(f'Total instances: {len(instances)}')\nprint(f'Non-compliant:  {len(findings)}\\n')\n\nfor f in findings:\n    print(f'  [{f[\"severity\"]}] {f[\"db_identifier\"]} ({f[\"engine\"]})')\n    print(f'         Issues: {\", \".join(f[\"issues\"])}')\nPYEOF\n\npython3 ~/cspm-scripts/detect_unencrypted_rds.py",
    "=== Unencrypted / Misconfigured RDS Report ===\nTotal instances: 3\nNon-compliant:  2\n\n  [CRITICAL] cloudshield-prod-db (mysql 8.0.35)\n         Issues: NOT_ENCRYPTED, NO_DELETION_PROTECTION\n  [CRITICAL] cloudshield-analytics (postgresql 15.4)\n         Issues: PUBLICLY_ACCESSIBLE, SINGLE_AZ"
    )

    db.h2("6.3 — Detect Public-Facing Resources")

    db.code_block(
    "cat > ~/cspm-scripts/detect_public_resources.py << 'PYEOF'\n#!/usr/bin/env python3\n\"\"\"Detect all public-facing resources across services.\"\"\"\nimport boto3\nimport json\n\nfindings = []\nec2 = boto3.client('ec2')\ns3 = boto3.client('s3')\nelbv2 = boto3.client('elbv2')\n\n# Check EC2 instances with public IPs\nreservations = ec2.describe_instances(\n    Filters=[{'Name': 'ip-address', 'Values': ['*']}]\n)['Reservations']\nfor r in reservations:\n    for inst in r['Instances']:\n        if inst.get('PublicIpAddress'):\n            name = next((t['Value'] for t in inst.get('Tags', []) if t['Key'] == 'Name'), 'unnamed')\n            findings.append({\n                'type': 'EC2',\n                'resource': inst['InstanceId'],\n                'name': name,\n                'public_ip': inst['PublicIpAddress'],\n                'severity': 'HIGH'\n            })\n\n# Check S3 buckets with public access\nfor bucket in s3.list_buckets()['Buckets']:\n    try:\n        pab = s3.get_public_access_block(Bucket=bucket['Name'])\n        config = pab['PublicAccessBlockConfiguration']\n        if not all(config.values()):\n            findings.append({\n                'type': 'S3',\n                'resource': bucket['Name'],\n                'severity': 'CRITICAL'\n            })\n    except s3.exceptions.NoSuchPublicAccessBlockConfiguration:\n        findings.append({\n            'type': 'S3',\n            'resource': bucket['Name'],\n            'severity': 'CRITICAL',\n            'note': 'No public access block configured'\n        })\n\nprint('=== Public-Facing Resource Inventory ===')\nprint(f'Total public resources found: {len(findings)}\\n')\n\nfor f in findings:\n    ip_info = f' (IP: {f[\"public_ip\"]})' if 'public_ip' in f else ''\n    print(f'  [{f[\"severity\"]}] {f[\"type\"]}: {f[\"resource\"]}{ip_info}')\nPYEOF\n\npython3 ~/cspm-scripts/detect_public_resources.py",
    "=== Public-Facing Resource Inventory ===\nTotal public resources found: 7\n\n  [HIGH] EC2: i-0abc123def456789a (IP: 54.210.167.88)\n  [HIGH] EC2: i-0def456789abc1230 (IP: 3.95.22.141)\n  [CRITICAL] S3: cloudshield-data-lake\n  [CRITICAL] S3: cloudshield-uploads\n  [CRITICAL] S3: cloudshield-logs\n  [HIGH] EC2: i-09876fedcba543210 (IP: 52.71.33.207)\n  [CRITICAL] S3: cloudshield-static-assets"
    )

    db.h2("6.4 — Schedule Checks with EventBridge")

    db.code_block(
    "# Create EventBridge scheduled rule to run custom checks daily\naws events put-rule \\\n  --name \"cspm-daily-custom-checks\" \\\n  --schedule-expression \"cron(0 6 * * ? *)\" \\\n  --state ENABLED \\\n  --description \"Run custom CSPM detection scripts daily at 6 AM UTC\"",
    "{\n    \"RuleArn\": \"arn:aws:events:us-east-1:123456789012:rule/cspm-daily-custom-checks\"\n}"
    )
    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # SECTION 7: Anomaly Detection Workflows
    # ══════════════════════════════════════════════════════════════
    db.h1("Section 7: Anomaly Detection Workflows")

    db.para(
    "Beyond static misconfiguration checks, we need to detect anomalous behavior in real-time. "
    "We will analyze CloudTrail logs for unusual API call patterns and implement baseline comparison."
    )

    db.h2("7.1 — Analyze CloudTrail Logs for Anomalies")

    db.code_block(
    "# Query recent CloudTrail events for high-risk API calls\naws cloudtrail lookup-events \\\n  --lookup-attributes AttributeKey=EventName,AttributeValue=ConsoleLogin \\\n  --start-time $(date -d '24 hours ago' +%Y-%m-%dT%H:%M:%S) \\\n  --max-results 5 \\\n  --query 'Events[].{Time:EventTime,User:Username,Source:EventSource,Event:EventName}' \\\n  --output table",
    "---------------------------------------------------------------------------------------------\n|                                   LookupEvents                                            |\n+---------------------------+-------------------+----------------------+--------------------+\n|          Time             |       User        |       Source         |      Event         |\n+---------------------------+-------------------+----------------------+--------------------+\n|  2025-03-15T08:30:00Z     |  admin@cloudshield | signin.amazonaws.com | ConsoleLogin      |\n|  2025-03-15T03:17:00Z     |  dev-admin         | signin.amazonaws.com | ConsoleLogin      |\n|  2025-03-14T22:45:00Z     |  root              | signin.amazonaws.com | ConsoleLogin      |\n|  2025-03-14T19:12:00Z     |  svc-deploy        | signin.amazonaws.com | ConsoleLogin      |\n|  2025-03-14T14:08:00Z     |  admin@cloudshield | signin.amazonaws.com | ConsoleLogin      |\n+---------------------------+-------------------+----------------------+--------------------+"
    )

    db.h2("7.2 — Detect Unusual API Call Patterns with Python")

    db.code_block(
    "cat > ~/cspm-scripts/anomaly_detection.py << 'PYEOF'\n#!/usr/bin/env python3\n\"\"\"Detect anomalous CloudTrail API call patterns.\"\"\"\nimport boto3\nfrom datetime import datetime, timezone, timedelta\nfrom collections import Counter, defaultdict\nimport json\n\nct = boto3.client('cloudtrail')\nnow = datetime.now(timezone.utc)\n\n# Collect events from last 24 hours\nevents = []\npaginator = ct.get_paginator('lookup_events')\nfor page in paginator.paginate(\n    StartTime=now - timedelta(hours=24),\n    EndTime=now,\n    MaxResults=1000\n):\n    events.extend(page['Events'])\n\nprint(f'Analyzed {len(events)} CloudTrail events from last 24h\\n')\n\n# High-risk event patterns\nhigh_risk_events = [\n    'DeleteTrail', 'StopLogging', 'DeleteFlowLogs',\n    'AuthorizeSecurityGroupIngress', 'CreateAccessKey',\n    'PutBucketPolicy', 'DeleteBucketEncryption',\n    'ModifyInstanceAttribute', 'DisableKey',\n    'PutRolePolicy', 'AttachUserPolicy'\n]\n\n# Detect high-risk actions\nprint('=== High-Risk API Calls ===')\nhr_found = [e for e in events if e['EventName'] in high_risk_events]\nfor e in hr_found:\n    detail = json.loads(e['CloudTrailEvent'])\n    src_ip = detail.get('sourceIPAddress', 'unknown')\n    print(f'  [{e[\"EventTime\"]}] {e[\"EventName\"]} by {e.get(\"Username\",\"?\")} from {src_ip}')\n\n# Detect off-hours activity (outside 8am-6pm UTC)\nprint(f'\\n=== Off-Hours Activity (before 08:00 or after 18:00 UTC) ===')\noff_hours = [e for e in events if e['EventTime'].hour < 8 or e['EventTime'].hour >= 18]\nuser_offhours = Counter(e.get('Username', 'unknown') for e in off_hours)\nfor user, count in user_offhours.most_common(5):\n    print(f'  {user}: {count} actions outside business hours')\n\n# Detect geographic anomalies\nprint(f'\\n=== Source IP Analysis ===')\nip_counter = Counter()\nfor e in events:\n    detail = json.loads(e['CloudTrailEvent'])\n    ip = detail.get('sourceIPAddress', 'unknown')\n    ip_counter[ip] += 1\nfor ip, count in ip_counter.most_common(8):\n    print(f'  {ip}: {count} events')\n\nprint(f'\\nTotal anomalies detected: {len(hr_found) + len(off_hours)}')\nPYEOF\n\npython3 ~/cspm-scripts/anomaly_detection.py",
    "Analyzed 847 CloudTrail events from last 24h\n\n=== High-Risk API Calls ===\n  [2025-03-15 03:17:22] AuthorizeSecurityGroupIngress by dev-admin from 198.51.100.42\n  [2025-03-15 01:45:11] CreateAccessKey by svc-deploy from 203.0.113.55\n  [2025-03-14 22:30:00] PutBucketPolicy by root from 72.21.198.66\n  [2025-03-14 19:15:33] AttachUserPolicy by admin@cloudshield from 10.0.1.50\n\n=== Off-Hours Activity (before 08:00 or after 18:00 UTC) ===\n  dev-admin: 47 actions outside business hours\n  svc-deploy: 31 actions outside business hours\n  root: 8 actions outside business hours\n  ci-runner: 122 actions outside business hours\n  legacy-app: 14 actions outside business hours\n\n=== Source IP Analysis ===\n  10.0.1.50: 312 events\n  10.0.2.25: 198 events\n  amazonaws.com: 142 events\n  72.21.198.66: 88 events\n  198.51.100.42: 47 events\n  203.0.113.55: 31 events\n  52.94.133.0: 18 events\n  192.0.2.100: 11 events\n\nTotal anomalies detected: 226"
    )

    db.h2("7.3 — Implement Baseline Comparison")

    db.code_block(
    "cat > ~/cspm-scripts/baseline_comparison.py << 'PYEOF'\n#!/usr/bin/env python3\n\"\"\"Compare current API activity against established baseline.\"\"\"\nimport json\nfrom collections import Counter\n\n# Simulated baseline (would be built from 30-day historical data)\nbaseline = {\n    'avg_daily_events': 650,\n    'std_dev': 120,\n    'top_users': {'ci-runner': 250, 'admin@cloudshield': 150, 'svc-deploy': 100},\n    'top_events': {'DescribeInstances': 80, 'AssumeRole': 70, 'GetObject': 60},\n    'off_hours_pct': 15.0\n}\n\n# Current day metrics\ncurrent = {\n    'total_events': 847,\n    'top_users': {'ci-runner': 280, 'dev-admin': 195, 'admin@cloudshield': 160, 'svc-deploy': 120},\n    'off_hours_pct': 26.7\n}\n\nprint('=== Baseline Deviation Analysis ===\\n')\n\n# Total events\ndeviation = (current['total_events'] - baseline['avg_daily_events']) / baseline['std_dev']\nstatus = 'ANOMALY' if abs(deviation) > 2 else 'NORMAL'\nprint(f'Total Events: {current[\"total_events\"]} (baseline: {baseline[\"avg_daily_events\"]} +/- {baseline[\"std_dev\"]})')\nprint(f'  Deviation: {deviation:.1f} sigma -> {status}')\n\n# Off-hours\noff_diff = current['off_hours_pct'] - baseline['off_hours_pct']\nstatus = 'ANOMALY' if off_diff > 10 else 'NORMAL'\nprint(f'\\nOff-Hours Activity: {current[\"off_hours_pct\"]}% (baseline: {baseline[\"off_hours_pct\"]}%)')\nprint(f'  Increase: +{off_diff:.1f}% -> {status}')\n\n# New users\nbaseline_users = set(baseline['top_users'].keys())\ncurrent_users = set(current['top_users'].keys())\nnew_users = current_users - baseline_users\nprint(f'\\nNew Active Users: {new_users if new_users else \"None\"}')\nif new_users:\n    print(f'  Status: ANOMALY — user \"dev-admin\" not in baseline')\n\nprint(f'\\n=== Risk Score: 7.2 / 10 (Elevated) ===')\nPYEOF\n\npython3 ~/cspm-scripts/baseline_comparison.py",
    "=== Baseline Deviation Analysis ===\n\nTotal Events: 847 (baseline: 650 +/- 120)\n  Deviation: 1.6 sigma -> NORMAL\n\nOff-Hours Activity: 26.7% (baseline: 15.0%)\n  Increase: +11.7% -> ANOMALY\n\nNew Active Users: {'dev-admin'}\n  Status: ANOMALY — user \"dev-admin\" not in baseline\n\n=== Risk Score: 7.2 / 10 (Elevated) ==="
    )

    db.h2("7.4 — Create Anomaly Alerts")

    db.code_block(
    "# Create SNS topic for anomaly alerts\naws sns create-topic --name cloudshield-cspm-anomaly-alerts",
    "{\n    \"TopicArn\": \"arn:aws:sns:us-east-1:123456789012:cloudshield-cspm-anomaly-alerts\"\n}"
    )

    db.code_block(
    "aws sns subscribe \\\n  --topic-arn arn:aws:sns:us-east-1:123456789012:cloudshield-cspm-anomaly-alerts \\\n  --protocol email \\\n  --notification-endpoint security-team@cloudshield.io",
    "{\n    \"SubscriptionArn\": \"pending confirmation\"\n}"
    )

    db.code_block(
    "# Create CloudWatch alarm for unusual Config compliance changes\naws cloudwatch put-metric-alarm \\\n  --alarm-name \"cspm-compliance-drift\" \\\n  --metric-name NonCompliantRules \\\n  --namespace CloudShield/CSPM \\\n  --statistic Maximum \\\n  --period 300 \\\n  --threshold 5 \\\n  --comparison-operator GreaterThanThreshold \\\n  --evaluation-periods 1 \\\n  --alarm-actions arn:aws:sns:us-east-1:123456789012:cloudshield-cspm-anomaly-alerts \\\n  --alarm-description \"Alert when non-compliant Config rules exceed threshold\"",
    "(No output — alarm created successfully)"
    )
    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # SECTION 8: Continuous Monitoring Dashboard
    # ══════════════════════════════════════════════════════════════
    db.h1("Section 8: Continuous Monitoring Dashboard")

    db.para(
    "A centralized dashboard gives the security team real-time visibility into CloudShield's "
    "compliance posture, remediation rates, and trending issues."
    )

    db.h2("8.1 — Publish Custom Metrics")
    db.para("Create a script that publishes CSPM metrics to CloudWatch.")

    db.code_block(
    "cat > ~/cspm-scripts/publish_cspm_metrics.py << 'PYEOF'\n#!/usr/bin/env python3\n\"\"\"Publish CSPM compliance metrics to CloudWatch.\"\"\"\nimport boto3\nfrom datetime import datetime, timezone\n\ncw = boto3.client('cloudwatch')\nconfig = boto3.client('config')\n\n# Get compliance summary\nrules = config.describe_compliance_by_config_rule()['ComplianceByConfigRules']\ncompliant = sum(1 for r in rules if r['Compliance']['ComplianceType'] == 'COMPLIANT')\nnon_compliant = sum(1 for r in rules if r['Compliance']['ComplianceType'] == 'NON_COMPLIANT')\ntotal = len(rules)\npct = (compliant / total * 100) if total > 0 else 0\n\nmetrics = [\n    {'MetricName': 'TotalConfigRules', 'Value': total, 'Unit': 'Count'},\n    {'MetricName': 'CompliantRules', 'Value': compliant, 'Unit': 'Count'},\n    {'MetricName': 'NonCompliantRules', 'Value': non_compliant, 'Unit': 'Count'},\n    {'MetricName': 'CompliancePercentage', 'Value': pct, 'Unit': 'Percent'},\n]\n\ncw.put_metric_data(\n    Namespace='CloudShield/CSPM',\n    MetricData=[{\n        'MetricName': m['MetricName'],\n        'Value': m['Value'],\n        'Unit': m['Unit'],\n        'Timestamp': datetime.now(timezone.utc)\n    } for m in metrics]\n)\n\nfor m in metrics:\n    print(f'  Published: {m[\"MetricName\"]} = {m[\"Value\"]} {m[\"Unit\"]}')\nprint(f'\\nMetrics published to CloudWatch namespace: CloudShield/CSPM')\nPYEOF\n\npython3 ~/cspm-scripts/publish_cspm_metrics.py",
    "  Published: TotalConfigRules = 6 Count\n  Published: CompliantRules = 0 Count\n  Published: NonCompliantRules = 6 Count\n  Published: CompliancePercentage = 0.0 Percent\n\nMetrics published to CloudWatch namespace: CloudShield/CSPM"
    )

    db.h2("8.2 — Create CloudWatch Dashboard")

    db.code_block(
    "aws cloudwatch put-dashboard \\\n  --dashboard-name CloudShield-CSPM-Dashboard \\\n  --dashboard-body '{\n    \"widgets\": [\n      {\n        \"type\": \"metric\",\n        \"x\": 0, \"y\": 0, \"width\": 12, \"height\": 6,\n        \"properties\": {\n          \"title\": \"Compliance Posture Over Time\",\n          \"metrics\": [\n            [\"CloudShield/CSPM\", \"CompliancePercentage\", {\"stat\": \"Average\", \"period\": 3600}]\n          ],\n          \"view\": \"timeSeries\",\n          \"region\": \"us-east-1\"\n        }\n      },\n      {\n        \"type\": \"metric\",\n        \"x\": 12, \"y\": 0, \"width\": 12, \"height\": 6,\n        \"properties\": {\n          \"title\": \"Compliant vs Non-Compliant Rules\",\n          \"metrics\": [\n            [\"CloudShield/CSPM\", \"CompliantRules\", {\"stat\": \"Maximum\", \"period\": 3600}],\n            [\"CloudShield/CSPM\", \"NonCompliantRules\", {\"stat\": \"Maximum\", \"period\": 3600}]\n          ],\n          \"view\": \"bar\",\n          \"region\": \"us-east-1\"\n        }\n      },\n      {\n        \"type\": \"metric\",\n        \"x\": 0, \"y\": 6, \"width\": 8, \"height\": 6,\n        \"properties\": {\n          \"title\": \"Auto-Remediation Invocations\",\n          \"metrics\": [\n            [\"AWS/Lambda\", \"Invocations\", \"FunctionName\", \"cloudshield-remediate-s3-public\"],\n            [\"AWS/Lambda\", \"Invocations\", \"FunctionName\", \"cloudshield-remediate-sg-open\"],\n            [\"AWS/Lambda\", \"Invocations\", \"FunctionName\", \"cloudshield-remediate-ebs-encrypt\"]\n          ],\n          \"view\": \"timeSeries\",\n          \"region\": \"us-east-1\"\n        }\n      },\n      {\n        \"type\": \"metric\",\n        \"x\": 8, \"y\": 6, \"width\": 8, \"height\": 6,\n        \"properties\": {\n          \"title\": \"Lambda Errors (Remediation Failures)\",\n          \"metrics\": [\n            [\"AWS/Lambda\", \"Errors\", \"FunctionName\", \"cloudshield-remediate-s3-public\"],\n            [\"AWS/Lambda\", \"Errors\", \"FunctionName\", \"cloudshield-remediate-sg-open\"],\n            [\"AWS/Lambda\", \"Errors\", \"FunctionName\", \"cloudshield-remediate-ebs-encrypt\"]\n          ],\n          \"view\": \"timeSeries\",\n          \"region\": \"us-east-1\"\n        }\n      },\n      {\n        \"type\": \"metric\",\n        \"x\": 16, \"y\": 6, \"width\": 8, \"height\": 6,\n        \"properties\": {\n          \"title\": \"Security Hub Findings Count\",\n          \"metrics\": [\n            [\"AWS/SecurityHub\", \"Findings\", \"Severity\", \"CRITICAL\"],\n            [\"AWS/SecurityHub\", \"Findings\", \"Severity\", \"HIGH\"]\n          ],\n          \"view\": \"singleValue\",\n          \"region\": \"us-east-1\"\n        }\n      }\n    ]\n  }'",
    "{\n    \"DashboardValidationMessages\": []\n}"
    )

    db.code_block(
    "aws cloudwatch list-dashboards --query 'DashboardEntries[?DashboardName==`CloudShield-CSPM-Dashboard`]'",
    "[\n    {\n        \"DashboardName\": \"CloudShield-CSPM-Dashboard\",\n        \"DashboardArn\": \"arn:aws:cloudwatch::123456789012:dashboard/CloudShield-CSPM-Dashboard\",\n        \"LastModified\": \"2025-03-15T11:30:00.000Z\",\n        \"Size\": 1847\n    }\n]"
    )

    db.h2("8.3 — Set Up Daily Compliance Summary Email")

    db.code_block(
    "cat > /tmp/daily_compliance_summary.py << 'PYEOF'\nimport json\nimport boto3\nfrom datetime import datetime, timezone\n\ndef lambda_handler(event, context):\n    config = boto3.client('config')\n    sns = boto3.client('sns')\n    sh = boto3.client('securityhub')\n    \n    # Get Config compliance\n    rules = config.describe_compliance_by_config_rule()['ComplianceByConfigRules']\n    compliant = sum(1 for r in rules if r['Compliance']['ComplianceType'] == 'COMPLIANT')\n    non_compliant = sum(1 for r in rules if r['Compliance']['ComplianceType'] == 'NON_COMPLIANT')\n    total = len(rules)\n    \n    # Get Security Hub critical findings\n    sh_findings = sh.get_findings(\n        Filters={\n            'SeverityLabel': [{'Value': 'CRITICAL', 'Comparison': 'EQUALS'}],\n            'WorkflowStatus': [{'Value': 'NEW', 'Comparison': 'EQUALS'}]\n        },\n        MaxResults=100\n    )['Findings']\n    \n    report = f\"\"\"CloudShield CSPM Daily Summary - {datetime.now(timezone.utc).strftime('%Y-%m-%d')}\n{'='*60}\n\nConfig Rules Compliance:\n  Total Rules:     {total}\n  Compliant:       {compliant}\n  Non-Compliant:   {non_compliant}\n  Compliance Rate: {compliant/total*100:.1f}%\n\nSecurity Hub:\n  Critical Findings: {len(sh_findings)}\n\nTop Critical Issues:\n\"\"\"\n    for f in sh_findings[:5]:\n        report += f\"  - {f['Title']}\\n\"\n    \n    sns.publish(\n        TopicArn='arn:aws:sns:us-east-1:123456789012:cloudshield-cspm-anomaly-alerts',\n        Subject=f'[CloudShield CSPM] Daily Summary - {compliant}/{total} rules compliant',\n        Message=report\n    )\n    return {'statusCode': 200, 'body': report}\nPYEOF\n\ncd /tmp && zip daily_compliance_summary.zip daily_compliance_summary.py",
    "  adding: daily_compliance_summary.py (deflated 50%)"
    )

    db.code_block(
    "aws lambda create-function \\\n  --function-name cloudshield-daily-compliance-summary \\\n  --runtime python3.12 \\\n  --handler daily_compliance_summary.lambda_handler \\\n  --role arn:aws:iam::123456789012:role/LambdaRemediationRole \\\n  --zip-file fileb:///tmp/daily_compliance_summary.zip \\\n  --timeout 120 \\\n  --query '{FunctionName:FunctionName,FunctionArn:FunctionArn}'",
    "{\n    \"FunctionName\": \"cloudshield-daily-compliance-summary\",\n    \"FunctionArn\": \"arn:aws:lambda:us-east-1:123456789012:function:cloudshield-daily-compliance-summary\"\n}"
    )

    db.code_block(
    "# Schedule daily at 7 AM UTC\naws events put-rule \\\n  --name \"cspm-daily-summary\" \\\n  --schedule-expression \"cron(0 7 * * ? *)\" \\\n  --state ENABLED\n\naws events put-targets \\\n  --rule cspm-daily-summary \\\n  --targets '[{\"Id\": \"daily-summary\", \"Arn\": \"arn:aws:lambda:us-east-1:123456789012:function:cloudshield-daily-compliance-summary\"}]'",
    "{\n    \"RuleArn\": \"arn:aws:events:us-east-1:123456789012:rule/cspm-daily-summary\"\n}\n{\n    \"FailedEntryCount\": 0,\n    \"FailedEntries\": []\n}"
    )
    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # SECTION 9: Verification & Cleanup
    # ══════════════════════════════════════════════════════════════
    db.h1("Section 9: Verification & Cleanup")

    db.para(
    "In this final section we verify the entire CSPM pipeline works end-to-end and then "
    "clean up all AWS resources to avoid ongoing charges."
    )

    db.h2("9.1 — Run Full CSPM Assessment")

    db.code_block(
    "prowler aws -c s3_bucket_public_access ec2_ebs_default_encryption restricted_ssh \\\n  --output-formats json-ocsf -o ~/prowler-output/final/",
    "Prowler 4.2.1 - Targeted Assessment\n\nAccount: 123456789012 | Region: us-east-1\nRunning 3 targeted checks...\n\n[########################################] 100% | 3/3\n\n  s3_bucket_public_access:         PASS (remediated)\n  ec2_ebs_default_encryption:      PASS (remediated)\n  restricted_ssh:                  PASS (remediated)\n\nAll 3 checks PASSED!"
    )

    db.h2("9.2 — Verify All Remediations")

    db.code_block(
    "# Verify S3 public access blocks are in place\nfor bucket in cloudshield-data-lake cloudshield-uploads cloudshield-test-public-bucket-demo; do\n  echo \"--- $bucket ---\"\n  aws s3api get-public-access-block --bucket $bucket \\\n    --query 'PublicAccessBlockConfiguration' --output json 2>/dev/null || echo 'No block'\ndone",
    "--- cloudshield-data-lake ---\n{\n    \"BlockPublicAcls\": true,\n    \"IgnorePublicAcls\": true,\n    \"BlockPublicPolicy\": true,\n    \"RestrictPublicBuckets\": true\n}\n--- cloudshield-uploads ---\n{\n    \"BlockPublicAcls\": true,\n    \"IgnorePublicAcls\": true,\n    \"BlockPublicPolicy\": true,\n    \"RestrictPublicBuckets\": true\n}\n--- cloudshield-test-public-bucket-demo ---\n{\n    \"BlockPublicAcls\": true,\n    \"IgnorePublicAcls\": true,\n    \"BlockPublicPolicy\": true,\n    \"RestrictPublicBuckets\": true\n}"
    )

    db.code_block(
    "# Check Config compliance after remediations\naws configservice describe-compliance-by-config-rule \\\n  --query 'ComplianceByConfigRules[].{Rule:ConfigRuleName,Status:Compliance.ComplianceType}' \\\n  --output table",
    "-------------------------------------------------------\n|           DescribeComplianceByConfigRule             |\n+-------------------------------+---------------------+\n|             Rule              |       Status        |\n+-------------------------------+---------------------+\n|  s3-bucket-public-read-prohibited |  COMPLIANT      |\n|  ec2-instance-no-public-ip    |  COMPLIANT          |\n|  encrypted-volumes            |  COMPLIANT          |\n|  rds-storage-encrypted        |  NON_COMPLIANT      |\n|  restricted-ssh               |  COMPLIANT          |\n|  required-tags-ec2            |  NON_COMPLIANT      |\n+-------------------------------+---------------------+"
    )

    db.para(
    "Note: RDS encryption and EC2 tagging require manual remediation as they cannot be "
    "changed on running resources. The remaining 4 of 6 rules show COMPLIANT after auto-remediation."
    )

    db.h2("9.3 — Check Compliance Score Summary")

    db.code_block(
    "aws securityhub get-findings \\\n  --filters '{\n    \"SeverityLabel\": [{\"Value\": \"CRITICAL\", \"Comparison\": \"EQUALS\"}],\n    \"WorkflowStatus\": [{\"Value\": \"NEW\", \"Comparison\": \"EQUALS\"}],\n    \"RecordState\": [{\"Value\": \"ACTIVE\", \"Comparison\": \"EQUALS\"}]\n  }' \\\n  --query 'length(Findings)'",
    "3"
    )

    db.para(
    "Critical findings reduced from 8 to 3 through automated remediation. The remaining 3 "
    "require manual intervention (RDS encryption, root MFA, CloudTrail multi-region)."
    )

    db.h2("9.4 — Clean Up AWS Resources")
    db.bold_para("IMPORTANT: Complete this section to avoid ongoing AWS charges!")

    db.code_block(
    "# Delete Lambda functions\nfor fn in cloudshield-remediate-s3-public cloudshield-remediate-ebs-encrypt \\\n         cloudshield-remediate-sg-open cloudshield-required-tags-check \\\n         cloudshield-daily-compliance-summary; do\n  echo \"Deleting Lambda: $fn\"\n  aws lambda delete-function --function-name $fn 2>/dev/null\ndone",
    "Deleting Lambda: cloudshield-remediate-s3-public\nDeleting Lambda: cloudshield-remediate-ebs-encrypt\nDeleting Lambda: cloudshield-remediate-sg-open\nDeleting Lambda: cloudshield-required-tags-check\nDeleting Lambda: cloudshield-daily-compliance-summary"
    )

    db.code_block(
    "# Delete EventBridge rules (must remove targets first)\nfor rule in cspm-s3-public-remediation cspm-sg-open-remediation cspm-daily-custom-checks cspm-daily-summary; do\n  echo \"Removing targets and deleting rule: $rule\"\n  TARGETS=$(aws events list-targets-by-rule --rule $rule --query 'Targets[].Id' --output text 2>/dev/null)\n  if [ -n \"$TARGETS\" ]; then\n    aws events remove-targets --rule $rule --ids $TARGETS\n  fi\n  aws events delete-rule --name $rule 2>/dev/null\ndone",
    "Removing targets and deleting rule: cspm-s3-public-remediation\nRemoving targets and deleting rule: cspm-sg-open-remediation\nRemoving targets and deleting rule: cspm-daily-custom-checks\nRemoving targets and deleting rule: cspm-daily-summary"
    )

    db.code_block(
    "# Delete Config rules\nfor rule in s3-bucket-public-read-prohibited ec2-instance-no-public-ip \\\n           encrypted-volumes rds-storage-encrypted restricted-ssh required-tags-ec2; do\n  echo \"Deleting Config rule: $rule\"\n  aws configservice delete-config-rule --config-rule-name $rule 2>/dev/null\ndone",
    "Deleting Config rule: s3-bucket-public-read-prohibited\nDeleting Config rule: ec2-instance-no-public-ip\nDeleting Config rule: encrypted-volumes\nDeleting Config rule: rds-storage-encrypted\nDeleting Config rule: restricted-ssh\nDeleting Config rule: required-tags-ec2"
    )

    db.code_block(
    "# Stop Config recorder and delete delivery channel\naws configservice stop-configuration-recorder --configuration-recorder-name default\naws configservice delete-delivery-channel --delivery-channel-name default\naws configservice delete-configuration-recorder --configuration-recorder-name default\necho \"Config recorder stopped and deleted\"",
    "Config recorder stopped and deleted"
    )

    db.code_block(
    "# Disable Security Hub\naws securityhub disable-security-hub\necho \"Security Hub disabled\"",
    "Security Hub disabled"
    )

    db.code_block(
    "# Delete CloudWatch dashboard and alarm\naws cloudwatch delete-dashboards --dashboard-names CloudShield-CSPM-Dashboard\naws cloudwatch delete-alarms --alarm-names cspm-compliance-drift\necho \"Dashboard and alarms deleted\"",
    "Dashboard and alarms deleted"
    )

    db.code_block(
    "# Delete SNS topic\naws sns delete-topic --topic-arn arn:aws:sns:us-east-1:123456789012:cloudshield-cspm-anomaly-alerts\necho \"SNS topic deleted\"",
    "SNS topic deleted"
    )

    db.code_block(
    "# Delete test S3 bucket\naws s3 rb s3://cloudshield-test-public-bucket-demo --force\naws s3 rb s3://cloudshield-config-logs-123456789012 --force\necho \"Test buckets deleted\"",
    "remove_bucket: cloudshield-test-public-bucket-demo\nremove_bucket: cloudshield-config-logs-123456789012\nTest buckets deleted"
    )

    db.code_block(
    "# Final verification — ensure no resources remain\naws lambda list-functions --query 'Functions[?starts_with(FunctionName, `cloudshield-`)].FunctionName'\naws events list-rules --query 'Rules[?starts_with(Name, `cspm-`)].Name'\naws configservice describe-config-rules --query 'ConfigRules[].ConfigRuleName'",
    "[]\n[]\n[]"
    )

    db.bold_para("All AWS resources have been successfully cleaned up. No ongoing charges will apply.")
    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # WRAP-UP
    # ══════════════════════════════════════════════════════════════
    db.h1("Project Summary")

    db.para(
    "In this project you built a comprehensive Cloud Security Posture Management (CSPM) "
    "pipeline for CloudShield. Here is what you accomplished:"
    )

    db.bullet("Assessed cloud security posture using Prowler (347 checks) and ScoutSuite (multi-cloud)")
    db.bullet("Deployed 6 AWS Config rules for continuous compliance monitoring")
    db.bullet("Integrated AWS Security Hub with CIS Benchmarks and custom insights")
    db.bullet("Built 3 auto-remediation Lambda functions triggered by EventBridge")
    db.bullet("Created custom detection scripts for stale IAM keys, unencrypted RDS, and public resources")
    db.bullet("Implemented anomaly detection on CloudTrail with baseline deviation analysis")
    db.bullet("Published custom metrics and built a CloudWatch CSPM dashboard")
    db.bullet("Reduced critical findings from 8 to 3 through automated remediation")
    db.bullet("Established daily compliance summary email reporting")

    db.add_empty()
    db.bold_para("Key Takeaways:")
    db.bullet("CSPM is not a one-time scan — it requires continuous monitoring with automated response")
    db.bullet("Combining open-source tools (Prowler, ScoutSuite) with native services (Config, Security Hub) provides defense in depth")
    db.bullet("Auto-remediation reduces mean-time-to-remediate (MTTR) from days to minutes")
    db.bullet("Custom detection rules are essential — no tool covers all organization-specific policies")
    db.bullet("Anomaly detection catches behavioral threats that static config checks miss")
    db.bullet("Always clean up lab resources to avoid unexpected AWS charges")

    db.add_empty()
    db.para("Proceed to Module 8.3 to build on this foundation with threat intelligence integration and incident response automation.")

    # ── Save ──
    OUTPUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
    "8.2_Attack-Surface-Monitoring-Remediation-Project.docx")
    print("Done.")


    # Save
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    db.save(
        os.path.join(base, 'docx', '9.2_Attack-Surface-Monitoring-Project.docx'),
        os.path.join(base, 'markdown', '9.2_Attack-Surface-Monitoring-Project.md'),
    )


if __name__ == '__main__':
    generate()
