"""
Generates Module 4.2 — Cloud Security Architecture
Cybersecurity Engineer & Architect Training Protocol
"""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from docx_helper import DocumentBuilder


def generate():
    db = DocumentBuilder()

    db.add_title('Cloud Security Architecture')
    db.para('Module 3.2 \u2014 VPC Design, IAM Hardening, Secrets Management & Reference Architectures')
    db.para('')

    db.h1('Project Overview')

    db.h2('Scenario')
    db.para(
    'DataVault Corp\u2019s initial cloud deployment (Module 3.1) passed the first audit, '
    'but the security team has flagged three gaps: no secrets management (database '
    'credentials are in environment variables), IAM roles are too broad for production, '
    'and the single-VPC design won\u2019t scale to multi-team environments. You have been '
    'tasked with hardening the architecture to production-grade standards.'
    )

    db.h2('Our Solution')
    db.para(
    'You will design a multi-tier VPC with dedicated subnets for each application tier, '
    'implement least-privilege IAM with permission boundaries and SCPs, deploy secrets '
    'management using AWS Secrets Manager (with a HashiCorp Vault comparison), configure '
    'VPC endpoints to keep traffic off the public internet, and produce a cloud security '
    'reference architecture document.'
    )

    db.h2('About the Project')
    db.bullet('OS: Any (CLI-based \u2014 AWS CLI)')
    db.bullet('Environment: AWS Free Tier + Secrets Manager ($0.40/secret/month)')
    db.bullet('Difficulty: Intermediate-Advanced')
    db.bullet('Focus: Advanced VPC, IAM hardening, secrets management, reference architectures')
    db.bullet('Prerequisites: Module 3.1 (Cloud Platform Foundations)')

    db.h2('Steps To Be Performed')
    db.numbered('1. Advanced VPC Design \u2014 Multi-tier subnets with NACLs and VPC Flow Logs')
    db.numbered('2. VPC Endpoints \u2014 Keep S3 and other AWS API traffic off the public internet')
    db.numbered('3. IAM Hardening \u2014 Permission boundaries, condition keys, and SCPs')
    db.numbered('4. Service Account Security \u2014 Cross-account roles and external ID')
    db.numbered('5. Secrets Management with AWS Secrets Manager \u2014 Store, rotate, and retrieve secrets')
    db.numbered('6. Secrets Management Comparison: HashiCorp Vault \u2014 Architecture and use cases')
    db.numbered('7. Secure Compute & Storage Patterns \u2014 IMDSv2, EBS encryption, S3 object lock')
    db.numbered('8. Cloud Security Reference Architecture \u2014 Documented multi-account landing zone')
    db.numbered('9. Verification & Architecture Review \u2014 Automated audit and architecture document')

    db.h2('Tools & Technologies Used')
    db.add_table(
    ['Tool / Technology', 'Purpose'],
    [
    ['AWS VPC + NACLs', 'Network segmentation with stateless ACLs'],
    ['VPC Endpoints', 'Private connectivity to AWS services (no internet)'],
    ['IAM Permission Boundaries', 'Cap maximum permissions for delegated roles'],
    ['AWS Secrets Manager', 'Secure storage and automatic rotation of secrets'],
    ['HashiCorp Vault (conceptual)', 'Multi-cloud secrets management comparison'],
    ['VPC Flow Logs', 'Network traffic logging for forensics'],
    ['AWS Config', 'Configuration compliance tracking'],
    ['IMDSv2', 'Hardened instance metadata service'],
    ]
    )

    db.h2('Estimated Time & Cost')
    db.add_table(
    ['Item', 'Detail'],
    [
    ['Estimated Time', '3\u20143.5 hours'],
    ['Compute Cost', 'Free Tier eligible'],
    ['Cloud Cost', '$0\u2014$1 (Secrets Manager: $0.40/secret/month, prorated)'],
    ['Software', 'AWS CLI (free)'],
    ]
    )

    db.h2('Architectural Diagram')
    db.code_block([
    '    +----------------------------------------------------------+',
    '    |                  DataVault Production VPC                 |',
    '    |                    10.0.0.0/16                            |',
    '    |                                                          |',
    '    |  +------------------+  +------------------+              |',
    '    |  | Public Tier      |  | Public Tier      |              |',
    '    |  | 10.0.1.0/24 (a)  |  | 10.0.2.0/24 (b)  |              |',
    '    |  | ALB, NAT GW      |  | ALB, NAT GW      |              |',
    '    |  +------------------+  +------------------+              |',
    '    |                                                          |',
    '    |  +------------------+  +------------------+              |',
    '    |  | App Tier         |  | App Tier         |              |',
    '    |  | 10.0.10.0/24 (a) |  | 10.0.11.0/24 (b) |              |',
    '    |  | EC2 App Servers  |  | EC2 App Servers  |              |',
    '    |  +------------------+  +------------------+              |',
    '    |                                                          |',
    '    |  +------------------+  +------------------+              |',
    '    |  | Data Tier        |  | Data Tier        |              |',
    '    |  | 10.0.20.0/24 (a) |  | 10.0.21.0/24 (b) |              |',
    '    |  | RDS, ElastiCache |  | RDS Standby      |              |',
    '    |  +------------------+  +------------------+              |',
    '    |                                                          |',
    '    |  VPC Endpoints: S3 (Gateway), Secrets Manager (Interface)|',
    '    |  VPC Flow Logs -> CloudWatch Logs                        |',
    '    +----------------------------------------------------------+',
    ])

    db.h2('Final Result')
    db.para(
    'A production-hardened AWS architecture with three-tier VPC segmentation, VPC endpoints '
    'for private API access, hardened IAM with permission boundaries, centralized secrets '
    'management with automatic rotation, and a documented cloud security reference architecture.'
    )

    # =====================================================================
    # SECTION 1: Advanced VPC Design
    # =====================================================================

    db.h1('1. Advanced VPC Design')
    db.para(
    'The Module 3.1 VPC had 2 tiers (public/private). Production architectures use '
    '3 tiers (public/application/data) with NACLs providing an additional defense layer.'
    )

    db.h2('Three-Tier Subnet Design')
    db.add_table(
    ['Tier', 'Subnet CIDR (AZ-a)', 'Subnet CIDR (AZ-b)', 'Purpose', 'Internet Access'],
    [
    ['Public', '10.0.1.0/24', '10.0.2.0/24', 'Load balancers, NAT GW, bastion', 'Direct (IGW)'],
    ['Application', '10.0.10.0/24', '10.0.11.0/24', 'App servers, containers', 'Outbound only (NAT)'],
    ['Data', '10.0.20.0/24', '10.0.21.0/24', 'RDS, ElastiCache, internal services', 'None'],
    ]
    )

    db.h2('Step 1 \u2014 Create the Three-Tier VPC')
    db.code_block([
    '# Create VPC',
    'VPC_ID=$(aws ec2 create-vpc --cidr-block 10.0.0.0/16 \\',
    '    --tag-specifications "ResourceType=vpc,Tags=[{Key=Name,Value=datavault-prod-vpc}]" \\',
    '    --query Vpc.VpcId --output text)',
    '',
    '# Public subnets',
    'PUB_A=$(aws ec2 create-subnet --vpc-id $VPC_ID --cidr-block 10.0.1.0/24 \\',
    '    --availability-zone us-east-1a \\',
    '    --tag-specifications "ResourceType=subnet,Tags=[{Key=Name,Value=pub-a},{Key=Tier,Value=public}]" \\',
    '    --query Subnet.SubnetId --output text)',
    'PUB_B=$(aws ec2 create-subnet --vpc-id $VPC_ID --cidr-block 10.0.2.0/24 \\',
    '    --availability-zone us-east-1b \\',
    '    --tag-specifications "ResourceType=subnet,Tags=[{Key=Name,Value=pub-b},{Key=Tier,Value=public}]" \\',
    '    --query Subnet.SubnetId --output text)',
    '',
    '# Application subnets',
    'APP_A=$(aws ec2 create-subnet --vpc-id $VPC_ID --cidr-block 10.0.10.0/24 \\',
    '    --availability-zone us-east-1a \\',
    '    --tag-specifications "ResourceType=subnet,Tags=[{Key=Name,Value=app-a},{Key=Tier,Value=application}]" \\',
    '    --query Subnet.SubnetId --output text)',
    'APP_B=$(aws ec2 create-subnet --vpc-id $VPC_ID --cidr-block 10.0.11.0/24 \\',
    '    --availability-zone us-east-1b \\',
    '    --tag-specifications "ResourceType=subnet,Tags=[{Key=Name,Value=app-b},{Key=Tier,Value=application}]" \\',
    '    --query Subnet.SubnetId --output text)',
    '',
    '# Data subnets',
    'DATA_A=$(aws ec2 create-subnet --vpc-id $VPC_ID --cidr-block 10.0.20.0/24 \\',
    '    --availability-zone us-east-1a \\',
    '    --tag-specifications "ResourceType=subnet,Tags=[{Key=Name,Value=data-a},{Key=Tier,Value=data}]" \\',
    '    --query Subnet.SubnetId --output text)',
    'DATA_B=$(aws ec2 create-subnet --vpc-id $VPC_ID --cidr-block 10.0.21.0/24 \\',
    '    --availability-zone us-east-1b \\',
    '    --tag-specifications "ResourceType=subnet,Tags=[{Key=Name,Value=data-b},{Key=Tier,Value=data}]" \\',
    '    --query Subnet.SubnetId --output text)',
    ])

    db.h2('Step 2 \u2014 Add NACLs for Defense in Depth')
    db.para('NACLs are stateless and evaluated before security groups. They provide subnet-level protection.')
    db.code_block([
    '# Create NACL for data tier (most restrictive)',
    'DATA_NACL=$(aws ec2 create-network-acl --vpc-id $VPC_ID \\',
    '    --tag-specifications "ResourceType=network-acl,Tags=[{Key=Name,Value=data-tier-nacl}]" \\',
    '    --query NetworkAcl.NetworkAclId --output text)',
    '',
    '# Allow inbound PostgreSQL (5432) from app subnets only',
    'aws ec2 create-network-acl-entry --network-acl-id $DATA_NACL \\',
    '    --rule-number 100 --protocol tcp --port-range From=5432,To=5432 \\',
    '    --cidr-block 10.0.10.0/24 --rule-action allow --ingress',
    'aws ec2 create-network-acl-entry --network-acl-id $DATA_NACL \\',
    '    --rule-number 110 --protocol tcp --port-range From=5432,To=5432 \\',
    '    --cidr-block 10.0.11.0/24 --rule-action allow --ingress',
    '',
    '# Allow inbound ephemeral ports (return traffic)',
    'aws ec2 create-network-acl-entry --network-acl-id $DATA_NACL \\',
    '    --rule-number 200 --protocol tcp --port-range From=1024,To=65535 \\',
    '    --cidr-block 10.0.0.0/16 --rule-action allow --ingress',
    '',
    '# Deny all other inbound (explicit deny)',
    'aws ec2 create-network-acl-entry --network-acl-id $DATA_NACL \\',
    '    --rule-number 900 --protocol -1 --cidr-block 0.0.0.0/0 \\',
    '    --rule-action deny --ingress',
    '',
    '# Allow all outbound (stateless - return traffic needs explicit rules)',
    'aws ec2 create-network-acl-entry --network-acl-id $DATA_NACL \\',
    '    --rule-number 100 --protocol -1 --cidr-block 0.0.0.0/0 \\',
    '    --rule-action allow --egress',
    '',
    '# Associate NACL with data subnets',
    'aws ec2 replace-network-acl-association \\',
    '    --association-id $(aws ec2 describe-network-acls \\',
    '        --filters "Name=association.subnet-id,Values=$DATA_A" \\',
    '        --query "NetworkAcls[0].Associations[?SubnetId==\'$DATA_A\'].NetworkAclAssociationId" \\',
    '        --output text) \\',
    '    --network-acl-id $DATA_NACL',
    ])

    db.note('\U0001f4cc',
    'NACLs are stateless: unlike security groups, return traffic is not automatically '
    'allowed. You must explicitly allow ephemeral ports (1024-65535) for response traffic. '
    'This is the cloud equivalent of nftables without connection tracking (Module 2.2).')

    db.h2('Step 3 \u2014 Enable VPC Flow Logs')
    db.code_block([
    '# Create a CloudWatch log group for flow logs',
    'aws logs create-log-group --log-group-name /datavault/vpc-flow-logs',
    '',
    '# Create IAM role for VPC Flow Logs',
    "cat > /tmp/flow-log-trust.json << 'EOF'",
    '{',
    '    "Version": "2012-10-17",',
    '    "Statement": [{',
    '        "Effect": "Allow",',
    '        "Principal": { "Service": "vpc-flow-logs.amazonaws.com" },',
    '        "Action": "sts:AssumeRole"',
    '    }]',
    '}',
    'EOF',
    '',
    'aws iam create-role --role-name DataVaultFlowLogRole \\',
    '    --assume-role-policy-document file:///tmp/flow-log-trust.json',
    'aws iam attach-role-policy --role-name DataVaultFlowLogRole \\',
    '    --policy-arn arn:aws:iam::aws:policy/CloudWatchLogsFullAccess',
    '',
    '# Enable flow logs on the VPC',
    'FLOW_ROLE_ARN=$(aws iam get-role --role-name DataVaultFlowLogRole \\',
    '    --query Role.Arn --output text)',
    'aws ec2 create-flow-logs \\',
    '    --resource-type VPC --resource-ids $VPC_ID \\',
    '    --traffic-type ALL \\',
    '    --log-destination-type cloud-watch-logs \\',
    '    --log-group-name /datavault/vpc-flow-logs \\',
    '    --deliver-logs-permission-arn $FLOW_ROLE_ARN',
    ])

    db.note('\U0001f512',
    'VPC Flow Logs capture ACCEPT and REJECT decisions for every network flow. '
    'They are essential for incident response\u2014you can trace exactly which IP '
    'connected to which resource, on which port, and whether it was allowed or denied.')

    db.summary_list([
    'Built a three-tier VPC: public, application, and data subnets across 2 AZs',
    'Added NACLs on the data tier restricting inbound to PostgreSQL from app subnets only',
    'Enabled VPC Flow Logs to CloudWatch for network traffic auditing',
    'Understood NACLs as stateless ACLs providing defense in depth behind security groups',
    ])

    # =====================================================================
    # SECTION 2: VPC Endpoints
    # =====================================================================

    db.h1('2. VPC Endpoints')
    db.para(
    'VPC endpoints allow resources in private subnets to access AWS services '
    'without traversing the internet or NAT Gateway\u2014reducing cost, latency, '
    'and attack surface.'
    )

    db.h2('Endpoint Types')
    db.add_table(
    ['Type', 'Services', 'How It Works', 'Cost'],
    [
    ['Gateway Endpoint', 'S3, DynamoDB', 'Route table entry, no ENI', 'Free'],
    ['Interface Endpoint', 'Most other services (Secrets Manager, KMS, etc.)', 'ENI in your subnet with private IP', '$0.01/hr + data'],
    ]
    )

    db.h2('Step 1 \u2014 Create an S3 Gateway Endpoint')
    db.code_block([
    '# Get the private route table ID',
    'PRIV_RT=$(aws ec2 describe-route-tables \\',
    '    --filters "Name=tag:Name,Values=datavault-private-rt" \\',
    '    --query "RouteTables[0].RouteTableId" --output text)',
    '',
    '# Create S3 Gateway Endpoint',
    'aws ec2 create-vpc-endpoint \\',
    '    --vpc-id $VPC_ID \\',
    '    --service-name com.amazonaws.us-east-1.s3 \\',
    '    --route-table-ids $PRIV_RT \\',
    '    --tag-specifications "ResourceType=vpc-endpoint,Tags=[{Key=Name,Value=datavault-s3-endpoint}]"',
    '',
    '# Verify: the route table now has an entry for the S3 prefix list',
    'aws ec2 describe-route-tables --route-table-ids $PRIV_RT \\',
    '    | jq \'.RouteTables[0].Routes[] | select(.GatewayId | startswith("vpce"))\'',
    ])

    db.h2('Step 2 \u2014 Create a Secrets Manager Interface Endpoint')
    db.code_block([
    '# Create a security group for the endpoint ENI',
    'VPCE_SG=$(aws ec2 create-security-group \\',
    '    --group-name datavault-vpce-sg \\',
    '    --description "VPC endpoint - HTTPS from VPC only" \\',
    '    --vpc-id $VPC_ID --query GroupId --output text)',
    '',
    '# Allow HTTPS (443) from the entire VPC',
    'aws ec2 authorize-security-group-ingress --group-id $VPCE_SG \\',
    '    --protocol tcp --port 443 --cidr 10.0.0.0/16',
    '',
    '# Create the Secrets Manager interface endpoint',
    'aws ec2 create-vpc-endpoint \\',
    '    --vpc-id $VPC_ID \\',
    '    --vpc-endpoint-type Interface \\',
    '    --service-name com.amazonaws.us-east-1.secretsmanager \\',
    '    --subnet-ids $APP_A $APP_B \\',
    '    --security-group-ids $VPCE_SG \\',
    '    --private-dns-enabled \\',
    '    --tag-specifications "ResourceType=vpc-endpoint,Tags=[{Key=Name,Value=datavault-secrets-endpoint}]"',
    ])

    db.note('\U0001f512',
    'With --private-dns-enabled, calls to secretsmanager.us-east-1.amazonaws.com '
    'from within the VPC resolve to the private endpoint IP\u2014not the public IP. '
    'Traffic never leaves the VPC. This eliminates the need for a NAT Gateway for '
    'Secrets Manager API calls.')

    db.summary_list([
    'Created an S3 Gateway Endpoint (free) for private S3 access without NAT',
    'Created a Secrets Manager Interface Endpoint for private API access',
    'Understood that Gateway endpoints modify route tables while Interface endpoints create ENIs',
    'Reduced attack surface by keeping AWS API traffic off the public internet',
    ])

    # =====================================================================
    # SECTION 3: IAM Hardening
    # =====================================================================

    db.h1('3. IAM Hardening')
    db.para(
    'Module 3.1 covered basic IAM. Production environments require permission '
    'boundaries, condition keys, and SCPs to prevent privilege escalation.'
    )

    db.h2('Step 1 \u2014 Create a Permission Boundary')
    db.para('Permission boundaries cap the maximum permissions a role or user can have, even if a broader policy is attached.')
    db.code_block([
    '# Define the boundary: max permissions = EC2 + S3 + CloudWatch',
    "cat > /tmp/perm-boundary.json << 'EOF'",
    '{',
    '    "Version": "2012-10-17",',
    '    "Statement": [',
    '        {',
    '            "Sid": "AllowedServices",',
    '            "Effect": "Allow",',
    '            "Action": [',
    '                "ec2:*",',
    '                "s3:*",',
    '                "logs:*",',
    '                "cloudwatch:*",',
    '                "secretsmanager:GetSecretValue",',
    '                "secretsmanager:DescribeSecret"',
    '            ],',
    '            "Resource": "*"',
    '        },',
    '        {',
    '            "Sid": "DenyBoundaryChanges",',
    '            "Effect": "Deny",',
    '            "Action": [',
    '                "iam:DeleteRolePermissionsBoundary",',
    '                "iam:PutRolePermissionsBoundary"',
    '            ],',
    '            "Resource": "*"',
    '        }',
    '    ]',
    '}',
    'EOF',
    '',
    'ACCOUNT_ID=$(aws sts get-caller-identity --query Account --output text)',
    'aws iam create-policy \\',
    '    --policy-name DataVaultPermBoundary \\',
    '    --policy-document file:///tmp/perm-boundary.json',
    '',
    '# Apply the boundary to a role',
    'aws iam put-role-permissions-boundary \\',
    '    --role-name DataVaultWebServerRole \\',
    '    --permissions-boundary "arn:aws:iam::${ACCOUNT_ID}:policy/DataVaultPermBoundary"',
    ])

    db.note('\U0001f4cc',
    'Even if someone attaches AdministratorAccess to this role, the boundary '
    'limits it to EC2, S3, CloudWatch, and read-only Secrets Manager. The DenyBoundaryChanges '
    'statement prevents removing the boundary\u2014a critical anti-escalation control.')

    db.h2('Step 2 \u2014 IAM Condition Keys')
    db.para('Condition keys restrict when a policy applies based on context (source IP, MFA, time, tags).')
    db.code_block([
    '# Policy that requires MFA for any IAM action',
    "cat > /tmp/require-mfa.json << 'EOF'",
    '{',
    '    "Version": "2012-10-17",',
    '    "Statement": [',
    '        {',
    '            "Sid": "DenyWithoutMFA",',
    '            "Effect": "Deny",',
    '            "Action": "*",',
    '            "Resource": "*",',
    '            "Condition": {',
    '                "BoolIfExists": {',
    '                    "aws:MultiFactorAuthPresent": "false"',
    '                }',
    '            }',
    '        }',
    '    ]',
    '}',
    'EOF',
    '',
    '# Attach to the developers group',
    'aws iam put-group-policy \\',
    '    --group-name datavault-developers \\',
    '    --policy-name RequireMFA \\',
    '    --policy-document file:///tmp/require-mfa.json',
    ])

    db.h2('Key IAM Condition Keys')
    db.add_table(
    ['Condition Key', 'Use Case', 'Example'],
    [
    ['aws:MultiFactorAuthPresent', 'Require MFA for sensitive actions', 'Deny all if MFA not present'],
    ['aws:SourceIp', 'Restrict to corporate IP range', 'Allow only from 203.0.113.0/24'],
    ['aws:RequestedRegion', 'Restrict to approved regions', 'Deny if not us-east-1 or eu-west-1'],
    ['aws:PrincipalTag', 'Attribute-based access (ABAC)', 'Allow if tag:department=engineering'],
    ['ec2:ResourceTag', 'Restrict actions to tagged resources', 'Allow terminate only if tag:env=dev'],
    ]
    )

    db.h2('Step 3 \u2014 Service Control Policies (SCPs)')
    db.para('SCPs are org-level guardrails applied to all accounts in an AWS Organization. They cannot grant permissions\u2014only restrict.')
    db.code_block([
    '# Example SCP: deny actions in unapproved regions',
    '# (Applied at the AWS Organization level, not individual accounts)',
    "cat > /tmp/region-lockdown-scp.json << 'EOF'",
    '{',
    '    "Version": "2012-10-17",',
    '    "Statement": [',
    '        {',
    '            "Sid": "DenyNonApprovedRegions",',
    '            "Effect": "Deny",',
    '            "Action": "*",',
    '            "Resource": "*",',
    '            "Condition": {',
    '                "StringNotEquals": {',
    '                    "aws:RequestedRegion": ["us-east-1", "us-west-2"]',
    '                }',
    '            }',
    '        }',
    '    ]',
    '}',
    'EOF',
    '',
    '# To apply this SCP, you need an AWS Organization:',
    '# aws organizations create-policy --name RegionLockdown \\',
    '#     --type SERVICE_CONTROL_POLICY \\',
    '#     --content file:///tmp/region-lockdown-scp.json',
    '# aws organizations attach-policy --policy-id p-xxxxx --target-id ou-xxxxx',
    ])

    db.note('\U0001f4a1',
    'SCPs + Permission Boundaries + Identity Policies create three layers of '
    'IAM defense. The effective permission is the intersection of all three\u2014'
    'even a full administrator is limited by SCPs and boundaries.')

    db.summary_list([
    'Created permission boundaries to cap maximum permissions for delegated roles',
    'Applied IAM condition keys (MFA requirement) to enforce contextual access control',
    'Understood SCPs as organization-level guardrails that restrict all accounts',
    'Learned the three-layer IAM defense: SCPs > Permission Boundaries > Identity Policies',
    ])

    # =====================================================================
    # SECTION 4: Service Account Security
    # =====================================================================

    db.h1('4. Service Account Security')
    db.para(
    'Cross-account access and third-party integrations require careful IAM role '
    'configuration to prevent confused deputy attacks.'
    )

    db.h2('Step 1 \u2014 Cross-Account Role with External ID')
    db.code_block([
    '# Trust policy for a partner account (with external ID)',
    "cat > /tmp/cross-account-trust.json << 'EOF'",
    '{',
    '    "Version": "2012-10-17",',
    '    "Statement": [',
    '        {',
    '            "Effect": "Allow",',
    '            "Principal": {',
    '                "AWS": "arn:aws:iam::111122223333:root"',
    '            },',
    '            "Action": "sts:AssumeRole",',
    '            "Condition": {',
    '                "StringEquals": {',
    '                    "sts:ExternalId": "DataVault-Partner-2024-SecureToken"',
    '                }',
    '            }',
    '        }',
    '    ]',
    '}',
    'EOF',
    '',
    '# Create the cross-account role',
    'aws iam create-role \\',
    '    --role-name DataVaultPartnerReadOnly \\',
    '    --assume-role-policy-document file:///tmp/cross-account-trust.json',
    '',
    '# Attach read-only S3 access',
    'aws iam attach-role-policy \\',
    '    --role-name DataVaultPartnerReadOnly \\',
    '    --policy-arn arn:aws:iam::aws:policy/AmazonS3ReadOnlyAccess',
    ])

    db.note('\U0001f512',
    'The ExternalId prevents the "confused deputy" attack: without it, any customer '
    'of the partner could trick the partner into accessing your account. The ExternalId '
    'acts as a shared secret between you and the specific partner.')

    db.h2('Cross-Account Access Patterns')
    db.add_table(
    ['Pattern', 'Use Case', 'Security Consideration'],
    [
    ['AssumeRole with ExternalId', 'Third-party SaaS integration', 'Prevents confused deputy; rotate ExternalId'],
    ['Resource-based policy', 'Cross-account S3 or KMS access', 'No role assumption needed; harder to audit'],
    ['AWS Organizations', 'Multi-account within same org', 'Use SCPs for guardrails; OrganizationAccountAccessRole'],
    ['IAM Identity Center (SSO)', 'Human users across accounts', 'Centralized auth; temporary credentials; MFA'],
    ]
    )

    db.summary_list([
    'Created a cross-account IAM role with External ID to prevent confused deputy attacks',
    'Understood four patterns for cross-account access and their security tradeoffs',
    'Learned that External ID acts as a shared secret between specific integration partners',
    ])

    # =====================================================================
    # SECTION 5: Secrets Management
    # =====================================================================

    db.h1('5. Secrets Management with AWS Secrets Manager')
    db.para(
    'Hard-coded credentials in code, environment variables, or config files are the '
    '#2 cause of cloud breaches (after IAM misconfiguration). Secrets Manager stores, '
    'encrypts, and automatically rotates credentials.'
    )

    db.h2('Step 1 \u2014 Store a Database Secret')
    db.code_block([
    '# Store the RDS credentials in Secrets Manager',
    'aws secretsmanager create-secret \\',
    '    --name datavault/prod/rds-credentials \\',
    '    --description "DataVault production database credentials" \\',
    '    --secret-string \'{"username":"dvadmin","password":"DataVault-Secure-2024!","engine":"postgres","host":"datavault-db.xxxxx.us-east-1.rds.amazonaws.com","port":"5432","dbname":"datavault"}\'',
    '',
    '# Verify the secret was created',
    'aws secretsmanager describe-secret --secret-id datavault/prod/rds-credentials \\',
    '    | jq \'{Name: .Name, ARN: .ARN, RotationEnabled: .RotationEnabled}\'',
    ])

    db.h2('Step 2 \u2014 Retrieve the Secret Programmatically')
    db.code_block([
    '# Retrieve from CLI',
    'aws secretsmanager get-secret-value \\',
    '    --secret-id datavault/prod/rds-credentials \\',
    '    | jq -r \'.SecretString\' | jq .',
    '',
    '# Python example (for application code)',
    "cat << 'PYEOF'",
    'import boto3',
    'import json',
    '',
    'client = boto3.client("secretsmanager", region_name="us-east-1")',
    'response = client.get_secret_value(SecretId="datavault/prod/rds-credentials")',
    'creds = json.loads(response["SecretString"])',
    '',
    'import psycopg2',
    'conn = psycopg2.connect(',
    '    host=creds["host"],',
    '    port=creds["port"],',
    '    user=creds["username"],',
    '    password=creds["password"],',
    '    dbname=creds["dbname"]',
    ')',
    'PYEOF',
    ])

    db.h2('Step 3 \u2014 Enable Automatic Rotation')
    db.code_block([
    '# Automatic rotation requires a Lambda function',
    '# AWS provides a rotation template for RDS',
    '',
    '# Enable rotation (using AWS-managed rotation Lambda)',
    'aws secretsmanager rotate-secret \\',
    '    --secret-id datavault/prod/rds-credentials \\',
    '    --rotation-rules AutomaticallyAfterDays=30',
    '',
    '# View rotation configuration',
    'aws secretsmanager describe-secret --secret-id datavault/prod/rds-credentials \\',
    '    | jq \'{RotationEnabled: .RotationEnabled, RotationRules: .RotationRules}\'',
    ])

    db.h2('Step 4 \u2014 Create a Resource Policy for the Secret')
    db.code_block([
    '# Only allow the web server role to read this secret',
    "cat > /tmp/secret-policy.json << 'EOF'",
    '{',
    '    "Version": "2012-10-17",',
    '    "Statement": [',
    '        {',
    '            "Sid": "AllowWebServerOnly",',
    '            "Effect": "Allow",',
    '            "Principal": {',
    '                "AWS": "arn:aws:iam::ACCOUNT_ID:role/DataVaultWebServerRole"',
    '            },',
    '            "Action": "secretsmanager:GetSecretValue",',
    '            "Resource": "*"',
    '        }',
    '    ]',
    '}',
    'EOF',
    '',
    '# Replace ACCOUNT_ID and apply',
    'ACCOUNT_ID=$(aws sts get-caller-identity --query Account --output text)',
    'sed -i "s/ACCOUNT_ID/$ACCOUNT_ID/" /tmp/secret-policy.json',
    'aws secretsmanager put-resource-policy \\',
    '    --secret-id datavault/prod/rds-credentials \\',
    '    --resource-policy file:///tmp/secret-policy.json',
    ])

    db.note('\U0001f512',
    'With this setup, database credentials are never in code, never in environment '
    'variables, and never in config files. The application retrieves them at runtime '
    'via API call, authenticated by its IAM role, through the VPC endpoint.')

    db.summary_list([
    'Stored database credentials in Secrets Manager with KMS encryption',
    'Retrieved secrets programmatically using the AWS CLI and Python boto3',
    'Enabled automatic 30-day credential rotation',
    'Applied a resource policy restricting secret access to the web server role only',
    ])

    # =====================================================================
    # SECTION 6: Vault Comparison
    # =====================================================================

    db.h1('6. Secrets Management Comparison: HashiCorp Vault')
    db.para(
    'HashiCorp Vault is the leading multi-cloud secrets management solution. '
    'Understanding both Vault and cloud-native options is essential for security architects.'
    )

    db.h2('AWS Secrets Manager vs HashiCorp Vault')
    db.add_table(
    ['Feature', 'AWS Secrets Manager', 'HashiCorp Vault'],
    [
    ['Deployment', 'Fully managed SaaS', 'Self-hosted or HCP Vault (managed)'],
    ['Multi-cloud', 'AWS only', 'AWS, GCP, Azure, on-prem, hybrid'],
    ['Dynamic secrets', 'RDS rotation only', 'Dynamic credentials for any database, cloud, PKI'],
    ['Auth methods', 'IAM roles', 'IAM, OIDC, LDAP, Kubernetes, AppRole, tokens'],
    ['Secret engines', 'Key-value only', 'KV, PKI, Transit (encryption), SSH, databases'],
    ['Audit', 'CloudTrail', 'Built-in audit log with every operation'],
    ['Cost', '$0.40/secret/month', 'Free (OSS) or HCP Vault ($0.03/hr+)'],
    ['Complexity', 'Low (managed)', 'Medium-High (requires operation and maintenance)'],
    ]
    )

    db.h2('Vault Architecture Concepts')
    db.code_block([
    '# Vault architecture (conceptual)',
    '',
    '+------------------+     +------------------+',
    '|  Application     |     |  Application     |',
    '|  (any cloud)     |     |  (on-prem)       |',
    '+--------+---------+     +--------+---------+',
    '         |                        |',
    '    HTTPS + Auth              HTTPS + Auth',
    '         |                        |',
    '+--------+------------------------+---------+',
    '|              HashiCorp Vault               |',
    '|  +----------+  +----------+  +----------+ |',
    '|  | KV       |  | PKI      |  | Database | |',
    '|  | Secrets  |  | Certs    |  | Dynamic  | |',
    '|  | Engine   |  | Engine   |  | Creds    | |',
    '|  +----------+  +----------+  +----------+ |',
    '|                                            |',
    '|  Audit Log  |  Access Policies  |  Auth    |',
    '+--------------------------------------------+',
    '         |',
    '    Encrypted Storage Backend',
    '    (Consul, S3, DynamoDB, etc.)',
    ])

    db.h2('When to Use Which')
    db.add_table(
    ['Scenario', 'Recommendation', 'Why'],
    [
    ['AWS-only workloads', 'Secrets Manager', 'Native integration, managed, lower operational cost'],
    ['Multi-cloud or hybrid', 'Vault', 'Single secrets plane across all environments'],
    ['Dynamic database credentials', 'Vault', 'Generates unique, time-limited credentials per request'],
    ['PKI / certificate management', 'Vault', 'Full PKI engine; Secrets Manager does not do PKI'],
    ['Kubernetes secrets', 'Vault + CSI driver', 'Injects secrets into pods without K8s Secrets objects'],
    ['Simple key-value secrets', 'Either', 'Both work well; choose based on existing infrastructure'],
    ]
    )

    db.summary_list([
    'Compared AWS Secrets Manager (managed, AWS-native) with HashiCorp Vault (multi-cloud, self-hosted)',
    'Understood Vault secret engines: KV, PKI, Transit, Database, SSH',
    'Learned decision criteria: use Secrets Manager for AWS-only; Vault for multi-cloud or advanced use cases',
    ])

    # =====================================================================
    # SECTION 7: Secure Compute & Storage
    # =====================================================================

    db.h1('7. Secure Compute & Storage Patterns')

    db.h2('Step 1 \u2014 Enforce IMDSv2 (Instance Metadata Service v2)')
    db.code_block([
    '# Require IMDSv2 (token-based) on all new instances',
    'aws ec2 modify-instance-metadata-options \\',
    '    --instance-id $INSTANCE_ID \\',
    '    --http-tokens required \\',
    '    --http-endpoint enabled \\',
    '    --http-put-response-hop-limit 1',
    '',
    '# Verify IMDSv2 is enforced',
    'aws ec2 describe-instances --instance-ids $INSTANCE_ID \\',
    '    | jq \'.Reservations[0].Instances[0].MetadataOptions\'',
    '',
    '# Test from the instance: IMDSv2 requires a token',
    '# Step 1: Get a token',
    'TOKEN=$(curl -s -X PUT "http://169.254.169.254/latest/api/token" \\',
    '    -H "X-aws-ec2-metadata-token-ttl-seconds: 21600")',
    '',
    '# Step 2: Use the token',
    'curl -s -H "X-aws-ec2-metadata-token: $TOKEN" \\',
    '    http://169.254.169.254/latest/meta-data/iam/security-credentials/',
    '',
    '# Without the token (IMDSv1 style) should fail:',
    'curl -s http://169.254.169.254/latest/meta-data/ 2>&1 || true',
    '# Expected: 401 Unauthorized',
    ])

    db.note('\U0001f512',
    'IMDSv1 is exploitable via SSRF attacks: an attacker who finds an SSRF '
    'vulnerability in your web app can steal IAM credentials from the metadata '
    'service. IMDSv2 requires a PUT request with a token\u2014blocking SSRF-based '
    'credential theft. Always enforce IMDSv2.')

    db.h2('Step 2 \u2014 EBS Encryption by Default')
    db.code_block([
    '# Enable EBS encryption by default for the region',
    'aws ec2 enable-ebs-encryption-by-default',
    '',
    '# Verify',
    'aws ec2 get-ebs-encryption-by-default \\',
    '    | jq \'.EbsEncryptionByDefault\'',
    '# Expected: true',
    '',
    '# All new EBS volumes will now be encrypted with the default KMS key',
    ])

    db.h2('Step 3 \u2014 S3 Object Lock (Ransomware Protection)')
    db.code_block([
    '# Create a bucket with Object Lock enabled',
    'LOCK_BUCKET="datavault-immutable-${ACCOUNT_ID}"',
    'aws s3api create-bucket --bucket $LOCK_BUCKET \\',
    '    --object-lock-enabled-for-bucket',
    '',
    '# Set a default retention policy (governance mode, 90 days)',
    'aws s3api put-object-lock-configuration \\',
    '    --bucket $LOCK_BUCKET \\',
    '    --object-lock-configuration \'{',
    '        "ObjectLockEnabled": "Enabled",',
    '        "Rule": {',
    '            "DefaultRetention": {',
    '                "Mode": "GOVERNANCE",',
    '                "Days": 90',
    '            }',
    '        }',
    '    }\'',
    ])

    db.note('\U0001f4a1',
    'S3 Object Lock in GOVERNANCE mode prevents deletion for the retention period. '
    'COMPLIANCE mode is even stricter\u2014not even the root account can delete objects. '
    'Use COMPLIANCE mode for regulatory requirements (financial records, healthcare data).')

    db.summary_list([
    'Enforced IMDSv2 to prevent SSRF-based credential theft from instance metadata',
    'Enabled EBS encryption by default for all new volumes in the region',
    'Configured S3 Object Lock for immutable backups (ransomware protection)',
    'Understood the difference between GOVERNANCE and COMPLIANCE retention modes',
    ])

    # =====================================================================
    # SECTION 8: Reference Architecture
    # =====================================================================

    db.h1('8. Cloud Security Reference Architecture')
    db.para(
    'A reference architecture is a documented blueprint that teams use to deploy '
    'new workloads securely. It ensures consistency and prevents ad-hoc configurations.'
    )

    db.h2('Multi-Account Landing Zone')
    db.code_block([
    'AWS Organization',
    '  |',
    '  +-- Management Account (billing, org policies)',
    '  |     - CloudTrail org trail',
    '  |     - SCPs applied here',
    '  |',
    '  +-- Security OU',
    '  |     +-- Security Audit Account',
    '  |     |     - GuardDuty delegated admin',
    '  |     |     - Security Hub aggregator',
    '  |     |     - CloudTrail log archive (S3)',
    '  |     +-- Security Tooling Account',
    '  |           - Vulnerability scanners',
    '  |           - SIEM (Splunk/Elastic)',
    '  |',
    '  +-- Workload OU',
    '  |     +-- Development Account',
    '  |     |     - Dev VPCs, sandboxes',
    '  |     |     - Relaxed SCPs',
    '  |     +-- Staging Account',
    '  |     |     - Pre-prod testing',
    '  |     +-- Production Account',
    '  |           - DataVault prod VPC',
    '  |           - Strict SCPs',
    '  |           - Change management required',
    '  |',
    '  +-- Shared Services OU',
    '        +-- Networking Account',
    '        |     - Transit Gateway',
    '        |     - DNS (Route 53)',
    '        |     - VPN/Direct Connect',
    '        +-- Shared Services Account',
    '              - Container registries',
    '              - Artifact repositories',
    '              - Vault / Secrets',
    ])

    db.h2('Reference Architecture Document Template')
    db.code_block([
    "cat << 'ARCH_EOF' > ~/cloud-security-reference-arch.md",
    '# DataVault Cloud Security Reference Architecture',
    '',
    '## 1. Account Structure',
    '- Minimum 4 accounts: Management, Security, Shared Services, Workload',
    '- Each workload gets its own account (blast radius isolation)',
    '',
    '## 2. Network Design',
    '- Three-tier VPC per workload: Public / Application / Data',
    '- Transit Gateway for cross-VPC and cross-account routing',
    '- VPC endpoints for all AWS service API calls',
    '- No direct internet access from application or data tiers',
    '',
    '## 3. Identity & Access',
    '- IAM Identity Center (SSO) for human access',
    '- IAM roles for all service-to-service communication',
    '- Permission boundaries on all delegated roles',
    '- MFA required for all human users',
    '- SCPs: deny non-approved regions, deny disabling CloudTrail',
    '',
    '## 4. Data Protection',
    '- Encryption at rest: EBS default encryption, S3 SSE-KMS, RDS encryption',
    '- Encryption in transit: TLS 1.2+ everywhere, mTLS for service-to-service',
    '- Secrets Manager for all credentials (no env vars, no config files)',
    '- S3 Object Lock for critical data (backups, audit logs)',
    '',
    '## 5. Logging & Monitoring',
    '- CloudTrail: org-level trail, all regions, log validation enabled',
    '- VPC Flow Logs: all VPCs, ACCEPT and REJECT',
    '- CloudWatch Logs: application logs with 90-day retention',
    '- GuardDuty: enabled in all accounts, delegated admin in Security account',
    '',
    '## 6. Incident Response',
    '- GuardDuty findings trigger SNS -> Lambda -> Slack notification',
    '- Runbooks for top 10 GuardDuty finding types',
    '- Quarterly incident response drills',
    'ARCH_EOF',
    '',
    'cat ~/cloud-security-reference-arch.md',
    ])

    db.summary_list([
    'Documented a multi-account landing zone with Security, Workload, and Shared Services OUs',
    'Created a cloud security reference architecture template covering 6 domains',
    'Established patterns for account isolation, network design, identity, data protection, and logging',
    ])

    # =====================================================================
    # SECTION 9: Verification
    # =====================================================================

    db.h1('9. Verification & Architecture Review')

    db.h2('Step 1 \u2014 Automated Security Audit')
    db.code_block([
    "cat << 'VERIFY_EOF' > ~/cloud-arch-verification.sh",
    '#!/bin/bash',
    'echo "============================================="',
    'echo "  Module 3.2 - Cloud Security Architecture"',
    'echo "  Date: $(date +%Y-%m-%d)"',
    'echo "============================================="',
    '',
    'PASS=0; FAIL=0; TOTAL=0',
    'check() { ((TOTAL++)); if [ "$2" = "PASS" ]; then echo "  [PASS] $1"; ((PASS++)); else echo "  [FAIL] $1"; ((FAIL++)); fi; }',
    '',
    'echo ""',
    'echo "--- VPC ---"',
    'VPC_ID=$(aws ec2 describe-vpcs --filters "Name=tag:Name,Values=datavault-prod-vpc" --query "Vpcs[0].VpcId" --output text 2>/dev/null)',
    'check "Production VPC exists" "$([[ "$VPC_ID" != "None" ]] && echo PASS || echo FAIL)"',
    '',
    'FLOW=$(aws ec2 describe-flow-logs --filter "Name=resource-id,Values=$VPC_ID" --query "FlowLogs[0].FlowLogId" --output text 2>/dev/null)',
    'check "VPC Flow Logs enabled" "$([[ "$FLOW" != "None" && -n "$FLOW" ]] && echo PASS || echo FAIL)"',
    '',
    'echo ""',
    'echo "--- IAM ---"',
    'BOUNDARY=$(aws iam get-role --role-name DataVaultWebServerRole 2>/dev/null | jq -r ".Role.PermissionsBoundary.PermissionsBoundaryArn" 2>/dev/null)',
    'check "Permission boundary applied" "$([[ -n "$BOUNDARY" && "$BOUNDARY" != "null" ]] && echo PASS || echo FAIL)"',
    '',
    'echo ""',
    'echo "--- Secrets ---"',
    'SECRET=$(aws secretsmanager describe-secret --secret-id datavault/prod/rds-credentials 2>/dev/null | jq -r ".Name" 2>/dev/null)',
    'check "RDS secret exists" "$([[ "$SECRET" == "datavault/prod/rds-credentials" ]] && echo PASS || echo FAIL)"',
    '',
    'echo ""',
    'echo "--- Compute Hardening ---"',
    'EBS_DEFAULT=$(aws ec2 get-ebs-encryption-by-default 2>/dev/null | jq -r ".EbsEncryptionByDefault")',
    'check "EBS encryption by default" "$([[ "$EBS_DEFAULT" == "true" ]] && echo PASS || echo FAIL)"',
    '',
    'echo ""',
    'echo "--- Architecture Docs ---"',
    'check "Reference architecture doc exists" "$([[ -f ~/cloud-security-reference-arch.md ]] && echo PASS || echo FAIL)"',
    '',
    'echo ""',
    'echo "============================================="',
    'echo "  Results: $PASS/$TOTAL passed, $FAIL failed"',
    'echo "============================================="',
    'VERIFY_EOF',
    '',
    'chmod +x ~/cloud-arch-verification.sh',
    'bash ~/cloud-arch-verification.sh',
    ])

    db.summary_list([
    'Ran automated verification of VPC, IAM, secrets, and compute hardening',
    'Confirmed all security controls are properly configured',
    ])

    # =====================================================================
    # CLEANUP
    # =====================================================================

    db.h1('Cleanup')
    db.para('Delete all Module 3.2 resources. Some resources overlap with Module 3.1\u2014only delete if you are done with both.')

    db.code_block([
    '# Delete secrets',
    'aws secretsmanager delete-secret \\',
    '    --secret-id datavault/prod/rds-credentials \\',
    '    --force-delete-without-recovery 2>/dev/null',
    '',
    '# Delete VPC endpoints',
    'for vpce in $(aws ec2 describe-vpc-endpoints \\',
    '    --filters "Name=vpc-id,Values=$VPC_ID" \\',
    '    --query "VpcEndpoints[].VpcEndpointId" --output text); do',
    '    aws ec2 delete-vpc-endpoints --vpc-endpoint-ids $vpce 2>/dev/null',
    'done',
    '',
    '# Delete flow logs',
    'for fl in $(aws ec2 describe-flow-logs --filter "Name=resource-id,Values=$VPC_ID" \\',
    '    --query "FlowLogs[].FlowLogId" --output text); do',
    '    aws ec2 delete-flow-logs --flow-log-ids $fl 2>/dev/null',
    'done',
    '',
    '# Delete CloudWatch log group',
    'aws logs delete-log-group --log-group-name /datavault/vpc-flow-logs 2>/dev/null',
    '',
    '# Delete NACLs (not the default)',
    'for nacl in $(aws ec2 describe-network-acls --filters "Name=vpc-id,Values=$VPC_ID" \\',
    '    --query "NetworkAcls[?!IsDefault].NetworkAclId" --output text); do',
    '    aws ec2 delete-network-acl --network-acl-id $nacl 2>/dev/null',
    'done',
    '',
    '# Delete S3 immutable bucket',
    'ACCOUNT_ID=$(aws sts get-caller-identity --query Account --output text)',
    'aws s3 rm "s3://datavault-immutable-${ACCOUNT_ID}" --recursive 2>/dev/null',
    'aws s3api delete-bucket --bucket "datavault-immutable-${ACCOUNT_ID}" 2>/dev/null',
    '',
    '# Delete IAM resources created in this module',
    'aws iam delete-role-permissions-boundary --role-name DataVaultWebServerRole 2>/dev/null',
    'BOUNDARY_ARN="arn:aws:iam::${ACCOUNT_ID}:policy/DataVaultPermBoundary"',
    'aws iam delete-policy --policy-arn $BOUNDARY_ARN 2>/dev/null',
    'aws iam delete-group-policy --group-name datavault-developers --policy-name RequireMFA 2>/dev/null',
    'aws iam detach-role-policy --role-name DataVaultPartnerReadOnly \\',
    '    --policy-arn arn:aws:iam::aws:policy/AmazonS3ReadOnlyAccess 2>/dev/null',
    'aws iam delete-role --role-name DataVaultPartnerReadOnly 2>/dev/null',
    'aws iam detach-role-policy --role-name DataVaultFlowLogRole \\',
    '    --policy-arn arn:aws:iam::aws:policy/CloudWatchLogsFullAccess 2>/dev/null',
    'aws iam delete-role --role-name DataVaultFlowLogRole 2>/dev/null',
    '',
    '# Clean up local files',
    'rm -f ~/cloud-arch-verification.sh ~/cloud-security-reference-arch.md',
    'rm -f /tmp/perm-boundary.json /tmp/require-mfa.json /tmp/region-lockdown-scp.json',
    'rm -f /tmp/cross-account-trust.json /tmp/flow-log-trust.json /tmp/secret-policy.json',
    '',
    '# If done with Module 3.1 as well, run the Module 3.1 cleanup too',
    'echo "Module 3.2 resources cleaned up."',
    ])

    # =====================================================================
    # BEST PRACTICE NOTES
    # =====================================================================

    db.h1('Best Practice Notes')

    db.numbered('1. Permission boundaries for delegation: Always attach a boundary when letting teams create their own IAM roles. Without boundaries, any role they create could escalate to full admin.')
    db.numbered('2. VPC endpoints everywhere: Use gateway endpoints (free) for S3/DynamoDB and interface endpoints for any other AWS service accessed from private subnets. This reduces NAT Gateway costs and attack surface.')
    db.numbered('3. Secrets Manager over environment variables: Environment variables appear in process listings, crash dumps, and container inspect output. Secrets Manager provides encrypted, access-controlled, audited, and automatically rotated credentials.')
    db.numbered('4. IMDSv2 is non-negotiable: SSRF-based credential theft from IMDSv1 has caused multiple high-profile breaches (Capital One, 2019). Enforce IMDSv2 via SCP or AWS Config rule.')
    db.numbered('5. Multi-account strategy: One workload per account isolates the blast radius. Use AWS Organizations with SCPs for governance.')
    db.numbered('6. Reference architecture documents: Maintain a living document that all teams reference when deploying new workloads. Review quarterly.')
    db.numbered('7. VPC Flow Logs for forensics: Without flow logs, you cannot determine what network traffic occurred during a security incident. Enable on every VPC, retain for 90+ days.')

    db.add_table(
    ['Best Practice', 'Framework Reference', 'This Project Section'],
    [
    ['Permission boundaries', 'AWS Well-Architected SEC03-BP06', 'Section 3 (IAM Hardening)'],
    ['VPC endpoints', 'AWS Well-Architected SEC05-BP02', 'Section 2 (VPC Endpoints)'],
    ['Secrets management', 'CIS AWS 2.4, NIST SC-12', 'Section 5 (Secrets Manager)'],
    ['IMDSv2 enforcement', 'CIS AWS 5.6', 'Section 7 (Compute Hardening)'],
    ['VPC Flow Logs', 'CIS AWS 3.9, NIST AU-12', 'Section 1 (VPC Design)'],
    ['Multi-account isolation', 'AWS Well-Architected SEC01-BP01', 'Section 8 (Reference Architecture)'],
    ]
    )

    # =====================================================================
    # PROJECT COMPLETE
    # =====================================================================

    db.h1('Project Complete')
    db.para('You have hardened the DataVault cloud architecture to production-grade standards:')
    db.bullet('Three-tier VPC with NACLs on the data tier and VPC Flow Logs')
    db.bullet('VPC endpoints eliminating public internet dependency for S3 and Secrets Manager')
    db.bullet('IAM permission boundaries preventing privilege escalation from delegated roles')
    db.bullet('Cross-account IAM roles with External ID preventing confused deputy attacks')
    db.bullet('AWS Secrets Manager with automatic rotation and resource-based access policies')
    db.bullet('IMDSv2 enforcement blocking SSRF-based credential theft')
    db.bullet('EBS encryption by default and S3 Object Lock for ransomware protection')
    db.bullet('Documented multi-account landing zone and cloud security reference architecture')

    db.para(
    'These patterns are the foundation for Module 3.3 (Government/Regulated Cloud), '
    'where you will map these controls to NIST 800-171 and FedRAMP requirements.'
    )

    db.note('\U0001f4a1',
    'Next module: Module 3.3 \u2014 Government/Regulated Cloud Environments. You will '
    'map the security controls from this module to NIST 800-171, CMMC, and FedRAMP '
    'compliance requirements for government workloads.')

    # =====================================================================
    # SAVE
    # =====================================================================


    # Save
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    db.save(
        os.path.join(base, 'docx', '4.2_Cloud-Security-Architecture-Project.docx'),
        os.path.join(base, 'markdown', '4.2_Cloud-Security-Architecture-Project.md'),
    )


if __name__ == '__main__':
    generate()
