"""
Generates Module 4.1 — Cloud Platform Foundations
Cybersecurity Engineer & Architect Training Protocol
"""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from docx_helper import DocumentBuilder


def generate():
    db = DocumentBuilder()

    db.add_title('Cloud Platform Foundations')
    db.para('Module 3.1 \u2014 AWS & GCP Core Services with Secure Configuration')
    db.para('')

    # ── Project Overview ─────────────────────────────────────────────────

    db.h1('Project Overview')

    db.h2('Scenario')
    db.para(
    'DataVault Corp is a financial services company migrating its customer-facing '
    'transaction platform from on-premises to the cloud. After a recent compliance '
    'audit flagged excessive IAM permissions and missing VPC segmentation, your '
    'manager has tasked you with deploying the application on AWS using a properly '
    'secured architecture\u2014and documenting how the same controls map to GCP and Azure.'
    )

    db.h2('Our Solution')
    db.para(
    'You will deploy a simple web application on AWS with a hardened VPC, least-privilege '
    'IAM policies, encrypted S3 storage, CloudTrail logging, and GuardDuty threat detection. '
    'Along the way, you will build reference tables mapping every AWS service to its GCP and '
    'Azure equivalent, ensuring you can apply these skills across any cloud provider.'
    )

    db.h2('About the Project')
    db.bullet('OS: Any (CLI-based \u2014 AWS CLI, gcloud SDK)')
    db.bullet('Environment: AWS Free Tier (hands-on), GCP/Azure (conceptual mapping)')
    db.bullet('Difficulty: Intermediate')
    db.bullet('Focus: IAM, VPC, compute, storage, logging, threat detection')
    db.bullet('Prerequisites: Module 2.1 (Core Networking), Module 2.2 (Network Security Controls)')

    db.h2('Steps To Be Performed')
    db.numbered('1. Cloud CLI Setup & Account Security \u2014 Install AWS CLI, configure MFA, secure root')
    db.numbered('2. IAM Foundations \u2014 Users, groups, roles, policies, least privilege')
    db.numbered('3. VPC Design & Network Segmentation \u2014 Multi-tier VPC with public/private subnets')
    db.numbered('4. Compute: EC2 with Security Hardening \u2014 Launch instances with security groups and key pairs')
    db.numbered('5. Storage: S3 with Encryption & Access Control \u2014 Bucket policies, versioning, server-side encryption')
    db.numbered('6. Database: RDS with Network Isolation \u2014 Deploy PostgreSQL in a private subnet')
    db.numbered('7. Serverless: Lambda with Least-Privilege Execution \u2014 Function with scoped IAM role')
    db.numbered('8. Logging & Monitoring: CloudTrail & GuardDuty \u2014 Audit trail and threat detection')
    db.numbered('9. Cross-Cloud Reference: GCP & Azure Mapping \u2014 Service equivalents and shared responsibility')
    db.numbered('10. Verification & Cost Review \u2014 End-to-end validation and cost audit')

    db.h2('Tools & Technologies Used')
    db.add_table(
    ['Tool / Technology', 'Purpose'],
    [
    ['AWS CLI v2', 'Command-line interface for all AWS service operations'],
    ['AWS IAM', 'Identity and access management (users, roles, policies)'],
    ['AWS VPC', 'Virtual Private Cloud with subnets, route tables, NACLs, security groups'],
    ['AWS EC2', 'Elastic Compute Cloud (virtual machines)'],
    ['AWS S3', 'Simple Storage Service (object storage with encryption)'],
    ['AWS RDS', 'Relational Database Service (managed PostgreSQL)'],
    ['AWS Lambda', 'Serverless compute (Functions as a Service)'],
    ['AWS CloudTrail', 'API call logging and audit trail'],
    ['AWS GuardDuty', 'Intelligent threat detection service'],
    ['jq', 'JSON parsing for CLI output processing'],
    ]
    )

    db.h2('Estimated Time & Cost')
    db.add_table(
    ['Item', 'Detail'],
    [
    ['Estimated Time', '3.5\u20144 hours'],
    ['Compute Cost', 'Free Tier eligible (t2.micro, 750 hrs/month)'],
    ['Cloud Cost', '$0\u2014$2 if all resources cleaned up within Free Tier limits'],
    ['Software', 'AWS CLI (free), jq (free)'],
    ]
    )

    db.h2('Architectural Diagram')
    db.code_block([
    '                    [ INTERNET ]',
    '                         |',
    '                   Internet Gateway',
    '                         |',
    '    +--------------------------------------------+',
    '    |              DataVault VPC                  |',
    '    |             10.0.0.0/16                     |',
    '    |                                            |',
    '    |   +------------------+  +----------------+ |',
    '    |   | Public Subnet    |  | Public Subnet  | |',
    '    |   | 10.0.1.0/24      |  | 10.0.2.0/24    | |',
    '    |   | (us-east-1a)     |  | (us-east-1b)   | |',
    '    |   | - EC2 Web Server |  | - NAT Gateway  | |',
    '    |   +------------------+  +----------------+ |',
    '    |                                            |',
    '    |   +------------------+  +----------------+ |',
    '    |   | Private Subnet   |  | Private Subnet | |',
    '    |   | 10.0.3.0/24      |  | 10.0.4.0/24    | |',
    '    |   | (us-east-1a)     |  | (us-east-1b)   | |',
    '    |   | - RDS Primary    |  | - RDS Standby  | |',
    '    |   | - Lambda         |  |                | |',
    '    |   +------------------+  +----------------+ |',
    '    +--------------------------------------------+',
    '                         |',
    '              CloudTrail -> S3 (encrypted)',
    '              GuardDuty  -> Findings',
    ])

    db.h2('Final Result')
    db.para(
    'A production-grade AWS deployment with a multi-tier VPC, least-privilege IAM, '
    'encrypted storage, isolated database, serverless functions, full audit logging, '
    'and threat detection\u2014plus a cross-cloud reference mapping all services to GCP and Azure.'
    )

    # =====================================================================
    # SECTION 1: Cloud CLI Setup & Account Security
    # =====================================================================

    db.h1('1. Cloud CLI Setup & Account Security')
    db.para(
    'Before deploying any infrastructure, you must secure the AWS account itself. '
    'The root account is the highest-privilege identity and must be protected with MFA.'
    )

    db.h2('Step 1 \u2014 Install the AWS CLI')
    db.code_block([
    '# Install AWS CLI v2 on Ubuntu',
    'curl "https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip" -o "awscliv2.zip"',
    'unzip awscliv2.zip',
    'sudo ./aws/install',
    '',
    '# Verify installation',
    'aws --version',
    '# Expected: aws-cli/2.x.x ...',
    '',
    '# Install jq for JSON parsing',
    'sudo apt install -y jq',
    ])

    db.h2('Step 2 \u2014 Configure AWS CLI Credentials')
    db.code_block([
    '# Configure with your IAM user access key (NOT root credentials)',
    'aws configure',
    '# AWS Access Key ID: <your-access-key>',
    '# AWS Secret Access Key: <your-secret-key>',
    '# Default region name: us-east-1',
    '# Default output format: json',
    '',
    '# Verify connectivity',
    'aws sts get-caller-identity',
    '# Should return your IAM user ARN, not root',
    ])

    db.note('\U0001f512',
    'Never use root credentials for daily operations. Create an IAM user with '
    'AdministratorAccess for this lab, then switch to least-privilege roles as '
    'you build the infrastructure.')

    db.h2('Step 3 \u2014 Secure the Root Account')
    db.code_block([
    '# Check if MFA is enabled on root (via console or CLI)',
    'aws iam get-account-summary | jq \'.SummaryMap.AccountMFAEnabled\'',
    '# Expected: 1 (MFA enabled)',
    '',
    '# List any root access keys (should be NONE)',
    'aws iam get-account-summary | jq \'.SummaryMap.AccountAccessKeysPresent\'',
    '# Expected: 0 (no root access keys)',
    ])

    db.h2('AWS Account Security Checklist')
    db.add_table(
    ['Control', 'Status', 'How to Verify'],
    [
    ['Root MFA enabled', 'Required', 'Console: IAM > Dashboard > Security Status'],
    ['Root access keys deleted', 'Required', 'aws iam get-account-summary'],
    ['IAM password policy set', 'Required', 'aws iam get-account-password-policy'],
    ['CloudTrail enabled', 'Required', 'aws cloudtrail describe-trails'],
    ['Billing alerts configured', 'Recommended', 'Console: Billing > Budgets'],
    ]
    )

    db.h2('Shared Responsibility Model')
    db.para('Understanding who secures what is fundamental to cloud security:')
    db.add_table(
    ['Layer', 'Customer Responsibility', 'Cloud Provider Responsibility'],
    [
    ['Data', 'Encryption, classification, access control', 'Storage durability, availability'],
    ['Application', 'Code security, patching, auth', 'N/A (customer-managed)'],
    ['OS / Runtime', 'Patching, hardening, config', 'Hypervisor, host OS (for managed services)'],
    ['Network', 'Security groups, NACLs, TLS', 'Physical network, DDoS protection'],
    ['Infrastructure', 'VPC design, IAM', 'Data centers, hardware, power, cooling'],
    ]
    )

    db.note('\U0001f4cc',
    'The shared responsibility model shifts based on service type: with EC2 (IaaS) '
    'you manage the OS; with RDS (PaaS) AWS manages patching; with Lambda (FaaS) '
    'you only manage your code and IAM.')

    db.summary_list([
    'Installed AWS CLI v2 and configured credentials with a non-root IAM user',
    'Verified root account security: MFA enabled, no root access keys',
    'Understood the shared responsibility model and how it shifts by service type',
    'Established the security baseline before deploying any infrastructure',
    ])

    # =====================================================================
    # SECTION 2: IAM Foundations
    # =====================================================================

    db.h1('2. IAM Foundations')
    db.para(
    'AWS Identity and Access Management (IAM) controls who can do what in your '
    'account. Misconfigured IAM is the #1 cause of cloud breaches\u2014every '
    'permission you grant is attack surface.'
    )

    db.h2('IAM Concepts')
    db.add_table(
    ['Concept', 'Description', 'Security Principle'],
    [
    ['User', 'Human identity with long-term credentials', 'Minimize; prefer federated identity'],
    ['Group', 'Collection of users sharing permissions', 'Assign policies to groups, not users'],
    ['Role', 'Temporary identity assumed by services or users', 'Use for EC2, Lambda, cross-account access'],
    ['Policy', 'JSON document defining permissions', 'Follow least privilege; deny by default'],
    ['MFA', 'Multi-factor authentication', 'Require for all human users and privilege escalation'],
    ]
    )

    db.h2('Step 1 \u2014 Create an IAM Group with Limited Permissions')
    db.code_block([
    '# Create a group for DataVault developers',
    'aws iam create-group --group-name datavault-developers',
    '',
    '# Create a custom policy: read-only EC2 + S3, no IAM changes',
    "cat > /tmp/dev-policy.json << 'EOF'",
    '{',
    '    "Version": "2012-10-17",',
    '    "Statement": [',
    '        {',
    '            "Sid": "EC2ReadOnly",',
    '            "Effect": "Allow",',
    '            "Action": [',
    '                "ec2:Describe*",',
    '                "ec2:Get*"',
    '            ],',
    '            "Resource": "*"',
    '        },',
    '        {',
    '            "Sid": "S3ReadOnly",',
    '            "Effect": "Allow",',
    '            "Action": [',
    '                "s3:GetObject",',
    '                "s3:ListBucket"',
    '            ],',
    '            "Resource": [',
    '                "arn:aws:s3:::datavault-*",',
    '                "arn:aws:s3:::datavault-*/*"',
    '            ]',
    '        },',
    '        {',
    '            "Sid": "DenyIAMChanges",',
    '            "Effect": "Deny",',
    '            "Action": "iam:*",',
    '            "Resource": "*"',
    '        }',
    '    ]',
    '}',
    'EOF',
    '',
    '# Create the policy',
    'aws iam create-policy \\',
    '    --policy-name DataVaultDevReadOnly \\',
    '    --policy-document file:///tmp/dev-policy.json',
    '',
    '# Attach the policy to the group (use your account ID)',
    'ACCOUNT_ID=$(aws sts get-caller-identity --query Account --output text)',
    'aws iam attach-group-policy \\',
    '    --group-name datavault-developers \\',
    '    --policy-arn "arn:aws:iam::${ACCOUNT_ID}:policy/DataVaultDevReadOnly"',
    ])

    db.note('\U0001f512',
    'The explicit Deny on iam:* prevents privilege escalation. Even if another '
    'policy grants broader access, Deny always wins in AWS IAM policy evaluation.')

    db.h2('Step 2 \u2014 Create an IAM User and Add to Group')
    db.code_block([
    '# Create a lab user',
    'aws iam create-user --user-name datavault-dev01',
    '',
    '# Add to the developers group',
    'aws iam add-user-to-group \\',
    '    --user-name datavault-dev01 \\',
    '    --group-name datavault-developers',
    '',
    '# Create access keys for CLI access',
    'aws iam create-access-key --user-name datavault-dev01 | jq .',
    '# SAVE the AccessKeyId and SecretAccessKey securely',
    '',
    '# Require MFA (create a virtual MFA device)',
    'aws iam create-virtual-mfa-device \\',
    '    --virtual-mfa-device-name datavault-dev01-mfa \\',
    '    --outfile /tmp/mfa-qr.png \\',
    '    --bootstrap-method QRCodePNG',
    ])

    db.h2('Step 3 \u2014 Create an IAM Role for EC2')
    db.code_block([
    '# Create a trust policy allowing EC2 to assume this role',
    "cat > /tmp/ec2-trust-policy.json << 'EOF'",
    '{',
    '    "Version": "2012-10-17",',
    '    "Statement": [',
    '        {',
    '            "Effect": "Allow",',
    '            "Principal": { "Service": "ec2.amazonaws.com" },',
    '            "Action": "sts:AssumeRole"',
    '        }',
    '    ]',
    '}',
    'EOF',
    '',
    '# Create the role',
    'aws iam create-role \\',
    '    --role-name DataVaultWebServerRole \\',
    '    --assume-role-policy-document file:///tmp/ec2-trust-policy.json',
    '',
    '# Attach a policy: allow the web server to read from S3 and write to CloudWatch',
    "cat > /tmp/webserver-policy.json << 'EOF'",
    '{',
    '    "Version": "2012-10-17",',
    '    "Statement": [',
    '        {',
    '            "Sid": "S3ReadApp",',
    '            "Effect": "Allow",',
    '            "Action": ["s3:GetObject"],',
    '            "Resource": "arn:aws:s3:::datavault-app-assets/*"',
    '        },',
    '        {',
    '            "Sid": "CloudWatchLogs",',
    '            "Effect": "Allow",',
    '            "Action": [',
    '                "logs:CreateLogGroup",',
    '                "logs:CreateLogStream",',
    '                "logs:PutLogEvents"',
    '            ],',
    '            "Resource": "arn:aws:logs:*:*:log-group:/datavault/*"',
    '        }',
    '    ]',
    '}',
    'EOF',
    '',
    'ACCOUNT_ID=$(aws sts get-caller-identity --query Account --output text)',
    'aws iam put-role-policy \\',
    '    --role-name DataVaultWebServerRole \\',
    '    --policy-name WebServerPermissions \\',
    '    --policy-document file:///tmp/webserver-policy.json',
    '',
    '# Create an instance profile (required to attach role to EC2)',
    'aws iam create-instance-profile \\',
    '    --instance-profile-name DataVaultWebServerProfile',
    'aws iam add-role-to-instance-profile \\',
    '    --instance-profile-name DataVaultWebServerProfile \\',
    '    --role-name DataVaultWebServerRole',
    ])

    db.note('\U0001f4cc',
    'IAM roles are always preferred over access keys for services. Roles provide '
    'temporary credentials that auto-rotate, eliminating the risk of long-lived '
    'secrets being leaked in code or logs.')

    db.h2('Step 4 \u2014 Verify IAM Configuration')
    db.code_block([
    '# List users in the developers group',
    'aws iam get-group --group-name datavault-developers | jq \'.Users[].UserName\'',
    '',
    '# List policies attached to the group',
    'aws iam list-attached-group-policies --group-name datavault-developers | jq .',
    '',
    '# Verify the EC2 role',
    'aws iam get-role --role-name DataVaultWebServerRole | jq \'.Role.Arn\'',
    '',
    '# Test least privilege: the dev user should NOT be able to create IAM users',
    '# (Switch to dev01 credentials first, or use --profile)',
    '# aws iam create-user --user-name test-escalation  # Expected: AccessDenied',
    ])

    db.summary_list([
    'Created an IAM group with a custom policy enforcing read-only access and IAM denial',
    'Created a lab user with MFA and added to the restricted group',
    'Built an IAM role for EC2 with scoped S3 read and CloudWatch write permissions',
    'Verified that explicit Deny prevents privilege escalation',
    'Used instance profiles instead of access keys for service authentication',
    ])

    # =====================================================================
    # SECTION 3: VPC Design & Network Segmentation
    # =====================================================================

    db.h1('3. VPC Design & Network Segmentation')
    db.para(
    'A VPC (Virtual Private Cloud) is your isolated network in AWS. Proper VPC design '
    'is the cloud equivalent of the DMZ architecture you built in Module 2.2\u2014public '
    'subnets for internet-facing services, private subnets for databases and internal apps.'
    )

    db.h2('Step 1 \u2014 Create the VPC')
    db.code_block([
    '# Create the DataVault VPC',
    'VPC_ID=$(aws ec2 create-vpc \\',
    '    --cidr-block 10.0.0.0/16 \\',
    '    --tag-specifications "ResourceType=vpc,Tags=[{Key=Name,Value=datavault-vpc}]" \\',
    '    --query Vpc.VpcId --output text)',
    'echo "VPC ID: $VPC_ID"',
    '',
    '# Enable DNS support and hostnames',
    'aws ec2 modify-vpc-attribute --vpc-id $VPC_ID --enable-dns-support',
    'aws ec2 modify-vpc-attribute --vpc-id $VPC_ID --enable-dns-hostnames',
    ])

    db.h2('Step 2 \u2014 Create Subnets (Public and Private)')
    db.code_block([
    '# Public subnet in AZ-a (web servers)',
    'PUB_SUB_A=$(aws ec2 create-subnet \\',
    '    --vpc-id $VPC_ID \\',
    '    --cidr-block 10.0.1.0/24 \\',
    '    --availability-zone us-east-1a \\',
    '    --tag-specifications "ResourceType=subnet,Tags=[{Key=Name,Value=datavault-public-a}]" \\',
    '    --query Subnet.SubnetId --output text)',
    '',
    '# Public subnet in AZ-b (NAT gateway)',
    'PUB_SUB_B=$(aws ec2 create-subnet \\',
    '    --vpc-id $VPC_ID \\',
    '    --cidr-block 10.0.2.0/24 \\',
    '    --availability-zone us-east-1b \\',
    '    --tag-specifications "ResourceType=subnet,Tags=[{Key=Name,Value=datavault-public-b}]" \\',
    '    --query Subnet.SubnetId --output text)',
    '',
    '# Private subnet in AZ-a (database, Lambda)',
    'PRIV_SUB_A=$(aws ec2 create-subnet \\',
    '    --vpc-id $VPC_ID \\',
    '    --cidr-block 10.0.3.0/24 \\',
    '    --availability-zone us-east-1a \\',
    '    --tag-specifications "ResourceType=subnet,Tags=[{Key=Name,Value=datavault-private-a}]" \\',
    '    --query Subnet.SubnetId --output text)',
    '',
    '# Private subnet in AZ-b (database standby)',
    'PRIV_SUB_B=$(aws ec2 create-subnet \\',
    '    --vpc-id $VPC_ID \\',
    '    --cidr-block 10.0.4.0/24 \\',
    '    --availability-zone us-east-1b \\',
    '    --tag-specifications "ResourceType=subnet,Tags=[{Key=Name,Value=datavault-private-b}]" \\',
    '    --query Subnet.SubnetId --output text)',
    '',
    'echo "Public A: $PUB_SUB_A  Public B: $PUB_SUB_B"',
    'echo "Private A: $PRIV_SUB_A  Private B: $PRIV_SUB_B"',
    ])

    db.h2('Step 3 \u2014 Create Internet Gateway and NAT Gateway')
    db.code_block([
    '# Create and attach Internet Gateway',
    'IGW_ID=$(aws ec2 create-internet-gateway \\',
    '    --tag-specifications "ResourceType=internet-gateway,Tags=[{Key=Name,Value=datavault-igw}]" \\',
    '    --query InternetGateway.InternetGatewayId --output text)',
    'aws ec2 attach-internet-gateway --internet-gateway-id $IGW_ID --vpc-id $VPC_ID',
    '',
    '# Allocate Elastic IP for NAT Gateway',
    'EIP_ALLOC=$(aws ec2 allocate-address --domain vpc \\',
    '    --query AllocationId --output text)',
    '',
    '# Create NAT Gateway in public subnet B',
    'NAT_ID=$(aws ec2 create-nat-gateway \\',
    '    --subnet-id $PUB_SUB_B \\',
    '    --allocation-id $EIP_ALLOC \\',
    '    --tag-specifications "ResourceType=natgateway,Tags=[{Key=Name,Value=datavault-nat}]" \\',
    '    --query NatGateway.NatGatewayId --output text)',
    'echo "NAT Gateway: $NAT_ID (wait ~2 min for it to become available)"',
    '',
    '# Wait for NAT Gateway to be available',
    'aws ec2 wait nat-gateway-available --nat-gateway-ids $NAT_ID',
    ])

    db.h2('Step 4 \u2014 Configure Route Tables')
    db.code_block([
    '# Create public route table',
    'PUB_RT=$(aws ec2 create-route-table --vpc-id $VPC_ID \\',
    '    --tag-specifications "ResourceType=route-table,Tags=[{Key=Name,Value=datavault-public-rt}]" \\',
    '    --query RouteTable.RouteTableId --output text)',
    '',
    '# Add default route to Internet Gateway',
    'aws ec2 create-route --route-table-id $PUB_RT \\',
    '    --destination-cidr-block 0.0.0.0/0 --gateway-id $IGW_ID',
    '',
    '# Associate public subnets with public route table',
    'aws ec2 associate-route-table --route-table-id $PUB_RT --subnet-id $PUB_SUB_A',
    'aws ec2 associate-route-table --route-table-id $PUB_RT --subnet-id $PUB_SUB_B',
    '',
    '# Create private route table',
    'PRIV_RT=$(aws ec2 create-route-table --vpc-id $VPC_ID \\',
    '    --tag-specifications "ResourceType=route-table,Tags=[{Key=Name,Value=datavault-private-rt}]" \\',
    '    --query RouteTable.RouteTableId --output text)',
    '',
    '# Add default route to NAT Gateway (allows private subnet outbound)',
    'aws ec2 create-route --route-table-id $PRIV_RT \\',
    '    --destination-cidr-block 0.0.0.0/0 --nat-gateway-id $NAT_ID',
    '',
    '# Associate private subnets with private route table',
    'aws ec2 associate-route-table --route-table-id $PRIV_RT --subnet-id $PRIV_SUB_A',
    'aws ec2 associate-route-table --route-table-id $PRIV_RT --subnet-id $PRIV_SUB_B',
    ])

    db.note('\U0001f4cc',
    'The NAT Gateway allows private subnet resources to reach the internet '
    '(for updates, API calls) without being directly accessible from the internet. '
    'This mirrors the DMZ\u2192External rule from Module 2.2.')

    db.h2('Step 5 \u2014 Create Security Groups')
    db.code_block([
    '# Web server security group (public subnet)',
    'WEB_SG=$(aws ec2 create-security-group \\',
    '    --group-name datavault-web-sg \\',
    '    --description "Web server - HTTP/HTTPS from internet, SSH from admin" \\',
    '    --vpc-id $VPC_ID \\',
    '    --query GroupId --output text)',
    '',
    '# Allow HTTP and HTTPS from anywhere',
    'aws ec2 authorize-security-group-ingress --group-id $WEB_SG \\',
    '    --protocol tcp --port 80 --cidr 0.0.0.0/0',
    'aws ec2 authorize-security-group-ingress --group-id $WEB_SG \\',
    '    --protocol tcp --port 443 --cidr 0.0.0.0/0',
    '',
    '# Allow SSH from your IP only',
    'MY_IP=$(curl -s https://checkip.amazonaws.com)',
    'aws ec2 authorize-security-group-ingress --group-id $WEB_SG \\',
    '    --protocol tcp --port 22 --cidr "${MY_IP}/32"',
    '',
    '# Database security group (private subnet)',
    'DB_SG=$(aws ec2 create-security-group \\',
    '    --group-name datavault-db-sg \\',
    '    --description "Database - PostgreSQL from web servers only" \\',
    '    --vpc-id $VPC_ID \\',
    '    --query GroupId --output text)',
    '',
    '# Allow PostgreSQL ONLY from the web server security group',
    'aws ec2 authorize-security-group-ingress --group-id $DB_SG \\',
    '    --protocol tcp --port 5432 --source-group $WEB_SG',
    '',
    'echo "Web SG: $WEB_SG  DB SG: $DB_SG"',
    ])

    db.note('\U0001f512',
    'The database security group references the web server security group as its '
    'source\u2014not a CIDR block. This means only instances in the web SG can '
    'reach the database, regardless of their IP address. This is microsegmentation.')

    db.h2('VPC vs Module 2.2 DMZ Comparison')
    db.add_table(
    ['Module 2.2 Concept', 'AWS VPC Equivalent', 'Key Difference'],
    [
    ['External zone (ns-external)', 'Internet (via IGW)', 'AWS handles the gateway infrastructure'],
    ['DMZ zone (ns-dmz)', 'Public subnet', 'Instances get public IPs, protected by SG'],
    ['Internal zone (ns-internal)', 'Private subnet', 'No internet-routable IPs, NAT for outbound'],
    ['iptables FORWARD rules', 'Security Groups + NACLs', 'SGs are stateful, NACLs are stateless'],
    ['nftables zone policy', 'NACL rules per subnet', 'NACLs evaluated before SGs'],
    ['veth pairs + routing', 'VPC route tables', 'Managed by AWS, no manual interface config'],
    ]
    )

    db.summary_list([
    'Created a VPC with 4 subnets across 2 AZs (high availability)',
    'Configured Internet Gateway for public subnets, NAT Gateway for private subnet outbound',
    'Built security groups implementing least-privilege network access (SG-to-SG references)',
    'Mapped Module 2.2 DMZ architecture concepts to AWS VPC equivalents',
    ])

    # =====================================================================
    # SECTION 4: Compute (EC2)
    # =====================================================================

    db.h1('4. Compute: EC2 with Security Hardening')
    db.para(
    'EC2 instances are virtual machines in your VPC. Security hardening includes '
    'using key pairs (no passwords), assigning IAM roles, and configuring security groups.'
    )

    db.h2('Step 1 \u2014 Create a Key Pair')
    db.code_block([
    '# Create an SSH key pair',
    'aws ec2 create-key-pair \\',
    '    --key-name datavault-key \\',
    '    --query "KeyMaterial" \\',
    '    --output text > ~/datavault-key.pem',
    '',
    '# Set restrictive permissions',
    'chmod 400 ~/datavault-key.pem',
    ])

    db.h2('Step 2 \u2014 Launch an EC2 Instance')
    db.code_block([
    '# Find the latest Ubuntu 22.04 AMI',
    'AMI_ID=$(aws ec2 describe-images \\',
    '    --owners 099720109477 \\',
    '    --filters "Name=name,Values=ubuntu/images/hvm-ssd/ubuntu-jammy-22.04-amd64-server-*" \\',
    '    --query "Images | sort_by(@, &CreationDate) | [-1].ImageId" \\',
    '    --output text)',
    'echo "AMI: $AMI_ID"',
    '',
    '# Launch the instance',
    'INSTANCE_ID=$(aws ec2 run-instances \\',
    '    --image-id $AMI_ID \\',
    '    --instance-type t2.micro \\',
    '    --key-name datavault-key \\',
    '    --security-group-ids $WEB_SG \\',
    '    --subnet-id $PUB_SUB_A \\',
    '    --iam-instance-profile Name=DataVaultWebServerProfile \\',
    '    --associate-public-ip-address \\',
    '    --tag-specifications "ResourceType=instance,Tags=[{Key=Name,Value=datavault-web}]" \\',
    '    --query "Instances[0].InstanceId" --output text)',
    'echo "Instance: $INSTANCE_ID"',
    '',
    '# Wait for the instance to be running',
    'aws ec2 wait instance-running --instance-ids $INSTANCE_ID',
    '',
    '# Get the public IP',
    'PUB_IP=$(aws ec2 describe-instances --instance-ids $INSTANCE_ID \\',
    '    --query "Reservations[0].Instances[0].PublicIpAddress" --output text)',
    'echo "Public IP: $PUB_IP"',
    ])

    db.h2('Step 3 \u2014 Verify Security Configuration')
    db.code_block([
    '# SSH into the instance',
    'ssh -i ~/datavault-key.pem ubuntu@$PUB_IP',
    '',
    '# Once connected, verify the IAM role is attached (no hardcoded credentials)',
    'curl -s http://169.254.169.254/latest/meta-data/iam/security-credentials/',
    '# Expected: DataVaultWebServerRole',
    '',
    '# Verify the instance can read S3 (via role, not access keys)',
    'aws s3 ls 2>/dev/null || echo "S3 access via role works (or no buckets yet)"',
    '',
    '# Verify the instance CANNOT modify IAM (least privilege)',
    'aws iam list-users 2>&1 | head -5',
    '# Expected: AccessDenied',
    '',
    '# Exit the instance',
    'exit',
    ])

    db.note('\U0001f4cc',
    'The instance metadata service (169.254.169.254) provides temporary credentials '
    'from the IAM role. IMDSv2 (token-required) should be enforced in production to '
    'prevent SSRF-based credential theft.')

    db.summary_list([
    'Launched an EC2 instance with an IAM role (no hardcoded credentials)',
    'Used key-pair authentication (no passwords)',
    'Verified least privilege: instance can read S3 but cannot modify IAM',
    'Placed the instance in a public subnet with a restrictive security group',
    ])

    # =====================================================================
    # SECTION 5: Storage (S3)
    # =====================================================================

    db.h1('5. Storage: S3 with Encryption & Access Control')
    db.para(
    'S3 (Simple Storage Service) is object storage. Misconfigured S3 buckets are '
    'one of the most common causes of cloud data breaches. Every bucket must have '
    'encryption, versioning, and explicit access controls.'
    )

    db.h2('Step 1 \u2014 Create an Encrypted S3 Bucket')
    db.code_block([
    '# Create bucket with a unique name (use your account ID)',
    'ACCOUNT_ID=$(aws sts get-caller-identity --query Account --output text)',
    'BUCKET_NAME="datavault-app-assets-${ACCOUNT_ID}"',
    '',
    'aws s3api create-bucket \\',
    '    --bucket $BUCKET_NAME \\',
    '    --region us-east-1',
    '',
    '# Enable server-side encryption (AES-256 by default)',
    'aws s3api put-bucket-encryption \\',
    '    --bucket $BUCKET_NAME \\',
    '    --server-side-encryption-configuration \'{',
    '        "Rules": [{',
    '            "ApplyServerSideEncryptionByDefault": {',
    '                "SSEAlgorithm": "AES256"',
    '            },',
    '            "BucketKeyEnabled": true',
    '        }]',
    '    }\'',
    '',
    '# Enable versioning (protects against accidental deletion)',
    'aws s3api put-bucket-versioning \\',
    '    --bucket $BUCKET_NAME \\',
    '    --versioning-configuration Status=Enabled',
    ])

    db.h2('Step 2 \u2014 Block Public Access')
    db.code_block([
    '# Block ALL public access (defense in depth)',
    'aws s3api put-public-access-block \\',
    '    --bucket $BUCKET_NAME \\',
    '    --public-access-block-configuration \\',
    '        BlockPublicAcls=true,IgnorePublicAcls=true,BlockPublicPolicy=true,RestrictPublicBuckets=true',
    '',
    '# Verify public access block',
    'aws s3api get-public-access-block --bucket $BUCKET_NAME | jq .',
    ])

    db.note('\U0001f512',
    'Always enable the S3 Block Public Access setting at both the account and '
    'bucket level. This prevents accidental exposure even if someone applies a '
    'permissive bucket policy.')

    db.h2('Step 3 \u2014 Add a Bucket Policy')
    db.code_block([
    '# Bucket policy: only allow access from our VPC',
    "cat > /tmp/bucket-policy.json << EOF",
    '{',
    '    "Version": "2012-10-17",',
    '    "Statement": [',
    '        {',
    '            "Sid": "DenyNonVPCAccess",',
    '            "Effect": "Deny",',
    '            "Principal": "*",',
    '            "Action": "s3:*",',
    '            "Resource": [',
    '                "arn:aws:s3:::${BUCKET_NAME}",',
    '                "arn:aws:s3:::${BUCKET_NAME}/*"',
    '            ],',
    '            "Condition": {',
    '                "StringNotEquals": {',
    '                    "aws:sourceVpc": "${VPC_ID}"',
    '                }',
    '            }',
    '        }',
    '    ]',
    '}',
    'EOF',
    '',
    '# Apply the bucket policy',
    'aws s3api put-bucket-policy --bucket $BUCKET_NAME \\',
    '    --policy file:///tmp/bucket-policy.json',
    ])

    db.h2('Step 4 \u2014 Test S3 Access')
    db.code_block([
    '# Upload a test file',
    'echo "DataVault test data" > /tmp/test-data.txt',
    'aws s3 cp /tmp/test-data.txt s3://$BUCKET_NAME/test-data.txt',
    '',
    '# Verify encryption',
    'aws s3api head-object --bucket $BUCKET_NAME --key test-data.txt \\',
    '    | jq \'.ServerSideEncryption\'',
    '# Expected: "AES256"',
    '',
    '# Verify versioning',
    'aws s3api list-object-versions --bucket $BUCKET_NAME \\',
    '    | jq \'.Versions[].VersionId\'',
    ])

    db.h2('S3 Security Checklist')
    db.add_table(
    ['Control', 'Setting', 'Why It Matters'],
    [
    ['Server-side encryption', 'AES-256 or KMS', 'Protects data at rest'],
    ['Block public access', 'All four settings enabled', 'Prevents accidental exposure'],
    ['Versioning', 'Enabled', 'Protects against deletion and ransomware'],
    ['Bucket policy', 'Restrict to VPC/account', 'Limits who can access the data'],
    ['Access logging', 'Enabled to a separate bucket', 'Audit trail for compliance'],
    ['Lifecycle rules', 'Transition to Glacier after 90 days', 'Cost optimization'],
    ]
    )

    db.summary_list([
    'Created an S3 bucket with AES-256 server-side encryption enabled by default',
    'Enabled versioning to protect against accidental deletion',
    'Blocked all public access at the bucket level',
    'Applied a bucket policy restricting access to the VPC',
    'Verified encryption is applied to uploaded objects',
    ])

    # =====================================================================
    # SECTION 6: Database (RDS)
    # =====================================================================

    db.h1('6. Database: RDS with Network Isolation')
    db.para(
    'RDS (Relational Database Service) is a managed database. Placing it in a '
    'private subnet with a restrictive security group ensures it is never directly '
    'accessible from the internet.'
    )

    db.h2('Step 1 \u2014 Create a DB Subnet Group')
    db.code_block([
    '# RDS requires subnets in at least 2 AZs',
    'aws rds create-db-subnet-group \\',
    '    --db-subnet-group-name datavault-db-subnets \\',
    '    --db-subnet-group-description "Private subnets for DataVault RDS" \\',
    '    --subnet-ids $PRIV_SUB_A $PRIV_SUB_B',
    ])

    db.h2('Step 2 \u2014 Launch a PostgreSQL RDS Instance')
    db.code_block([
    '# Create the RDS instance (Free Tier eligible)',
    'aws rds create-db-instance \\',
    '    --db-instance-identifier datavault-db \\',
    '    --db-instance-class db.t3.micro \\',
    '    --engine postgres \\',
    '    --engine-version 15 \\',
    '    --master-username dvadmin \\',
    '    --master-user-password "DataVault-Secure-2024!" \\',
    '    --allocated-storage 20 \\',
    '    --storage-encrypted \\',
    '    --db-subnet-group-name datavault-db-subnets \\',
    '    --vpc-security-group-ids $DB_SG \\',
    '    --no-publicly-accessible \\',
    '    --backup-retention-period 7 \\',
    '    --multi-az false \\',
    '    --tags Key=Name,Value=datavault-db',
    '',
    '# Wait for the database to be available (~5-10 minutes)',
    'echo "Waiting for RDS instance to become available..."',
    'aws rds wait db-instance-available --db-instance-identifier datavault-db',
    '',
    '# Get the endpoint',
    'DB_ENDPOINT=$(aws rds describe-db-instances \\',
    '    --db-instance-identifier datavault-db \\',
    '    --query "DBInstances[0].Endpoint.Address" --output text)',
    'echo "DB Endpoint: $DB_ENDPOINT"',
    ])

    db.note('\U0001f512',
    'Key security settings: --storage-encrypted enables encryption at rest, '
    '--no-publicly-accessible ensures the DB has no public endpoint, and '
    'the DB security group only allows traffic from the web server SG.')

    db.h2('Step 3 \u2014 Test Database Connectivity')
    db.code_block([
    '# From the EC2 web server (SSH in first)',
    'ssh -i ~/datavault-key.pem ubuntu@$PUB_IP',
    '',
    '# Install PostgreSQL client',
    'sudo apt update && sudo apt install -y postgresql-client',
    '',
    '# Connect to RDS from within the VPC',
    'psql -h $DB_ENDPOINT -U dvadmin -d postgres',
    '# Enter password when prompted: DataVault-Secure-2024!',
    '',
    '# Verify you are connected',
    'SELECT version();',
    '\\\\q',
    '',
    '# Exit the EC2 instance',
    'exit',
    '',
    '# Try connecting from OUTSIDE the VPC (should fail)',
    'psql -h $DB_ENDPOINT -U dvadmin -d postgres 2>&1 || true',
    '# Expected: connection timed out (not reachable from internet)',
    ])

    db.summary_list([
    'Deployed PostgreSQL RDS in a private subnet with storage encryption',
    'Used a DB subnet group spanning 2 AZs for availability',
    'Restricted database access to the web server security group only',
    'Verified connectivity from EC2 (inside VPC) and blocked from internet (outside VPC)',
    ])

    # =====================================================================
    # SECTION 7: Serverless (Lambda)
    # =====================================================================

    db.h1('7. Serverless: Lambda with Least-Privilege Execution')
    db.para(
    'AWS Lambda runs code without provisioning servers. Each Lambda function gets '
    'its own IAM execution role\u2014this role determines what the function can access.'
    )

    db.h2('Step 1 \u2014 Create a Lambda Execution Role')
    db.code_block([
    '# Trust policy for Lambda',
    "cat > /tmp/lambda-trust.json << 'EOF'",
    '{',
    '    "Version": "2012-10-17",',
    '    "Statement": [',
    '        {',
    '            "Effect": "Allow",',
    '            "Principal": { "Service": "lambda.amazonaws.com" },',
    '            "Action": "sts:AssumeRole"',
    '        }',
    '    ]',
    '}',
    'EOF',
    '',
    '# Create the role',
    'aws iam create-role \\',
    '    --role-name DataVaultLambdaRole \\',
    '    --assume-role-policy-document file:///tmp/lambda-trust.json',
    '',
    '# Attach minimal permissions: CloudWatch Logs only',
    'aws iam attach-role-policy \\',
    '    --role-name DataVaultLambdaRole \\',
    '    --policy-arn arn:aws:iam::aws:policy/service-role/AWSLambdaBasicExecutionRole',
    ])

    db.h2('Step 2 \u2014 Create and Deploy a Lambda Function')
    db.code_block([
    '# Create the function code',
    'mkdir -p /tmp/lambda-datavault',
    "cat > /tmp/lambda-datavault/lambda_function.py << 'EOF'",
    'import json',
    'import os',
    '',
    'def lambda_handler(event, context):',
    '    """DataVault health check function."""',
    '    return {',
    '        "statusCode": 200,',
    '        "body": json.dumps({',
    '            "status": "healthy",',
    '            "service": "datavault-api",',
    '            "region": os.environ.get("AWS_REGION", "unknown")',
    '        })',
    '    }',
    'EOF',
    '',
    '# Zip the function',
    'cd /tmp/lambda-datavault && zip function.zip lambda_function.py',
    '',
    '# Deploy the function',
    'LAMBDA_ROLE_ARN=$(aws iam get-role --role-name DataVaultLambdaRole \\',
    '    --query Role.Arn --output text)',
    '',
    '# Wait for role propagation',
    'sleep 10',
    '',
    'aws lambda create-function \\',
    '    --function-name datavault-health \\',
    '    --runtime python3.12 \\',
    '    --role $LAMBDA_ROLE_ARN \\',
    '    --handler lambda_function.lambda_handler \\',
    '    --zip-file fileb:///tmp/lambda-datavault/function.zip \\',
    '    --timeout 10 \\',
    '    --memory-size 128',
    ])

    db.h2('Step 3 \u2014 Test the Lambda Function')
    db.code_block([
    '# Invoke the function',
    'aws lambda invoke \\',
    '    --function-name datavault-health \\',
    '    --payload \'{"test": true}\' \\',
    '    /tmp/lambda-output.json',
    '',
    '# View the response',
    'cat /tmp/lambda-output.json | jq .',
    '# Expected: {"statusCode": 200, "body": "{\\"status\\": \\"healthy\\",...}"}',
    ])

    db.note('\U0001f4a1',
    'Lambda functions in a VPC can access private resources (like RDS) but need '
    'a NAT Gateway for internet access. Keep functions outside the VPC unless '
    'they need private network access\u2014it reduces cold start time.')

    db.summary_list([
    'Created a Lambda execution role with only CloudWatch Logs permissions',
    'Deployed a Python function with minimal memory and timeout settings',
    'Verified the function executes successfully and returns expected output',
    'Understood VPC placement tradeoffs for Lambda functions',
    ])

    # =====================================================================
    # SECTION 8: Logging & Monitoring
    # =====================================================================

    db.h1('8. Logging & Monitoring: CloudTrail & GuardDuty')
    db.para(
    'CloudTrail records every API call in your account. GuardDuty uses ML to detect '
    'threats. Together, they provide the audit trail and threat detection layer.'
    )

    db.h2('Step 1 \u2014 Enable CloudTrail')
    db.code_block([
    '# Create an S3 bucket for CloudTrail logs',
    'TRAIL_BUCKET="datavault-cloudtrail-${ACCOUNT_ID}"',
    'aws s3api create-bucket --bucket $TRAIL_BUCKET --region us-east-1',
    '',
    '# Apply bucket policy allowing CloudTrail to write',
    "cat > /tmp/trail-bucket-policy.json << EOF",
    '{',
    '    "Version": "2012-10-17",',
    '    "Statement": [',
    '        {',
    '            "Sid": "AWSCloudTrailAclCheck",',
    '            "Effect": "Allow",',
    '            "Principal": { "Service": "cloudtrail.amazonaws.com" },',
    '            "Action": "s3:GetBucketAcl",',
    '            "Resource": "arn:aws:s3:::${TRAIL_BUCKET}"',
    '        },',
    '        {',
    '            "Sid": "AWSCloudTrailWrite",',
    '            "Effect": "Allow",',
    '            "Principal": { "Service": "cloudtrail.amazonaws.com" },',
    '            "Action": "s3:PutObject",',
    '            "Resource": "arn:aws:s3:::${TRAIL_BUCKET}/AWSLogs/${ACCOUNT_ID}/*",',
    '            "Condition": {',
    '                "StringEquals": { "s3:x-amz-acl": "bucket-owner-full-control" }',
    '            }',
    '        }',
    '    ]',
    '}',
    'EOF',
    '',
    'aws s3api put-bucket-policy --bucket $TRAIL_BUCKET \\',
    '    --policy file:///tmp/trail-bucket-policy.json',
    '',
    '# Create the trail',
    'aws cloudtrail create-trail \\',
    '    --name datavault-trail \\',
    '    --s3-bucket-name $TRAIL_BUCKET \\',
    '    --is-multi-region-trail \\',
    '    --enable-log-file-validation',
    '',
    '# Start logging',
    'aws cloudtrail start-logging --name datavault-trail',
    '',
    '# Verify',
    'aws cloudtrail get-trail-status --name datavault-trail | jq \'.IsLogging\'',
    '# Expected: true',
    ])

    db.note('\U0001f4cc',
    'Log file validation uses SHA-256 digest files to detect tampering. If an '
    'attacker modifies or deletes CloudTrail logs, the digest chain will break, '
    'alerting you to the compromise.')

    db.h2('Step 2 \u2014 Enable GuardDuty')
    db.code_block([
    '# Enable GuardDuty',
    'DETECTOR_ID=$(aws guardduty create-detector \\',
    '    --enable \\',
    '    --query DetectorId --output text)',
    'echo "GuardDuty Detector: $DETECTOR_ID"',
    '',
    '# Verify it is active',
    'aws guardduty get-detector --detector-id $DETECTOR_ID | jq \'.Status\'',
    '# Expected: "ENABLED"',
    '',
    '# List any existing findings',
    'aws guardduty list-findings --detector-id $DETECTOR_ID | jq .',
    ])

    db.h2('Step 3 \u2014 Query CloudTrail for Recent Activity')
    db.code_block([
    '# Look up recent IAM events',
    'aws cloudtrail lookup-events \\',
    '    --lookup-attributes AttributeKey=EventSource,AttributeValue=iam.amazonaws.com \\',
    '    --max-results 5 | jq \'.Events[] | {EventName, Username, EventTime}\'',
    '',
    '# Look up EC2 events',
    'aws cloudtrail lookup-events \\',
    '    --lookup-attributes AttributeKey=EventSource,AttributeValue=ec2.amazonaws.com \\',
    '    --max-results 5 | jq \'.Events[] | {EventName, Username}\'',
    ])

    db.h2('AWS Logging Services Comparison')
    db.add_table(
    ['Service', 'What It Logs', 'Use Case'],
    [
    ['CloudTrail', 'API calls (who did what, when)', 'Audit, compliance, incident investigation'],
    ['CloudWatch Logs', 'Application and system logs', 'Operational monitoring, alerting'],
    ['VPC Flow Logs', 'Network traffic metadata (src, dst, port, action)', 'Network forensics, anomaly detection'],
    ['GuardDuty', 'Threat detection findings', 'Automated threat detection using ML'],
    ['AWS Config', 'Resource configuration changes', 'Compliance tracking, drift detection'],
    ]
    )

    db.summary_list([
    'Enabled CloudTrail with multi-region coverage and log file validation',
    'Enabled GuardDuty for ML-based threat detection',
    'Queried CloudTrail to view recent IAM and EC2 API activity',
    'Understood the logging service landscape: CloudTrail, CloudWatch, Flow Logs, GuardDuty, Config',
    ])

    # =====================================================================
    # SECTION 9: Cross-Cloud Reference
    # =====================================================================

    db.h1('9. Cross-Cloud Reference: GCP & Azure Mapping')
    db.para(
    'Cloud security principles are universal. This section maps every AWS service '
    'used in this project to its GCP and Azure equivalent.'
    )

    db.h2('Service Equivalence Table')
    db.add_table(
    ['Category', 'AWS', 'GCP', 'Azure'],
    [
    ['Identity & Access', 'IAM (Users, Roles, Policies)', 'Cloud IAM (Service Accounts, Roles)', 'Azure AD / Entra ID (RBAC, Managed Identity)'],
    ['Network', 'VPC, Subnets, Route Tables', 'VPC, Subnets, Routes', 'VNet, Subnets, Route Tables'],
    ['Firewall (stateful)', 'Security Groups', 'VPC Firewall Rules', 'NSG (Network Security Group)'],
    ['Firewall (stateless)', 'NACLs', 'Hierarchical Firewall Policies', 'NSG (can be stateless)'],
    ['Compute', 'EC2', 'Compute Engine (GCE)', 'Virtual Machines'],
    ['Object Storage', 'S3', 'Cloud Storage (GCS)', 'Blob Storage'],
    ['Managed Database', 'RDS', 'Cloud SQL', 'Azure SQL / Azure DB for PostgreSQL'],
    ['Serverless', 'Lambda', 'Cloud Functions', 'Azure Functions'],
    ['API Logging', 'CloudTrail', 'Cloud Audit Logs', 'Azure Activity Log'],
    ['Threat Detection', 'GuardDuty', 'Security Command Center', 'Microsoft Defender for Cloud'],
    ['Config Compliance', 'AWS Config', 'Security Health Analytics', 'Azure Policy'],
    ['Secrets', 'Secrets Manager', 'Secret Manager', 'Key Vault'],
    ['KMS', 'KMS', 'Cloud KMS', 'Azure Key Vault'],
    ]
    )

    db.h2('GCP-Specific Security Concepts')
    db.add_table(
    ['GCP Concept', 'Description', 'AWS Equivalent'],
    [
    ['Service Account', 'Identity for services (like IAM Role)', 'IAM Role with instance profile'],
    ['Organization Policy', 'Org-wide constraints (e.g., disable public IPs)', 'SCP (Service Control Policy)'],
    ['VPC Service Controls', 'Perimeter around APIs to prevent data exfiltration', 'VPC Endpoints + S3 policies'],
    ['Binary Authorization', 'Require signed container images', 'No direct equivalent (use Cosign)'],
    ['BeyondCorp', 'Zero-trust access without VPN', 'AWS Verified Access'],
    ]
    )

    db.h2('Azure-Specific Security Concepts')
    db.add_table(
    ['Azure Concept', 'Description', 'AWS Equivalent'],
    [
    ['Managed Identity', 'Auto-managed service principal for Azure resources', 'IAM Role + instance profile'],
    ['Azure Policy', 'Enforce and audit resource compliance', 'AWS Config + SCP'],
    ['Azure Sentinel', 'Cloud-native SIEM', 'Security Lake + OpenSearch'],
    ['Private Link', 'Private endpoint for Azure services', 'VPC PrivateLink / Endpoints'],
    ['Entra ID (Azure AD)', 'Identity provider with SSO, MFA, conditional access', 'IAM Identity Center (SSO)'],
    ]
    )

    db.note('\U0001f4a1',
    'When studying for cloud certifications or switching providers, use this '
    'mapping table as a quick reference. The concepts are identical\u2014only the '
    'service names and API syntax differ.')

    db.summary_list([
    'Mapped all 13 AWS services used in this project to GCP and Azure equivalents',
    'Documented GCP-specific concepts: Service Accounts, VPC Service Controls, BeyondCorp',
    'Documented Azure-specific concepts: Managed Identity, Azure Policy, Sentinel, Entra ID',
    'Established that cloud security principles are portable across providers',
    ])

    # =====================================================================
    # SECTION 10: Verification & Cost Review
    # =====================================================================

    db.h1('10. Verification & Cost Review')

    db.h2('Step 1 \u2014 Infrastructure Verification Script')
    db.code_block([
    "cat << 'VERIFY_EOF' > ~/cloud-verification.sh",
    '#!/bin/bash',
    'echo "============================================="',
    'echo "  Module 3.1 - Cloud Infrastructure Audit"',
    'echo "  Date: $(date +%Y-%m-%d)"',
    'echo "============================================="',
    '',
    'PASS=0; FAIL=0; TOTAL=0',
    'check() {',
    '    ((TOTAL++))',
    '    if [ "$2" = "PASS" ]; then echo "  [PASS] $1"; ((PASS++));',
    '    else echo "  [FAIL] $1"; ((FAIL++)); fi',
    '}',
    '',
    'echo ""',
    'echo "--- IAM ---"',
    'check "Developer group exists" "$(aws iam get-group --group-name datavault-developers &>/dev/null && echo PASS || echo FAIL)"',
    'check "EC2 role exists" "$(aws iam get-role --role-name DataVaultWebServerRole &>/dev/null && echo PASS || echo FAIL)"',
    'check "Lambda role exists" "$(aws iam get-role --role-name DataVaultLambdaRole &>/dev/null && echo PASS || echo FAIL)"',
    '',
    'echo ""',
    'echo "--- VPC ---"',
    'VPC_ID=$(aws ec2 describe-vpcs --filters "Name=tag:Name,Values=datavault-vpc" --query "Vpcs[0].VpcId" --output text 2>/dev/null)',
    'check "VPC exists" "$([[ "$VPC_ID" != "None" && -n "$VPC_ID" ]] && echo PASS || echo FAIL)"',
    'SUBNET_COUNT=$(aws ec2 describe-subnets --filters "Name=vpc-id,Values=$VPC_ID" --query "length(Subnets)" --output text 2>/dev/null)',
    'check "4 subnets created" "$([[ "$SUBNET_COUNT" == "4" ]] && echo PASS || echo FAIL)"',
    '',
    'echo ""',
    'echo "--- Compute ---"',
    'INST=$(aws ec2 describe-instances --filters "Name=tag:Name,Values=datavault-web" "Name=instance-state-name,Values=running" --query "Reservations[0].Instances[0].InstanceId" --output text 2>/dev/null)',
    'check "EC2 instance running" "$([[ "$INST" != "None" && -n "$INST" ]] && echo PASS || echo FAIL)"',
    '',
    'echo ""',
    'echo "--- Storage ---"',
    'ACCOUNT_ID=$(aws sts get-caller-identity --query Account --output text)',
    'BUCKET="datavault-app-assets-${ACCOUNT_ID}"',
    'check "S3 bucket exists" "$(aws s3api head-bucket --bucket $BUCKET &>/dev/null && echo PASS || echo FAIL)"',
    'ENC=$(aws s3api get-bucket-encryption --bucket $BUCKET 2>/dev/null | grep -q AES256 && echo PASS || echo FAIL)',
    'check "S3 encryption enabled" "$ENC"',
    '',
    'echo ""',
    'echo "--- Database ---"',
    'DB_STATUS=$(aws rds describe-db-instances --db-instance-identifier datavault-db --query "DBInstances[0].DBInstanceStatus" --output text 2>/dev/null)',
    'check "RDS instance available" "$([[ "$DB_STATUS" == "available" ]] && echo PASS || echo FAIL)"',
    '',
    'echo ""',
    'echo "--- Logging ---"',
    'TRAIL=$(aws cloudtrail get-trail-status --name datavault-trail 2>/dev/null | grep -q true && echo PASS || echo FAIL)',
    'check "CloudTrail logging" "$TRAIL"',
    'GD=$(aws guardduty list-detectors --query "DetectorIds[0]" --output text 2>/dev/null)',
    'check "GuardDuty enabled" "$([[ -n "$GD" && "$GD" != "None" ]] && echo PASS || echo FAIL)"',
    '',
    'echo ""',
    'echo "============================================="',
    'echo "  Results: $PASS/$TOTAL passed, $FAIL failed"',
    'echo "============================================="',
    'VERIFY_EOF',
    '',
    'chmod +x ~/cloud-verification.sh',
    'bash ~/cloud-verification.sh',
    ])

    db.h2('Step 2 \u2014 Cost Review')
    db.code_block([
    '# Check current costs (requires billing access)',
    'aws ce get-cost-and-usage \\',
    '    --time-period Start=$(date -d "-7 days" +%Y-%m-%d),End=$(date +%Y-%m-%d) \\',
    '    --granularity DAILY \\',
    '    --metrics "BlendedCost" \\',
    '    | jq \'.ResultsByTime[] | {Start: .TimePeriod.Start, Cost: .Total.BlendedCost.Amount}\'',
    ])

    db.note('\U0001f512',
    'Always run the cleanup section after completing this lab to avoid unexpected '
    'charges. The NAT Gateway and RDS instance are the highest-cost items if left running.')

    db.summary_list([
    'Ran a comprehensive infrastructure audit covering IAM, VPC, compute, storage, database, and logging',
    'Verified all security controls are properly configured',
    'Reviewed AWS cost data to ensure Free Tier compliance',
    ])

    # =====================================================================
    # CLEANUP
    # =====================================================================

    db.h1('Cleanup')
    db.para('Delete all resources in reverse dependency order to avoid charges.')

    db.code_block([
    '# 1. Delete Lambda function',
    'aws lambda delete-function --function-name datavault-health 2>/dev/null',
    '',
    '# 2. Delete RDS instance (skip final snapshot for lab)',
    'aws rds delete-db-instance \\',
    '    --db-instance-identifier datavault-db \\',
    '    --skip-final-snapshot 2>/dev/null',
    'echo "Waiting for RDS deletion (~5 min)..."',
    'aws rds wait db-instance-deleted --db-instance-identifier datavault-db 2>/dev/null',
    '',
    '# 3. Delete DB subnet group',
    'aws rds delete-db-subnet-group --db-subnet-group-name datavault-db-subnets 2>/dev/null',
    '',
    '# 4. Terminate EC2 instance',
    'INSTANCE_ID=$(aws ec2 describe-instances \\',
    '    --filters "Name=tag:Name,Values=datavault-web" \\',
    '    --query "Reservations[0].Instances[0].InstanceId" --output text)',
    'aws ec2 terminate-instances --instance-ids $INSTANCE_ID 2>/dev/null',
    'aws ec2 wait instance-terminated --instance-ids $INSTANCE_ID 2>/dev/null',
    '',
    '# 5. Delete NAT Gateway and release EIP',
    'NAT_ID=$(aws ec2 describe-nat-gateways \\',
    '    --filter "Name=tag:Name,Values=datavault-nat" \\',
    '    --query "NatGateways[0].NatGatewayId" --output text)',
    'aws ec2 delete-nat-gateway --nat-gateway-id $NAT_ID 2>/dev/null',
    'echo "Waiting for NAT Gateway deletion (~2 min)..."',
    'sleep 120',
    '',
    '# Release Elastic IP',
    'EIP_ALLOC=$(aws ec2 describe-addresses \\',
    '    --query "Addresses[?AssociationId==null].AllocationId" --output text)',
    'for alloc in $EIP_ALLOC; do',
    '    aws ec2 release-address --allocation-id $alloc 2>/dev/null',
    'done',
    '',
    '# 6. Delete security groups (not the default)',
    'for sg_name in datavault-web-sg datavault-db-sg; do',
    '    SG_ID=$(aws ec2 describe-security-groups --filters "Name=group-name,Values=$sg_name" \\',
    '        --query "SecurityGroups[0].GroupId" --output text 2>/dev/null)',
    '    aws ec2 delete-security-group --group-id $SG_ID 2>/dev/null',
    'done',
    '',
    '# 7. Delete subnets',
    'VPC_ID=$(aws ec2 describe-vpcs --filters "Name=tag:Name,Values=datavault-vpc" \\',
    '    --query "Vpcs[0].VpcId" --output text)',
    'for sub in $(aws ec2 describe-subnets --filters "Name=vpc-id,Values=$VPC_ID" \\',
    '    --query "Subnets[].SubnetId" --output text); do',
    '    aws ec2 delete-subnet --subnet-id $sub 2>/dev/null',
    'done',
    '',
    '# 8. Delete route tables (not the main)',
    'for rt in $(aws ec2 describe-route-tables \\',
    '    --filters "Name=vpc-id,Values=$VPC_ID" "Name=association.main,Values=false" \\',
    '    --query "RouteTables[].RouteTableId" --output text); do',
    '    for assoc in $(aws ec2 describe-route-tables --route-table-ids $rt \\',
    '        --query "RouteTables[0].Associations[].RouteTableAssociationId" --output text); do',
    '        aws ec2 disassociate-route-table --association-id $assoc 2>/dev/null',
    '    done',
    '    aws ec2 delete-route-table --route-table-id $rt 2>/dev/null',
    'done',
    '',
    '# 9. Detach and delete Internet Gateway',
    'IGW_ID=$(aws ec2 describe-internet-gateways \\',
    '    --filters "Name=attachment.vpc-id,Values=$VPC_ID" \\',
    '    --query "InternetGateways[0].InternetGatewayId" --output text)',
    'aws ec2 detach-internet-gateway --internet-gateway-id $IGW_ID --vpc-id $VPC_ID 2>/dev/null',
    'aws ec2 delete-internet-gateway --internet-gateway-id $IGW_ID 2>/dev/null',
    '',
    '# 10. Delete VPC',
    'aws ec2 delete-vpc --vpc-id $VPC_ID 2>/dev/null',
    '',
    '# 11. Delete S3 buckets (must empty first)',
    'ACCOUNT_ID=$(aws sts get-caller-identity --query Account --output text)',
    'for bucket in "datavault-app-assets-${ACCOUNT_ID}" "datavault-cloudtrail-${ACCOUNT_ID}"; do',
    '    aws s3 rm s3://$bucket --recursive 2>/dev/null',
    '    aws s3api delete-bucket --bucket $bucket 2>/dev/null',
    'done',
    '',
    '# 12. Delete CloudTrail',
    'aws cloudtrail delete-trail --name datavault-trail 2>/dev/null',
    '',
    '# 13. Delete GuardDuty detector',
    'DETECTOR_ID=$(aws guardduty list-detectors --query "DetectorIds[0]" --output text)',
    'aws guardduty delete-detector --detector-id $DETECTOR_ID 2>/dev/null',
    '',
    '# 14. Delete IAM resources',
    'aws iam remove-role-from-instance-profile \\',
    '    --instance-profile-name DataVaultWebServerProfile \\',
    '    --role-name DataVaultWebServerRole 2>/dev/null',
    'aws iam delete-instance-profile --instance-profile-name DataVaultWebServerProfile 2>/dev/null',
    'aws iam delete-role-policy --role-name DataVaultWebServerRole --policy-name WebServerPermissions 2>/dev/null',
    'aws iam delete-role --role-name DataVaultWebServerRole 2>/dev/null',
    'aws iam detach-role-policy --role-name DataVaultLambdaRole \\',
    '    --policy-arn arn:aws:iam::aws:policy/service-role/AWSLambdaBasicExecutionRole 2>/dev/null',
    'aws iam delete-role --role-name DataVaultLambdaRole 2>/dev/null',
    '',
    'aws iam remove-user-from-group --user-name datavault-dev01 --group-name datavault-developers 2>/dev/null',
    'ACCESS_KEY=$(aws iam list-access-keys --user-name datavault-dev01 --query "AccessKeyMetadata[0].AccessKeyId" --output text 2>/dev/null)',
    'aws iam delete-access-key --user-name datavault-dev01 --access-key-id $ACCESS_KEY 2>/dev/null',
    'aws iam delete-user --user-name datavault-dev01 2>/dev/null',
    '',
    'POLICY_ARN=$(aws iam list-policies --scope Local --query "Policies[?PolicyName==\'DataVaultDevReadOnly\'].Arn" --output text)',
    'aws iam detach-group-policy --group-name datavault-developers --policy-arn $POLICY_ARN 2>/dev/null',
    'aws iam delete-policy --policy-arn $POLICY_ARN 2>/dev/null',
    'aws iam delete-group --group-name datavault-developers 2>/dev/null',
    '',
    '# 15. Delete key pair and local files',
    'aws ec2 delete-key-pair --key-name datavault-key 2>/dev/null',
    'rm -f ~/datavault-key.pem ~/cloud-verification.sh',
    'rm -f /tmp/dev-policy.json /tmp/ec2-trust-policy.json /tmp/webserver-policy.json',
    'rm -f /tmp/lambda-trust.json /tmp/trail-bucket-policy.json /tmp/bucket-policy.json',
    'rm -rf /tmp/lambda-datavault',
    '',
    'echo "All DataVault resources deleted."',
    ])

    # =====================================================================
    # BEST PRACTICE NOTES
    # =====================================================================

    db.h1('Best Practice Notes')

    db.numbered('1. Never use root credentials: Create IAM users/roles for all operations. Enable MFA on root and delete root access keys.')
    db.numbered('2. Least privilege IAM: Start with zero permissions and add only what is needed. Use IAM Access Analyzer to identify unused permissions.')
    db.numbered('3. VPC segmentation: Public subnets for internet-facing services, private subnets for databases and internal services. Use NAT Gateway for private subnet outbound.')
    db.numbered('4. Security group references: Use SG-to-SG references instead of CIDR blocks for intra-VPC traffic. This is microsegmentation.')
    db.numbered('5. Encrypt everything: S3 server-side encryption, RDS storage encryption, TLS in transit. Use AWS KMS for key management.')
    db.numbered('6. Block public access by default: Enable S3 Block Public Access at the account level. Use VPC endpoints to keep traffic within AWS.')
    db.numbered('7. Log everything: CloudTrail for API calls, VPC Flow Logs for network traffic, CloudWatch for application logs, GuardDuty for threat detection.')
    db.numbered('8. Clean up resources: Always run cleanup after labs. NAT Gateways and RDS instances incur charges even when idle.')

    db.add_table(
    ['Best Practice', 'Framework Reference', 'This Project Section'],
    [
    ['Least privilege IAM', 'CIS AWS 1.16, NIST AC-6', 'Section 2 (IAM)'],
    ['Network segmentation', 'CIS AWS 5.1, PCI-DSS 1.3', 'Section 3 (VPC)'],
    ['Encryption at rest', 'CIS AWS 2.1, NIST SC-28', 'Section 5 (S3), Section 6 (RDS)'],
    ['API audit logging', 'CIS AWS 3.1, NIST AU-3', 'Section 8 (CloudTrail)'],
    ['Threat detection', 'CIS AWS 4.15, NIST SI-4', 'Section 8 (GuardDuty)'],
    ['Shared responsibility', 'AWS Well-Architected Security Pillar', 'Section 1 (Overview)'],
    ]
    )

    # =====================================================================
    # PROJECT COMPLETE
    # =====================================================================

    db.h1('Project Complete')
    db.para(
    'You have deployed a production-grade application architecture on AWS with '
    'comprehensive security controls:'
    )
    db.bullet('Hardened AWS account with MFA, no root access keys, and IAM password policy')
    db.bullet('Least-privilege IAM: groups, custom policies, EC2 roles, Lambda execution roles')
    db.bullet('Multi-tier VPC with public/private subnets, Internet Gateway, NAT Gateway, and security groups')
    db.bullet('EC2 instance with IAM role (no hardcoded credentials) and key-pair SSH')
    db.bullet('S3 bucket with AES-256 encryption, versioning, Block Public Access, and VPC-restricted policy')
    db.bullet('RDS PostgreSQL in a private subnet with storage encryption and SG-restricted access')
    db.bullet('Lambda function with minimal-privilege execution role')
    db.bullet('CloudTrail (audit logging) and GuardDuty (threat detection) enabled')
    db.bullet('Cross-cloud reference mapping all services to GCP and Azure equivalents')

    db.para(
    'These skills are the foundation for Module 3.2 (Cloud Security Architecture), '
    'where you will design advanced VPC patterns, implement secrets management, '
    'and build cloud security reference architectures.'
    )

    db.note('\U0001f4a1',
    'Next module: Module 3.2 \u2014 Cloud Security Architecture. You will design '
    'multi-tier VPC architectures with transit gateways, implement secrets management '
    'with AWS Secrets Manager and HashiCorp Vault, and build cloud security reference '
    'architectures for production workloads.')

    # =====================================================================
    # SAVE
    # =====================================================================


    # Save
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    db.save(
        os.path.join(base, 'docx', '4.1_Cloud-Platform-Foundations-Project.docx'),
        os.path.join(base, 'markdown', '4.1_Cloud-Platform-Foundations-Project.md'),
    )


if __name__ == '__main__':
    generate()
