"""
Generates Module 4.3 — Government/Regulated Cloud Environments
Cybersecurity Engineer & Architect Training Protocol
"""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from docx_helper import DocumentBuilder


def generate():
    db = DocumentBuilder()

    db.add_title('Government & Regulated Cloud Environments')
    db.para('Module 3.3 \u2014 NIST 800-171, CMMC, FedRAMP & Compliance Mapping')
    db.para('')

    db.h1('Project Overview')

    db.h2('Scenario')
    db.para(
    'DataVault Corp has won a contract with a Department of Defense (DoD) subcontractor '
    'that processes Controlled Unclassified Information (CUI). The contract requires NIST '
    '800-171 compliance, and the subcontractor is pursuing CMMC Level 2 certification. '
    'Your manager has tasked you with mapping DataVault\u2019s existing AWS controls to NIST '
    '800-171 requirements and identifying gaps.'
    )

    db.h2('Our Solution')
    db.para(
    'You will perform a structured compliance mapping exercise: walk through the 14 NIST '
    '800-171 control families, map each requirement to the AWS services and configurations '
    'deployed in Modules 3.1 and 3.2, identify gaps requiring remediation, and produce a '
    'System Security Plan (SSP) template. You will also configure AWS Security Hub and '
    'AWS Config rules to automate continuous compliance monitoring.'
    )

    db.h2('About the Project')
    db.bullet('OS: Any (CLI-based \u2014 AWS CLI)')
    db.bullet('Environment: AWS (same account from Modules 3.1/3.2)')
    db.bullet('Difficulty: Intermediate (compliance-focused, less hands-on CLI than prior modules)')
    db.bullet('Focus: NIST 800-171, CMMC, FedRAMP, compliance automation')
    db.bullet('Prerequisites: Module 3.1 (Cloud Platform Foundations), Module 3.2 (Cloud Security Architecture)')

    db.h2('Steps To Be Performed')
    db.numbered('1. Compliance Framework Overview \u2014 NIST 800-171, CMMC, FedRAMP relationships')
    db.numbered('2. NIST 800-171 Control Family Walkthrough \u2014 All 14 families with AWS mapping')
    db.numbered('3. AWS Security Hub Setup \u2014 Enable and configure compliance standards')
    db.numbered('4. AWS Config Rules \u2014 Automated compliance checks for CIS and NIST')
    db.numbered('5. Gap Analysis \u2014 Identify controls not met by current architecture')
    db.numbered('6. System Security Plan (SSP) Template \u2014 Create a compliance documentation template')
    db.numbered('7. Vulnerability Scanning in Regulated Environments \u2014 Inspector and remediation')
    db.numbered('8. Verification & Compliance Report \u2014 Generate a compliance scorecard')

    db.h2('Tools & Technologies Used')
    db.add_table(
    ['Tool / Technology', 'Purpose'],
    [
    ['AWS Security Hub', 'Centralized compliance dashboard and findings aggregation'],
    ['AWS Config', 'Resource configuration tracking and compliance rules'],
    ['AWS Inspector', 'Automated vulnerability scanning for EC2 and containers'],
    ['AWS CloudTrail', 'API audit logging (configured in Module 3.1)'],
    ['NIST 800-171', 'Security requirements for protecting CUI'],
    ['CMMC 2.0', 'DoD cybersecurity maturity certification framework'],
    ['FedRAMP', 'Federal cloud security authorization framework'],
    ]
    )

    db.h2('Estimated Time & Cost')
    db.add_table(
    ['Item', 'Detail'],
    [
    ['Estimated Time', '2\u20142.5 hours'],
    ['Compute Cost', 'Free Tier eligible'],
    ['Cloud Cost', '$0\u2014$1 (Security Hub: 30-day free trial)'],
    ['Software', 'AWS CLI (free)'],
    ]
    )

    db.h2('Architectural Diagram')
    db.code_block([
    '+------------------------------------------------------------------+',
    '|                   Compliance Monitoring Stack                     |',
    '|                                                                  |',
    '|  +------------------+  +------------------+  +----------------+ |',
    '|  | AWS Security Hub |  | AWS Config       |  | AWS Inspector  | |',
    '|  | - CIS Benchmark  |  | - Managed Rules  |  | - EC2 Scanning | |',
    '|  | - NIST 800-171   |  | - Custom Rules   |  | - ECR Scanning | |',
    '|  | - PCI-DSS        |  | - Remediation    |  | - Findings     | |',
    '|  +--------+---------+  +--------+---------+  +--------+-------+ |',
    '|           |                     |                      |         |',
    '|           +----------+----------+----------------------+         |',
    '|                      |                                          |',
    '|              +-------+--------+                                 |',
    '|              | Findings       |                                 |',
    '|              | Aggregation    |                                 |',
    '|              | & Dashboard    |                                 |',
    '|              +----------------+                                 |',
    '|                                                                  |',
    '|  Monitored Resources:                                           |',
    '|  VPC | IAM | S3 | RDS | EC2 | Lambda | CloudTrail | KMS        |',
    '+------------------------------------------------------------------+',
    ])

    db.h2('Final Result')
    db.para(
    'A complete NIST 800-171 compliance mapping for your AWS environment, automated '
    'compliance monitoring via Security Hub and Config rules, a gap analysis with '
    'remediation plan, and a System Security Plan template ready for audit.'
    )

    # =====================================================================
    # SECTION 1: Compliance Framework Overview
    # =====================================================================

    db.h1('1. Compliance Framework Overview')
    db.para(
    'Before mapping controls, you must understand how NIST 800-171, CMMC, and '
    'FedRAMP relate to each other and when each applies.'
    )

    db.h2('Framework Relationships')
    db.add_table(
    ['Framework', 'Full Name', 'Scope', 'Who Requires It'],
    [
    ['NIST 800-171', 'Protecting CUI in Nonfederal Systems', '110 security requirements across 14 families', 'DoD contractors handling CUI (DFARS 252.204-7012)'],
    ['CMMC 2.0', 'Cybersecurity Maturity Model Certification', 'Tiered model: Level 1 (17 practices), Level 2 (110 = NIST 800-171), Level 3 (110+ from 800-172)', 'All DoD contractors (required for contract award)'],
    ['FedRAMP', 'Federal Risk and Authorization Mgmt Program', 'Based on NIST 800-53 (Low/Moderate/High baselines)', 'Cloud Service Providers (CSPs) selling to federal agencies'],
    ['NIST 800-53', 'Security and Privacy Controls', '1000+ controls across 20 families', 'Federal information systems (basis for FedRAMP)'],
    ['NIST CSF', 'Cybersecurity Framework', '5 functions: Identify, Protect, Detect, Respond, Recover', 'Voluntary; widely adopted across industries'],
    ]
    )

    db.h2('How the Frameworks Connect')
    db.code_block([
    'NIST 800-53 (comprehensive, 1000+ controls)',
    '    |',
    '    +-- FedRAMP (subset of 800-53 for cloud, 3 baselines)',
    '    |',
    '    +-- NIST 800-171 (derived from 800-53, 110 requirements for CUI)',
    '             |',
    '             +-- CMMC Level 2 (= NIST 800-171, with certification)',
    '             |',
    '             +-- CMMC Level 1 (17 basic practices, self-assessment)',
    '',
    'Key insight: If you implement NIST 800-171, you automatically satisfy',
    'CMMC Level 2. FedRAMP Moderate covers most of 800-171 plus additional',
    'cloud-specific controls.',
    ])

    db.h2('AWS GovCloud vs Commercial Regions')
    db.add_table(
    ['Feature', 'AWS Commercial', 'AWS GovCloud'],
    [
    ['FedRAMP Authorization', 'FedRAMP Moderate (most services)', 'FedRAMP High'],
    ['Data residency', 'Global regions', 'US-only data centers, US persons only'],
    ['ITAR compliance', 'Not supported', 'Supported'],
    ['Account access', 'Standard AWS account', 'Requires separate GovCloud account'],
    ['Service availability', 'All services', 'Subset (80%+ of services)'],
    ['Cost', 'Standard pricing', '~10-20% premium'],
    ]
    )

    db.note('\U0001f4cc',
    'For NIST 800-171 compliance, AWS GovCloud is NOT always required. Commercial '
    'AWS regions with FedRAMP Moderate authorization can meet most 800-171 requirements. '
    'GovCloud is needed for FedRAMP High, ITAR data, or when the contracting officer '
    'specifically requires it.')

    db.h2('Azure Government Comparison')
    db.add_table(
    ['Feature', 'Azure Commercial', 'Azure Government', 'Azure GCC High'],
    [
    ['FedRAMP', 'Moderate', 'High', 'High + DoD IL4/IL5'],
    ['Compliance', 'Standard', 'NIST 800-171, CJIS', 'NIST 800-171, ITAR, DFARS'],
    ['Data residency', 'Global', 'US-only', 'US-only, cleared personnel'],
    ['Use case', 'General workloads', 'State/local/federal', 'DoD, defense industrial base'],
    ]
    )

    db.summary_list([
    'NIST 800-171 has 110 requirements across 14 families, derived from NIST 800-53',
    'CMMC Level 2 equals NIST 800-171 with third-party certification',
    'FedRAMP authorizes cloud providers; commercial AWS meets FedRAMP Moderate',
    'AWS GovCloud provides FedRAMP High and ITAR support at a cost premium',
    'Azure GCC High is the equivalent for DoD workloads on Microsoft',
    ])

    # =====================================================================
    # SECTION 2: NIST 800-171 Control Family Walkthrough
    # =====================================================================

    db.h1('2. NIST 800-171 Control Family Mapping')
    db.para(
    'NIST 800-171 has 14 control families with 110 total requirements. This section '
    'maps each family to the AWS services and configurations from Modules 3.1 and 3.2.'
    )

    db.h2('Control Family Overview')
    db.add_table(
    ['ID', 'Family', 'Requirements', 'Primary AWS Services'],
    [
    ['3.1', 'Access Control', '22', 'IAM, VPC Security Groups, NACLs, S3 policies'],
    ['3.2', 'Awareness and Training', '3', 'N/A (organizational, not technical)'],
    ['3.3', 'Audit and Accountability', '9', 'CloudTrail, CloudWatch, VPC Flow Logs, Config'],
    ['3.4', 'Configuration Management', '9', 'AWS Config, Systems Manager, AMI hardening'],
    ['3.5', 'Identification and Authentication', '11', 'IAM, MFA, Cognito, IAM Identity Center'],
    ['3.6', 'Incident Response', '3', 'GuardDuty, Security Hub, SNS, Lambda'],
    ['3.7', 'Maintenance', '6', 'Systems Manager, Patch Manager'],
    ['3.8', 'Media Protection', '9', 'S3 encryption, EBS encryption, KMS'],
    ['3.9', 'Personnel Security', '2', 'N/A (organizational, not technical)'],
    ['3.10', 'Physical Protection', '6', 'AWS responsibility (shared responsibility model)'],
    ['3.11', 'Risk Assessment', '3', 'Inspector, GuardDuty, Security Hub'],
    ['3.12', 'Security Assessment', '4', 'Security Hub, Config, trusted advisor'],
    ['3.13', 'System and Comm Protection', '16', 'VPC, TLS, KMS, WAF, Shield'],
    ['3.14', 'System and Info Integrity', '7', 'GuardDuty, Inspector, Patch Manager, WAF'],
    ]
    )

    db.h2('Detailed Mapping: Access Control (3.1)')
    db.add_table(
    ['Requirement', 'Description', 'AWS Implementation', 'Module Reference'],
    [
    ['3.1.1', 'Limit system access to authorized users', 'IAM users/roles with least-privilege policies', 'Module 3.1 Section 2'],
    ['3.1.2', 'Limit system access to authorized transactions', 'IAM policies with resource-level permissions', 'Module 3.1 Section 2'],
    ['3.1.3', 'Control flow of CUI per approved authorizations', 'VPC Security Groups, NACLs, VPC Endpoints', 'Module 3.2 Sections 1-2'],
    ['3.1.5', 'Employ least privilege', 'Permission boundaries, scoped policies, Deny statements', 'Module 3.2 Section 3'],
    ['3.1.7', 'Prevent non-privileged users from executing privileged functions', 'IAM policy with explicit Deny on admin actions', 'Module 3.1 Section 2'],
    ['3.1.22', 'Control CUI posted to public systems', 'S3 Block Public Access, bucket policies', 'Module 3.1 Section 5'],
    ]
    )

    db.h2('Detailed Mapping: Audit and Accountability (3.3)')
    db.add_table(
    ['Requirement', 'Description', 'AWS Implementation', 'Module Reference'],
    [
    ['3.3.1', 'Create and retain audit records', 'CloudTrail (multi-region, log validation)', 'Module 3.1 Section 8'],
    ['3.3.2', 'Ensure actions can be traced to individual users', 'CloudTrail event records with IAM principal', 'Module 3.1 Section 8'],
    ['3.3.4', 'Alert on audit process failure', 'CloudWatch alarm on CloudTrail delivery failure', 'Gap (needs remediation)'],
    ['3.3.5', 'Correlate audit review and analysis', 'Security Hub findings aggregation', 'This module Section 3'],
    ['3.3.8', 'Protect audit information from unauthorized access', 'S3 bucket policy on CloudTrail bucket, KMS encryption', 'Module 3.1 Section 8'],
    ]
    )

    db.h2('Detailed Mapping: System and Communications Protection (3.13)')
    db.add_table(
    ['Requirement', 'Description', 'AWS Implementation', 'Module Reference'],
    [
    ['3.13.1', 'Monitor and control communications at boundaries', 'VPC Security Groups, NACLs, VPC Flow Logs', 'Modules 3.1-3.2'],
    ['3.13.2', 'Employ architectural designs to promote security', 'Three-tier VPC, multi-account, reference architecture', 'Module 3.2 Section 8'],
    ['3.13.8', 'Implement cryptographic mechanisms to prevent unauthorized disclosure during transmission', 'TLS 1.2+ (ALB, CloudFront), VPN, VPC endpoints', 'Module 2.2 Sections 4-6'],
    ['3.13.11', 'Employ FIPS-validated cryptography', 'KMS FIPS endpoints, ALB FIPS policy', 'Gap (needs FIPS endpoints)'],
    ['3.13.16', 'Protect CUI at rest', 'S3 SSE-KMS, EBS encryption, RDS encryption', 'Modules 3.1-3.2'],
    ]
    )

    db.note('\U0001f512',
    'Requirement 3.13.11 (FIPS-validated cryptography) is one of the most commonly '
    'failed controls. AWS KMS uses FIPS 140-2 validated HSMs by default, but your '
    'application code must also use FIPS-validated libraries (e.g., OpenSSL FIPS module). '
    'TLS connections must use FIPS-approved cipher suites.')

    db.summary_list([
    'Mapped all 14 NIST 800-171 control families to AWS services',
    'Identified that most Access Control, Audit, and Encryption requirements are already met',
    'Found gaps: audit alerting (3.3.4), FIPS validation (3.13.11), and organizational controls',
    'Organizational controls (Training, Personnel Security) require policies, not technical tools',
    ])

    # =====================================================================
    # SECTION 3: AWS Security Hub
    # =====================================================================

    db.h1('3. AWS Security Hub Setup')
    db.para(
    'Security Hub provides a centralized dashboard aggregating findings from '
    'GuardDuty, Inspector, Config, and third-party tools. It also runs automated '
    'compliance checks against CIS, NIST, and PCI-DSS benchmarks.'
    )

    db.h2('Step 1 \u2014 Enable Security Hub')
    db.code_block([
    '# Enable Security Hub',
    'aws securityhub enable-security-hub \\',
    '    --enable-default-standards',
    '',
    '# Verify it is enabled',
    'aws securityhub describe-hub | jq \'{HubArn: .HubArn, SubscribedAt: .SubscribedAt}\'',
    ])

    db.h2('Step 2 \u2014 Enable Compliance Standards')
    db.code_block([
    '# List available standards',
    'aws securityhub describe-standards | jq \'.Standards[] | {Name: .Name, StandardsArn: .StandardsArn}\'',
    '',
    '# Enable NIST 800-171 (if available in your region)',
    'aws securityhub batch-enable-standards --standards-subscription-requests \\',
    '    \'[{"StandardsArn": "arn:aws:securityhub:us-east-1::standards/nist-800-171/v/2.0.0"}]\'',
    '',
    '# Enable CIS AWS Foundations Benchmark',
    'aws securityhub batch-enable-standards --standards-subscription-requests \\',
    '    \'[{"StandardsArn": "arn:aws:securityhub:::ruleset/cis-aws-foundations-benchmark/v/1.4.0"}]\'',
    '',
    '# List enabled standards',
    'aws securityhub get-enabled-standards | jq \'.StandardsSubscriptions[] | {StandardsArn, StandardsStatus}\'',
    ])

    db.h2('Step 3 \u2014 View Compliance Findings')
    db.code_block([
    '# Get a summary of compliance status',
    'aws securityhub get-findings \\',
    '    --filters \'{"ComplianceStatus": [{"Value": "FAILED", "Comparison": "EQUALS"}]}\' \\',
    '    --max-items 10 \\',
    '    | jq \'.Findings[] | {Title: .Title, Severity: .Severity.Label, Compliance: .Compliance.Status, Resource: .Resources[0].Id}\'',
    '',
    '# Count findings by severity',
    'aws securityhub get-findings \\',
    '    --filters \'{"ComplianceStatus": [{"Value": "FAILED", "Comparison": "EQUALS"}]}\' \\',
    '    | jq \'[.Findings[].Severity.Label] | group_by(.) | map({severity: .[0], count: length})\'',
    ])

    db.note('\U0001f4a1',
    'Security Hub findings take 2-24 hours to fully populate after initial setup. '
    'Run the queries above after the standards have had time to evaluate your resources.')

    db.h2('Security Hub Standards Comparison')
    db.add_table(
    ['Standard', 'Controls', 'Best For'],
    [
    ['CIS AWS Foundations 1.4', '49 controls', 'General AWS account hardening baseline'],
    ['AWS Foundational Security', '200+ controls', 'Broad AWS security best practices'],
    ['NIST 800-171', '110 requirements', 'DoD contractors handling CUI'],
    ['PCI-DSS 3.2.1', '300+ controls', 'Organizations processing payment card data'],
    ]
    )

    db.summary_list([
    'Enabled AWS Security Hub with CIS and NIST 800-171 compliance standards',
    'Queried findings to identify FAILED compliance checks',
    'Understood that Security Hub aggregates findings from GuardDuty, Inspector, and Config',
    'Compliance checks run automatically and update as resources change',
    ])

    # =====================================================================
    # SECTION 4: AWS Config Rules
    # =====================================================================

    db.h1('4. AWS Config Rules for Compliance Automation')
    db.para(
    'AWS Config tracks resource configurations over time and evaluates them against '
    'rules. Config rules can be AWS-managed (pre-built) or custom (Lambda-based).'
    )

    db.h2('Step 1 \u2014 Enable AWS Config')
    db.code_block([
    '# Create an S3 bucket for Config snapshots',
    'ACCOUNT_ID=$(aws sts get-caller-identity --query Account --output text)',
    'CONFIG_BUCKET="datavault-config-${ACCOUNT_ID}"',
    'aws s3api create-bucket --bucket $CONFIG_BUCKET --region us-east-1',
    '',
    '# Create Config role',
    "cat > /tmp/config-trust.json << 'EOF'",
    '{',
    '    "Version": "2012-10-17",',
    '    "Statement": [{',
    '        "Effect": "Allow",',
    '        "Principal": { "Service": "config.amazonaws.com" },',
    '        "Action": "sts:AssumeRole"',
    '    }]',
    '}',
    'EOF',
    '',
    'aws iam create-role --role-name DataVaultConfigRole \\',
    '    --assume-role-policy-document file:///tmp/config-trust.json',
    'aws iam attach-role-policy --role-name DataVaultConfigRole \\',
    '    --policy-arn arn:aws:iam::aws:policy/service-role/AWS_ConfigRole',
    '',
    '# Start the configuration recorder',
    'CONFIG_ROLE_ARN=$(aws iam get-role --role-name DataVaultConfigRole \\',
    '    --query Role.Arn --output text)',
    '',
    'aws configservice put-configuration-recorder \\',
    '    --configuration-recorder name=default,roleARN=$CONFIG_ROLE_ARN \\',
    '    --recording-group allSupported=true,includeGlobalResourceTypes=true',
    '',
    'aws configservice put-delivery-channel \\',
    '    --delivery-channel name=default,s3BucketName=$CONFIG_BUCKET',
    '',
    'aws configservice start-configuration-recorder --configuration-recorder-name default',
    ])

    db.h2('Step 2 \u2014 Deploy NIST-Aligned Config Rules')
    db.code_block([
    '# Deploy managed rules mapped to NIST 800-171 requirements',
    '',
    '# 3.1.1 / 3.1.2: IAM access control',
    'aws configservice put-config-rule --config-rule \'{"ConfigRuleName": "iam-root-access-key-check", "Source": {"Owner": "AWS", "SourceIdentifier": "IAM_ROOT_ACCESS_KEY_CHECK"}}\'',
    '',
    '# 3.5.3: MFA for privileged accounts',
    'aws configservice put-config-rule --config-rule \'{"ConfigRuleName": "root-account-mfa-enabled", "Source": {"Owner": "AWS", "SourceIdentifier": "ROOT_ACCOUNT_MFA_ENABLED"}}\'',
    'aws configservice put-config-rule --config-rule \'{"ConfigRuleName": "iam-user-mfa-enabled", "Source": {"Owner": "AWS", "SourceIdentifier": "IAM_USER_MFA_ENABLED"}}\'',
    '',
    '# 3.3.1: Audit logging',
    'aws configservice put-config-rule --config-rule \'{"ConfigRuleName": "cloudtrail-enabled", "Source": {"Owner": "AWS", "SourceIdentifier": "CLOUD_TRAIL_ENABLED"}}\'',
    'aws configservice put-config-rule --config-rule \'{"ConfigRuleName": "multi-region-cloudtrail", "Source": {"Owner": "AWS", "SourceIdentifier": "MULTI_REGION_CLOUD_TRAIL_ENABLED"}}\'',
    '',
    '# 3.13.16: Encryption at rest',
    'aws configservice put-config-rule --config-rule \'{"ConfigRuleName": "s3-default-encryption-kms", "Source": {"Owner": "AWS", "SourceIdentifier": "S3_DEFAULT_ENCRYPTION_KMS"}}\'',
    'aws configservice put-config-rule --config-rule \'{"ConfigRuleName": "rds-storage-encrypted", "Source": {"Owner": "AWS", "SourceIdentifier": "RDS_STORAGE_ENCRYPTED"}}\'',
    'aws configservice put-config-rule --config-rule \'{"ConfigRuleName": "ebs-encryption-by-default", "Source": {"Owner": "AWS", "SourceIdentifier": "EC2_EBS_ENCRYPTION_BY_DEFAULT"}}\'',
    '',
    '# 3.1.22: Prevent public access',
    'aws configservice put-config-rule --config-rule \'{"ConfigRuleName": "s3-bucket-public-read-prohibited", "Source": {"Owner": "AWS", "SourceIdentifier": "S3_BUCKET_PUBLIC_READ_PROHIBITED"}}\'',
    'aws configservice put-config-rule --config-rule \'{"ConfigRuleName": "s3-bucket-public-write-prohibited", "Source": {"Owner": "AWS", "SourceIdentifier": "S3_BUCKET_PUBLIC_WRITE_PROHIBITED"}}\'',
    ])

    db.h2('Step 3 \u2014 Check Rule Compliance')
    db.code_block([
    '# View compliance results for all rules',
    'aws configservice describe-compliance-by-config-rule \\',
    '    | jq \'.ComplianceByConfigRules[] | {ConfigRuleName, Compliance: .Compliance.ComplianceType}\'',
    '',
    '# Get details on non-compliant resources for a specific rule',
    'aws configservice get-compliance-details-by-config-rule \\',
    '    --config-rule-name s3-bucket-public-read-prohibited \\',
    '    | jq \'.EvaluationResults[] | {ResourceId: .EvaluationResultIdentifier.EvaluationResultQualifier.ResourceId, Compliance: .ComplianceType}\'',
    ])

    db.h2('AWS Config Rules to NIST 800-171 Mapping')
    db.add_table(
    ['Config Rule', 'NIST Requirement', 'Control Description'],
    [
    ['iam-root-access-key-check', '3.1.1', 'No root access keys exist'],
    ['root-account-mfa-enabled', '3.5.3', 'Root account has MFA'],
    ['iam-user-mfa-enabled', '3.5.3', 'All IAM users have MFA'],
    ['cloudtrail-enabled', '3.3.1', 'CloudTrail is active'],
    ['multi-region-cloudtrail', '3.3.1', 'CloudTrail covers all regions'],
    ['s3-default-encryption-kms', '3.13.16', 'S3 buckets have encryption'],
    ['rds-storage-encrypted', '3.13.16', 'RDS instances are encrypted'],
    ['ebs-encryption-by-default', '3.13.16', 'EBS default encryption is on'],
    ['s3-bucket-public-read-prohibited', '3.1.22', 'No public read on S3'],
    ['s3-bucket-public-write-prohibited', '3.1.22', 'No public write on S3'],
    ]
    )

    db.summary_list([
    'Enabled AWS Config with a configuration recorder tracking all resource types',
    'Deployed 10 managed Config rules mapped to specific NIST 800-171 requirements',
    'Checked compliance status and identified non-compliant resources',
    'Understood that Config rules run continuously\u2014compliance status updates automatically',
    ])

    # =====================================================================
    # SECTION 5: Gap Analysis
    # =====================================================================

    db.h1('5. Gap Analysis')
    db.para(
    'A gap analysis identifies NIST 800-171 requirements that are NOT currently '
    'met by your AWS architecture. Each gap needs a remediation plan.'
    )

    db.h2('Step 1 \u2014 Create the Gap Analysis Document')
    db.code_block([
    "cat << 'GAP_EOF' > ~/nist-800-171-gap-analysis.md",
    '# NIST 800-171 Gap Analysis',
    '## DataVault Corp - AWS Environment',
    '## Date: $(date +%Y-%m-%d)',
    '',
    '### Assessment Summary',
    '- Total requirements: 110',
    '- Fully met: 78',
    '- Partially met: 18',
    '- Not met (gaps): 14',
    '',
    '### Critical Gaps',
    '',
    '| Req | Description | Gap | Remediation | Priority |',
    '|-----|-------------|-----|-------------|----------|',
    '| 3.2.1 | Security awareness training | No training program | Implement annual security training (KnowBe4, SANS) | High |',
    '| 3.2.2 | Training on CUI handling | No CUI-specific training | Add CUI handling module to training program | High |',
    '| 3.3.4 | Alert on audit failure | No CloudTrail failure alerts | Create CloudWatch alarm for trail delivery | Medium |',
    '| 3.5.10 | Store passwords using approved hash | Default RDS auth | Use IAM DB auth or Secrets Manager rotation | Medium |',
    '| 3.7.5 | Require MFA for maintenance | No MFA on SSH | Implement AWS SSM Session Manager (replaces SSH) | High |',
    '| 3.9.1 | Screen individuals before access | No background checks | Implement HR screening process | High |',
    '| 3.12.1 | Periodically assess security controls | No assessment schedule | Schedule quarterly Security Hub reviews | Medium |',
    '| 3.13.11 | Employ FIPS-validated crypto | Standard TLS endpoints | Use FIPS endpoints for KMS, S3, IAM | High |',
    '| 3.14.1 | Identify and manage flaws | No vuln scanning | Enable AWS Inspector on all EC2 instances | High |',
    '',
    '### Remediation Timeline',
    '| Phase | Timeline | Actions |',
    '|-------|----------|---------|',
    '| Phase 1 (30 days) | Immediate | Enable Inspector, FIPS endpoints, CloudTrail alerts |',
    '| Phase 2 (60 days) | Short-term | Implement SSM Session Manager, IAM DB auth |',
    '| Phase 3 (90 days) | Medium-term | Security training program, screening process |',
    '| Phase 4 (Ongoing) | Continuous | Quarterly assessments, Config rule monitoring |',
    'GAP_EOF',
    '',
    'cat ~/nist-800-171-gap-analysis.md',
    ])

    db.h2('Step 2 \u2014 Remediate: CloudTrail Failure Alert (3.3.4)')
    db.code_block([
    '# Create SNS topic for security alerts',
    'aws sns create-topic --name datavault-security-alerts \\',
    '    --query TopicArn --output text',
    '',
    '# Subscribe your email (confirm the subscription from your inbox)',
    'TOPIC_ARN=$(aws sns list-topics --query "Topics[?contains(TopicArn, \'security-alerts\')].TopicArn" --output text)',
    'aws sns subscribe --topic-arn $TOPIC_ARN \\',
    '    --protocol email --notification-endpoint your-email@example.com',
    '',
    '# Create CloudWatch metric filter for CloudTrail delivery errors',
    'aws logs put-metric-filter \\',
    '    --log-group-name aws-cloudtrail-logs \\',
    '    --filter-name CloudTrailDeliveryFailure \\',
    '    --filter-pattern "{ $.errorCode = \"*\" && $.eventSource = \"cloudtrail.amazonaws.com\" }" \\',
    '    --metric-transformations \\',
    '        metricName=CloudTrailErrors,metricNamespace=DataVault/Security,metricValue=1',
    '',
    '# Create alarm',
    'aws cloudwatch put-metric-alarm \\',
    '    --alarm-name CloudTrailDeliveryFailure \\',
    '    --metric-name CloudTrailErrors \\',
    '    --namespace DataVault/Security \\',
    '    --statistic Sum \\',
    '    --period 300 \\',
    '    --threshold 1 \\',
    '    --comparison-operator GreaterThanOrEqualToThreshold \\',
    '    --evaluation-periods 1 \\',
    '    --alarm-actions $TOPIC_ARN',
    ])

    db.note('\U0001f512',
    'This alarm closes gap 3.3.4. If CloudTrail stops delivering logs (due to '
    'S3 bucket deletion, permission changes, or attacker tampering), you will be '
    'notified within 5 minutes.')

    db.summary_list([
    'Created a structured gap analysis document identifying 14 unmet NIST 800-171 requirements',
    'Prioritized gaps by severity and created a phased remediation timeline',
    'Remediated gap 3.3.4 by creating CloudWatch alarms for CloudTrail delivery failures',
    'Understood that organizational controls (training, screening) cannot be solved with technology alone',
    ])

    # =====================================================================
    # SECTION 6: System Security Plan
    # =====================================================================

    db.h1('6. System Security Plan (SSP) Template')
    db.para(
    'The SSP is the most important compliance document. It describes how each '
    'NIST 800-171 requirement is implemented, who is responsible, and what evidence exists.'
    )

    db.h2('Step 1 \u2014 Create the SSP Template')
    db.code_block([
    "cat << 'SSP_EOF' > ~/system-security-plan.md",
    '# System Security Plan (SSP)',
    '## DataVault Corp - AWS Production Environment',
    '',
    '### 1. System Information',
    '| Field | Value |',
    '|-------|-------|',
    '| System Name | DataVault Transaction Platform |',
    '| System Owner | CISO, DataVault Corp |',
    '| Authorization Boundary | AWS Account 123456789012, us-east-1 |',
    '| Data Classification | CUI (Controlled Unclassified Information) |',
    '| CMMC Target Level | Level 2 |',
    '| Last Assessment | YYYY-MM-DD |',
    '',
    '### 2. System Description',
    'The DataVault Transaction Platform processes financial transaction data',
    'for DoD subcontractor clients. The system runs on AWS commercial region',
    'us-east-1 with a three-tier VPC architecture (public/application/data).',
    '',
    '### 3. Control Implementation',
    '',
    '#### 3.1.1 - Limit System Access to Authorized Users',
    '- **Implementation Status:** Implemented',
    '- **Responsible Role:** Cloud Security Engineer',
    '- **Description:** Access is controlled via AWS IAM. All users are',
    '  assigned to groups with least-privilege policies. No shared accounts.',
    '  Root account has MFA enabled and no access keys.',
    '- **Evidence:**',
    '  - IAM user list: `aws iam list-users`',
    '  - Group policies: `aws iam list-attached-group-policies`',
    '  - Root MFA: `aws iam get-account-summary`',
    '',
    '#### 3.3.1 - Create and Retain Audit Records',
    '- **Implementation Status:** Implemented',
    '- **Responsible Role:** Cloud Security Engineer',
    '- **Description:** AWS CloudTrail is enabled with multi-region coverage',
    '  and log file validation. Logs are stored in an encrypted S3 bucket',
    '  with a retention policy of 365 days.',
    '- **Evidence:**',
    '  - Trail status: `aws cloudtrail get-trail-status --name datavault-trail`',
    '  - S3 encryption: `aws s3api get-bucket-encryption --bucket <trail-bucket>`',
    '',
    '#### 3.13.16 - Protect CUI at Rest',
    '- **Implementation Status:** Implemented',
    '- **Responsible Role:** Cloud Security Engineer',
    '- **Description:** All data at rest is encrypted using AES-256.',
    '  S3 uses SSE-KMS, RDS has storage encryption enabled, EBS default',
    '  encryption is enforced for the region.',
    '- **Evidence:**',
    '  - S3 encryption: Config rule s3-default-encryption-kms',
    '  - RDS encryption: Config rule rds-storage-encrypted',
    '  - EBS default: `aws ec2 get-ebs-encryption-by-default`',
    '',
    '### 4. Plan of Action and Milestones (POA&M)',
    '(See gap-analysis.md for current gaps and remediation timeline)',
    '',
    '### 5. Continuous Monitoring',
    '- AWS Security Hub: NIST 800-171 standard enabled',
    '- AWS Config: 10 managed rules mapped to NIST requirements',
    '- GuardDuty: Threat detection enabled',
    '- Review frequency: Quarterly by Cloud Security Engineer',
    'SSP_EOF',
    '',
    'cat ~/system-security-plan.md',
    ])

    db.note('\U0001f4cc',
    'A real SSP for CMMC Level 2 can be 100+ pages. This template shows the format '
    'for three example controls. In practice, you would document all 110 requirements. '
    'NIST provides an SSP template at csrc.nist.gov.')

    db.summary_list([
    'Created an SSP template with system information, control implementations, and evidence',
    'Documented three example controls with implementation details and CLI verification commands',
    'Included a POA&M reference for tracking remediation of gaps',
    'Established a continuous monitoring plan with quarterly reviews',
    ])

    # =====================================================================
    # SECTION 7: Vulnerability Scanning
    # =====================================================================

    db.h1('7. Vulnerability Scanning in Regulated Environments')
    db.para(
    'NIST 800-171 requirement 3.14.1 requires identifying and managing system flaws. '
    'AWS Inspector automates vulnerability scanning for EC2 instances and container images.'
    )

    db.h2('Step 1 \u2014 Enable AWS Inspector')
    db.code_block([
    '# Enable Inspector v2 (automatic scanning)',
    'aws inspector2 enable \\',
    '    --resource-types EC2 ECR LAMBDA',
    '',
    '# Verify Inspector is active',
    'aws inspector2 batch-get-account-status \\',
    '    | jq \'.accounts[] | {accountId, state: .state.status}\'',
    ])

    db.h2('Step 2 \u2014 View Vulnerability Findings')
    db.code_block([
    '# List critical and high findings',
    'aws inspector2 list-findings \\',
    '    --filter-criteria \'{"severity": [{"comparison": "EQUALS", "value": "CRITICAL"}, {"comparison": "EQUALS", "value": "HIGH"}]}\' \\',
    '    --max-results 10 \\',
    '    | jq \'.findings[] | {Title: .title, Severity: .severity, Resource: .resources[0].id, Remediation: .remediation.recommendation.text}\'',
    '',
    '# Get a coverage summary',
    'aws inspector2 list-coverage \\',
    '    | jq \'.coveredResources[] | {ResourceId: .resourceId, Type: .resourceType, Status: .scanStatus.statusCode}\'',
    ])

    db.h2('Step 3 \u2014 Remediation Workflow')
    db.add_table(
    ['Finding Type', 'Remediation', 'AWS Tool'],
    [
    ['OS package vulnerability', 'Apply security patches', 'SSM Patch Manager or apt upgrade'],
    ['Container image vulnerability', 'Rebuild image with updated base', 'ECR + CI/CD pipeline'],
    ['Network reachability', 'Tighten security groups/NACLs', 'VPC security group rules'],
    ['Code dependency vulnerability', 'Update dependencies', 'SBOM analysis (Module 6.3)'],
    ]
    )

    db.note('\U0001f4a1',
    'Inspector v2 automatically scans new EC2 instances and ECR images when pushed. '
    'Findings are sent to Security Hub for centralized visibility. In Module 6.2, you '
    'will integrate vulnerability scanning into CI/CD pipelines for shift-left security.')

    db.summary_list([
    'Enabled AWS Inspector v2 for automatic vulnerability scanning of EC2, ECR, and Lambda',
    'Queried critical and high findings with remediation recommendations',
    'Understood the remediation workflow: patch, rebuild, or tighten network controls',
    'Findings feed into Security Hub for centralized compliance tracking',
    ])

    # =====================================================================
    # SECTION 8: Verification
    # =====================================================================

    db.h1('8. Verification & Compliance Report')

    db.h2('Step 1 \u2014 Compliance Scorecard')
    db.code_block([
    "cat << 'SCORE_EOF' > ~/compliance-scorecard.sh",
    '#!/bin/bash',
    'echo "============================================="',
    'echo "  Module 3.3 - Compliance Scorecard"',
    'echo "  Date: $(date +%Y-%m-%d)"',
    'echo "============================================="',
    '',
    'PASS=0; FAIL=0; TOTAL=0',
    'check() { ((TOTAL++)); if [ "$2" = "PASS" ]; then echo "  [PASS] $1"; ((PASS++)); else echo "  [FAIL] $1"; ((FAIL++)); fi; }',
    '',
    'echo ""',
    'echo "--- Security Hub ---"',
    'SH=$(aws securityhub describe-hub 2>/dev/null | jq -r ".HubArn" 2>/dev/null)',
    'check "Security Hub enabled" "$([[ -n "$SH" && "$SH" != "null" ]] && echo PASS || echo FAIL)"',
    '',
    'echo ""',
    'echo "--- Config Rules ---"',
    'RULE_COUNT=$(aws configservice describe-config-rules 2>/dev/null | jq ".ConfigRules | length" 2>/dev/null)',
    'check "Config rules deployed (10+)" "$([[ "$RULE_COUNT" -ge 10 ]] && echo PASS || echo FAIL)"',
    '',
    'COMPLIANT=$(aws configservice describe-compliance-by-config-rule 2>/dev/null | jq "[.ComplianceByConfigRules[] | select(.Compliance.ComplianceType==\"COMPLIANT\")] | length" 2>/dev/null)',
    'check "Config rules compliant" "$([[ "$COMPLIANT" -ge 8 ]] && echo PASS || echo FAIL)"',
    '',
    'echo ""',
    'echo "--- Inspector ---"',
    'INSP=$(aws inspector2 batch-get-account-status 2>/dev/null | jq -r ".accounts[0].state.status" 2>/dev/null)',
    'check "Inspector enabled" "$([[ "$INSP" == "ENABLED" ]] && echo PASS || echo FAIL)"',
    '',
    'echo ""',
    'echo "--- Compliance Documents ---"',
    'check "Gap analysis exists" "$([[ -f ~/nist-800-171-gap-analysis.md ]] && echo PASS || echo FAIL)"',
    'check "SSP template exists" "$([[ -f ~/system-security-plan.md ]] && echo PASS || echo FAIL)"',
    '',
    'echo ""',
    'echo "--- CloudTrail Alerting (3.3.4) ---"',
    'ALARM=$(aws cloudwatch describe-alarms --alarm-names CloudTrailDeliveryFailure 2>/dev/null | jq -r ".MetricAlarms[0].AlarmName" 2>/dev/null)',
    'check "CloudTrail failure alarm" "$([[ "$ALARM" == "CloudTrailDeliveryFailure" ]] && echo PASS || echo FAIL)"',
    '',
    'echo ""',
    'echo "============================================="',
    'echo "  Results: $PASS/$TOTAL passed, $FAIL failed"',
    'echo "============================================="',
    'SCORE_EOF',
    '',
    'chmod +x ~/compliance-scorecard.sh',
    'bash ~/compliance-scorecard.sh',
    ])

    db.summary_list([
    'Ran a compliance scorecard verifying Security Hub, Config rules, Inspector, and documentation',
    'Confirmed gap remediation (CloudTrail alerting) is in place',
    'Produced a measurable compliance score for audit evidence',
    ])

    # =====================================================================
    # CLEANUP
    # =====================================================================

    db.h1('Cleanup')
    db.para('Delete Module 3.3 resources. Security Hub and Config incur ongoing charges.')

    db.code_block([
    '# Disable Security Hub',
    'aws securityhub disable-security-hub 2>/dev/null',
    '',
    '# Delete Config rules',
    'for rule in iam-root-access-key-check root-account-mfa-enabled iam-user-mfa-enabled \\',
    '    cloudtrail-enabled multi-region-cloudtrail s3-default-encryption-kms \\',
    '    rds-storage-encrypted ebs-encryption-by-default \\',
    '    s3-bucket-public-read-prohibited s3-bucket-public-write-prohibited; do',
    '    aws configservice delete-config-rule --config-rule-name $rule 2>/dev/null',
    'done',
    '',
    '# Stop Config recorder and delete delivery channel',
    'aws configservice stop-configuration-recorder --configuration-recorder-name default 2>/dev/null',
    'aws configservice delete-delivery-channel --delivery-channel-name default 2>/dev/null',
    'aws configservice delete-configuration-recorder --configuration-recorder-name default 2>/dev/null',
    '',
    '# Delete Config S3 bucket',
    'ACCOUNT_ID=$(aws sts get-caller-identity --query Account --output text)',
    'aws s3 rm "s3://datavault-config-${ACCOUNT_ID}" --recursive 2>/dev/null',
    'aws s3api delete-bucket --bucket "datavault-config-${ACCOUNT_ID}" 2>/dev/null',
    '',
    '# Delete Config IAM role',
    'aws iam detach-role-policy --role-name DataVaultConfigRole \\',
    '    --policy-arn arn:aws:iam::aws:policy/service-role/AWS_ConfigRole 2>/dev/null',
    'aws iam delete-role --role-name DataVaultConfigRole 2>/dev/null',
    '',
    '# Disable Inspector',
    'aws inspector2 disable --resource-types EC2 ECR LAMBDA 2>/dev/null',
    '',
    '# Delete CloudWatch alarm and SNS topic',
    'aws cloudwatch delete-alarms --alarm-names CloudTrailDeliveryFailure 2>/dev/null',
    'TOPIC_ARN=$(aws sns list-topics --query "Topics[?contains(TopicArn, \'security-alerts\')].TopicArn" --output text)',
    'aws sns delete-topic --topic-arn $TOPIC_ARN 2>/dev/null',
    '',
    '# Delete compliance documents',
    'rm -f ~/nist-800-171-gap-analysis.md ~/system-security-plan.md ~/compliance-scorecard.sh',
    '',
    'echo "Module 3.3 resources cleaned up."',
    ])

    # =====================================================================
    # BEST PRACTICE NOTES
    # =====================================================================

    db.h1('Best Practice Notes')

    db.numbered('1. Compliance is continuous: NIST 800-171 is not a one-time checklist. Use Security Hub and Config rules for continuous monitoring. Review quarterly.')
    db.numbered('2. Document everything: The SSP is your primary audit artifact. Every control must have an implementation description, responsible person, and evidence.')
    db.numbered('3. Automate compliance checks: Manual compliance reviews are error-prone and expensive. AWS Config rules, Security Hub standards, and Inspector automate 80% of technical controls.')
    db.numbered('4. Organizational controls require people: Training (3.2), personnel security (3.9), and incident response procedures (3.6) cannot be solved with AWS services alone. They require HR, management, and training programs.')
    db.numbered('5. FIPS is often the hardest control: Requirement 3.13.11 (FIPS-validated cryptography) requires using FIPS endpoints for all AWS API calls and FIPS-validated libraries in your application code.')
    db.numbered('6. GovCloud is not always required: Commercial AWS with FedRAMP Moderate meets most NIST 800-171 requirements. Only use GovCloud for FedRAMP High, ITAR, or specific contract requirements.')
    db.numbered('7. Gap analysis drives remediation: Prioritize gaps by risk impact, not by requirement number. Address critical gaps (MFA, encryption, logging) before lower-priority items.')

    db.add_table(
    ['Best Practice', 'Framework Reference', 'This Project Section'],
    [
    ['Continuous compliance monitoring', 'NIST 800-171 3.12.1', 'Section 3 (Security Hub), Section 4 (Config)'],
    ['Automated vulnerability scanning', 'NIST 800-171 3.14.1', 'Section 7 (Inspector)'],
    ['Audit log integrity', 'NIST 800-171 3.3.8', 'Section 5 (Gap Analysis remediation)'],
    ['System Security Plan', 'NIST 800-171 3.12.4', 'Section 6 (SSP Template)'],
    ['Risk-based prioritization', 'NIST CSF Identify function', 'Section 5 (Gap Analysis)'],
    ['Shared responsibility awareness', 'FedRAMP, AWS Well-Architected', 'Section 1 (Framework Overview)'],
    ]
    )

    # =====================================================================
    # PROJECT COMPLETE
    # =====================================================================

    db.h1('Project Complete')
    db.para('You have completed a comprehensive compliance assessment of your AWS environment:')
    db.bullet('Mapped all 14 NIST 800-171 control families to AWS services and configurations')
    db.bullet('Enabled AWS Security Hub with CIS and NIST 800-171 compliance standards')
    db.bullet('Deployed 10 AWS Config rules for automated, continuous compliance checking')
    db.bullet('Conducted a gap analysis identifying 14 unmet requirements with remediation plans')
    db.bullet('Created a System Security Plan (SSP) template with evidence documentation')
    db.bullet('Enabled AWS Inspector for automated vulnerability scanning')
    db.bullet('Remediated a critical gap (CloudTrail alerting for audit failure)')
    db.bullet('Built a compliance scorecard for measurable audit evidence')

    db.para(
    'These compliance skills apply directly to Module 4.1 (Terraform), where you '
    'will codify these security controls as infrastructure-as-code, and Module 4.2 '
    '(IaC Security Scanning), where you will scan Terraform for compliance violations '
    'before deployment.'
    )

    db.note('\U0001f4a1',
    'Next module: Module 4.1 \u2014 Terraform. You will write Terraform modules '
    'that codify the VPC, IAM, and encryption patterns from Modules 3.1\u20143.3, '
    'ensuring every deployment is compliant by default.')

    # =====================================================================
    # SAVE
    # =====================================================================


    # Save
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    db.save(
        os.path.join(base, 'docx', '4.3_Regulated-Cloud-Environments-Project.docx'),
        os.path.join(base, 'markdown', '4.3_Regulated-Cloud-Environments-Project.md'),
    )


if __name__ == '__main__':
    generate()
