"""
Generates Module 5.1 — Terraform
Cybersecurity Engineer & Architect Training Protocol
"""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from docx_helper import DocumentBuilder


def generate():
    db = DocumentBuilder()

    db.add_title('Terraform')
    db.para('Module 4.1 \u2014 Infrastructure as Code for Secure Cloud Deployments')
    db.para('')

    db.h1('Project Overview')

    db.h2('Scenario')
    db.para(
    'FreshEats is a fast-growing SaaS startup that delivers meal-kit ordering. '
    'Their cloud infrastructure was originally deployed by clicking through the '
    'AWS console\u2014resulting in inconsistent configurations, undocumented resources, '
    'and security drift. Your manager has tasked you with re-deploying the entire '
    'infrastructure using Terraform, so every resource is versioned, reviewable, '
    'and reproducible.'
    )

    db.h2('Our Solution')
    db.para(
    'You will learn HCL syntax, providers, resources, and data sources, then build '
    'a modular Terraform project that deploys a secure VPC, EC2 instances, S3 buckets, '
    'and IAM roles. You will configure remote state with S3 + DynamoDB locking, write '
    'reusable modules, and follow Terraform best practices for naming, structure, and DRY.'
    )

    db.h2('About the Project')
    db.bullet('OS: Any (Terraform CLI is cross-platform)')
    db.bullet('Environment: AWS Free Tier')
    db.bullet('Difficulty: Intermediate')
    db.bullet('Focus: HCL, providers, state management, modules, best practices')
    db.bullet('Prerequisites: Module 3.1 (Cloud Platform Foundations), Module 3.2 (Cloud Security Architecture)')

    db.h2('Steps To Be Performed')
    db.numbered('1. Terraform Installation & Setup \u2014 Install, configure provider, first init')
    db.numbered('2. HCL Fundamentals \u2014 Variables, locals, outputs, data sources')
    db.numbered('3. Building a Secure VPC \u2014 Multi-tier VPC with Terraform resources')
    db.numbered('4. Remote State Management \u2014 S3 backend with DynamoDB locking')
    db.numbered('5. Terraform Modules \u2014 Create reusable VPC and security group modules')
    db.numbered('6. Deploying Compute & Storage \u2014 EC2, S3, IAM with module references')
    db.numbered('7. Lifecycle Management \u2014 Plan, apply, destroy, state operations')
    db.numbered('8. Best Practices & Code Organization \u2014 Naming, structure, DRY, formatting')
    db.numbered('9. Verification & Cleanup \u2014 End-to-end validation')

    db.h2('Tools & Technologies Used')
    db.add_table(
    ['Tool / Technology', 'Purpose'],
    [
    ['Terraform CLI', 'Infrastructure as Code engine (HCL)'],
    ['AWS Provider', 'Terraform provider for AWS resource management'],
    ['S3 + DynamoDB', 'Remote state backend with locking'],
    ['HCL (HashiCorp Configuration Language)', 'Declarative language for infrastructure'],
    ['terraform fmt / validate', 'Code formatting and syntax validation'],
    ['terraform plan / apply', 'Preview and execute infrastructure changes'],
    ]
    )

    db.h2('Estimated Time & Cost')
    db.add_table(
    ['Item', 'Detail'],
    [
    ['Estimated Time', '3\u20143.5 hours'],
    ['Compute Cost', 'Free Tier eligible (t2.micro)'],
    ['Cloud Cost', '$0\u2014$2 (DynamoDB on-demand, S3 storage)'],
    ['Software', 'Terraform CLI (free, open-source)'],
    ]
    )

    db.h2('Architectural Diagram')
    db.code_block([
    '    +---------------------------------------------------+',
    '    |           Terraform Project Structure              |',
    '    |                                                   |',
    '    |   fresheats-infra/                                |',
    '    |   \u251c\u2500\u2500 main.tf          (provider, backend)       |',
    '    |   \u251c\u2500\u2500 variables.tf     (input variables)         |',
    '    |   \u251c\u2500\u2500 outputs.tf       (output values)           |',
    '    |   \u251c\u2500\u2500 terraform.tfvars (variable values)         |',
    '    |   \u251c\u2500\u2500 modules/                                   |',
    '    |   \u2502   \u251c\u2500\u2500 vpc/         (VPC + subnets + IGW)   |',
    '    |   \u2502   \u251c\u2500\u2500 security/    (SGs + NACLs)           |',
    '    |   \u2502   \u2514\u2500\u2500 compute/     (EC2 + IAM role)        |',
    '    |   \u2514\u2500\u2500 environments/                               |',
    '    |       \u251c\u2500\u2500 dev/         (dev-specific tfvars)    |',
    '    |       \u2514\u2500\u2500 prod/        (prod-specific tfvars)   |',
    '    +---------------------------------------------------+',
    '                        |',
    '                   terraform apply',
    '                        |',
    '    +---------------------------------------------------+',
    '    |                AWS Resources                      |',
    '    |   VPC + Subnets + IGW + NAT                      |',
    '    |   Security Groups + NACLs                        |',
    '    |   EC2 + IAM Role + S3                            |',
    '    +---------------------------------------------------+',
    ])

    db.h2('Final Result')
    db.para(
    'A production-ready Terraform project with modular VPC, security groups, and compute '
    'resources, backed by remote state with locking, following HashiCorp best practices '
    'for naming, structure, and code organization.'
    )

    # =====================================================================
    # SECTION 1: Installation & Setup
    # =====================================================================

    db.h1('1. Terraform Installation & Setup')

    db.h2('Step 1 \u2014 Install Terraform')
    db.code_block([
    '# Add HashiCorp GPG key and repository',
    'wget -O- https://apt.releases.hashicorp.com/gpg | sudo gpg --dearmor -o /usr/share/keyrings/hashicorp-archive-keyring.gpg',
    'echo "deb [signed-by=/usr/share/keyrings/hashicorp-archive-keyring.gpg] https://apt.releases.hashicorp.com $(lsb_release -cs) main" | sudo tee /etc/apt/sources.list.d/hashicorp.list',
    '',
    '# Install Terraform',
    'sudo apt update && sudo apt install -y terraform',
    '',
    '# Verify installation',
    'terraform --version',
    ])

    db.expected_output([
    'Terraform v1.9.x',
    'on linux_amd64',
    ])

    db.h2('Step 2 \u2014 Create the Project Directory')
    db.code_block([
    'mkdir -p ~/fresheats-infra && cd ~/fresheats-infra',
    '',
    '# Verify AWS CLI is configured (from Module 3.1)',
    'aws sts get-caller-identity',
    ])

    db.expected_output([
    '{',
    '    "UserId": "AIDAEXAMPLE123456",',
    '    "Account": "123456789012",',
    '    "Arn": "arn:aws:iam::123456789012:user/your-username"',
    '}',
    ])

    db.h2('Step 3 \u2014 Create the Provider Configuration')
    db.code_block([
    "cat > main.tf << 'EOF'",
    'terraform {',
    '  required_version = ">= 1.5.0"',
    '',
    '  required_providers {',
    '    aws = {',
    '      source  = "hashicorp/aws"',
    '      version = "~> 5.0"',
    '    }',
    '  }',
    '}',
    '',
    'provider "aws" {',
    '  region = var.aws_region',
    '',
    '  default_tags {',
    '    tags = {',
    '      Project     = "FreshEats"',
    '      ManagedBy   = "Terraform"',
    '      Environment = var.environment',
    '    }',
    '  }',
    '}',
    'EOF',
    ])

    db.h2('Step 4 \u2014 Initialize Terraform')
    db.code_block([
    'terraform init',
    ])

    db.expected_output([
    'Initializing the backend...',
    '',
    'Initializing provider plugins...',
    '- Finding hashicorp/aws versions matching "~> 5.0"...',
    '- Installing hashicorp/aws v5.xx.x...',
    '- Installed hashicorp/aws v5.xx.x (signed by HashiCorp)',
    '',
    'Terraform has been successfully initialized!',
    ])

    db.note('\U0001f4cc',
    'terraform init downloads the AWS provider plugin and sets up the working '
    'directory. You must re-run init whenever you add a new provider or change '
    'the backend configuration.')

    db.summary_list([
    'Installed Terraform CLI from the HashiCorp repository',
    'Created the project directory and provider configuration with default tags',
    'Ran terraform init to download the AWS provider plugin',
    'Used version constraints (~> 5.0) to pin the provider to compatible versions',
    ])

    # =====================================================================
    # SECTION 2: HCL Fundamentals
    # =====================================================================

    db.h1('2. HCL Fundamentals')
    db.para(
    'HCL (HashiCorp Configuration Language) is a declarative language. You describe '
    'the desired state of your infrastructure, and Terraform figures out how to achieve it.'
    )

    db.h2('HCL Building Blocks')
    db.add_table(
    ['Concept', 'Purpose', 'Example'],
    [
    ['Variable', 'Input parameter for configuration', 'variable "region" { default = "us-east-1" }'],
    ['Local', 'Computed value within a module', 'locals { name_prefix = "fresheats-${var.env}" }'],
    ['Resource', 'Infrastructure object to create', 'resource "aws_vpc" "main" { ... }'],
    ['Data source', 'Read existing infrastructure', 'data "aws_ami" "ubuntu" { ... }'],
    ['Output', 'Expose values after apply', 'output "vpc_id" { value = aws_vpc.main.id }'],
    ['Module', 'Reusable group of resources', 'module "vpc" { source = "./modules/vpc" }'],
    ]
    )

    db.h2('Step 1 \u2014 Create Variables')
    db.code_block([
    "cat > variables.tf << 'EOF'",
    'variable "aws_region" {',
    '  description = "AWS region for all resources"',
    '  type        = string',
    '  default     = "us-east-1"',
    '}',
    '',
    'variable "environment" {',
    '  description = "Deployment environment (dev, staging, prod)"',
    '  type        = string',
    '  default     = "dev"',
    '',
    '  validation {',
    '    condition     = contains(["dev", "staging", "prod"], var.environment)',
    '    error_message = "Environment must be dev, staging, or prod."',
    '  }',
    '}',
    '',
    'variable "vpc_cidr" {',
    '  description = "CIDR block for the VPC"',
    '  type        = string',
    '  default     = "10.0.0.0/16"',
    '}',
    '',
    'variable "project_name" {',
    '  description = "Project name used for resource naming"',
    '  type        = string',
    '  default     = "fresheats"',
    '}',
    'EOF',
    ])

    db.h2('Step 2 \u2014 Create Locals')
    db.code_block([
    "cat > locals.tf << 'EOF'",
    'locals {',
    '  name_prefix = "${var.project_name}-${var.environment}"',
    '',
    '  public_subnets = {',
    '    "pub-a" = { cidr = "10.0.1.0/24", az = "${var.aws_region}a" }',
    '    "pub-b" = { cidr = "10.0.2.0/24", az = "${var.aws_region}b" }',
    '  }',
    '',
    '  private_subnets = {',
    '    "priv-a" = { cidr = "10.0.10.0/24", az = "${var.aws_region}a" }',
    '    "priv-b" = { cidr = "10.0.11.0/24", az = "${var.aws_region}b" }',
    '  }',
    '',
    '  common_tags = {',
    '    Project     = var.project_name',
    '    Environment = var.environment',
    '    ManagedBy   = "Terraform"',
    '  }',
    '}',
    'EOF',
    ])

    db.h2('Step 3 \u2014 Create a Data Source')
    db.code_block([
    "cat > data.tf << 'EOF'",
    '# Look up the latest Ubuntu 22.04 AMI',
    'data "aws_ami" "ubuntu" {',
    '  most_recent = true',
    '  owners      = ["099720109477"]  # Canonical',
    '',
    '  filter {',
    '    name   = "name"',
    '    values = ["ubuntu/images/hvm-ssd/ubuntu-jammy-22.04-amd64-server-*"]',
    '  }',
    '',
    '  filter {',
    '    name   = "virtualization-type"',
    '    values = ["hvm"]',
    '  }',
    '}',
    '',
    '# Get current AWS account ID',
    'data "aws_caller_identity" "current" {}',
    '',
    '# Get available AZs',
    'data "aws_availability_zones" "available" {',
    '  state = "available"',
    '}',
    'EOF',
    ])

    db.h2('Step 4 \u2014 Validate the Configuration')
    db.code_block([
    '# Format all .tf files',
    'terraform fmt',
    '',
    '# Validate syntax',
    'terraform validate',
    ])

    db.expected_output([
    'Success! The configuration is valid.',
    ])

    db.note('\U0001f4a1',
    'Always run terraform fmt before committing. It standardizes indentation and '
    'formatting, preventing style-related merge conflicts in team environments.')

    db.summary_list([
    'Created input variables with type constraints and validation rules',
    'Used locals for computed values and DRY naming (name_prefix pattern)',
    'Added data sources to look up existing AWS resources (AMI, account ID, AZs)',
    'Validated configuration with terraform fmt and terraform validate',
    ])

    # =====================================================================
    # SECTION 3: Building a Secure VPC
    # =====================================================================

    db.h1('3. Building a Secure VPC')
    db.para(
    'Now we will create the VPC, subnets, Internet Gateway, and NAT Gateway using '
    'Terraform resources\u2014replicating the Module 3.1 architecture as code.'
    )

    db.h2('Step 1 \u2014 Create the VPC Resource')
    db.code_block([
    "cat > vpc.tf << 'EOF'",
    '# ── VPC ──────────────────────────────────────────────────────',
    'resource "aws_vpc" "main" {',
    '  cidr_block           = var.vpc_cidr',
    '  enable_dns_support   = true',
    '  enable_dns_hostnames = true',
    '',
    '  tags = {',
    '    Name = "${local.name_prefix}-vpc"',
    '  }',
    '}',
    '',
    '# ── Internet Gateway ────────────────────────────────────────',
    'resource "aws_internet_gateway" "main" {',
    '  vpc_id = aws_vpc.main.id',
    '',
    '  tags = {',
    '    Name = "${local.name_prefix}-igw"',
    '  }',
    '}',
    '',
    '# ── Public Subnets ──────────────────────────────────────────',
    'resource "aws_subnet" "public" {',
    '  for_each = local.public_subnets',
    '',
    '  vpc_id                  = aws_vpc.main.id',
    '  cidr_block              = each.value.cidr',
    '  availability_zone       = each.value.az',
    '  map_public_ip_on_launch = true',
    '',
    '  tags = {',
    '    Name = "${local.name_prefix}-${each.key}"',
    '    Tier = "public"',
    '  }',
    '}',
    '',
    '# ── Private Subnets ─────────────────────────────────────────',
    'resource "aws_subnet" "private" {',
    '  for_each = local.private_subnets',
    '',
    '  vpc_id            = aws_vpc.main.id',
    '  cidr_block        = each.value.cidr',
    '  availability_zone = each.value.az',
    '',
    '  tags = {',
    '    Name = "${local.name_prefix}-${each.key}"',
    '    Tier = "private"',
    '  }',
    '}',
    '',
    '# ── NAT Gateway ─────────────────────────────────────────────',
    'resource "aws_eip" "nat" {',
    '  domain = "vpc"',
    '',
    '  tags = {',
    '    Name = "${local.name_prefix}-nat-eip"',
    '  }',
    '}',
    '',
    'resource "aws_nat_gateway" "main" {',
    '  allocation_id = aws_eip.nat.id',
    '  subnet_id     = aws_subnet.public["pub-a"].id',
    '',
    '  tags = {',
    '    Name = "${local.name_prefix}-nat"',
    '  }',
    '',
    '  depends_on = [aws_internet_gateway.main]',
    '}',
    '',
    '# ── Route Tables ────────────────────────────────────────────',
    'resource "aws_route_table" "public" {',
    '  vpc_id = aws_vpc.main.id',
    '',
    '  route {',
    '    cidr_block = "0.0.0.0/0"',
    '    gateway_id = aws_internet_gateway.main.id',
    '  }',
    '',
    '  tags = {',
    '    Name = "${local.name_prefix}-public-rt"',
    '  }',
    '}',
    '',
    'resource "aws_route_table" "private" {',
    '  vpc_id = aws_vpc.main.id',
    '',
    '  route {',
    '    cidr_block     = "0.0.0.0/0"',
    '    nat_gateway_id = aws_nat_gateway.main.id',
    '  }',
    '',
    '  tags = {',
    '    Name = "${local.name_prefix}-private-rt"',
    '  }',
    '}',
    '',
    '# ── Route Table Associations ────────────────────────────────',
    'resource "aws_route_table_association" "public" {',
    '  for_each = aws_subnet.public',
    '',
    '  subnet_id      = each.value.id',
    '  route_table_id = aws_route_table.public.id',
    '}',
    '',
    'resource "aws_route_table_association" "private" {',
    '  for_each = aws_subnet.private',
    '',
    '  subnet_id      = each.value.id',
    '  route_table_id = aws_route_table.private.id',
    '}',
    'EOF',
    ])

    db.note('\U0001f4cc',
    'The for_each meta-argument creates one subnet per entry in the map. This is '
    'DRY\u2014adding a new subnet only requires adding an entry to the locals map, '
    'not duplicating the entire resource block.')

    db.h2('Step 2 \u2014 Create Outputs')
    db.code_block([
    "cat > outputs.tf << 'EOF'",
    'output "vpc_id" {',
    '  description = "ID of the VPC"',
    '  value       = aws_vpc.main.id',
    '}',
    '',
    'output "public_subnet_ids" {',
    '  description = "IDs of public subnets"',
    '  value       = { for k, v in aws_subnet.public : k => v.id }',
    '}',
    '',
    'output "private_subnet_ids" {',
    '  description = "IDs of private subnets"',
    '  value       = { for k, v in aws_subnet.private : k => v.id }',
    '}',
    '',
    'output "nat_gateway_ip" {',
    '  description = "Public IP of the NAT Gateway"',
    '  value       = aws_eip.nat.public_ip',
    '}',
    'EOF',
    ])

    db.h2('Step 3 \u2014 Plan and Apply')
    db.code_block([
    '# Preview the changes',
    'terraform plan',
    ])

    db.expected_output([
    'Terraform will perform the following actions:',
    '',
    '  # aws_vpc.main will be created',
    '  + resource "aws_vpc" "main" {',
    '      + cidr_block           = "10.0.0.0/16"',
    '      + enable_dns_hostnames = true',
    '      + enable_dns_support   = true',
    '      + id                   = (known after apply)',
    '      + tags                 = {',
    '          + "Name" = "fresheats-dev-vpc"',
    '        }',
    '    }',
    '',
    '  # aws_subnet.public["pub-a"] will be created',
    '  ...',
    '',
    'Plan: 13 to add, 0 to change, 0 to destroy.',
    ])

    db.code_block([
    '# Apply the changes',
    'terraform apply -auto-approve',
    ])

    db.expected_output([
    'aws_vpc.main: Creating...',
    'aws_vpc.main: Creation complete after 3s [id=vpc-0abc123def456]',
    'aws_internet_gateway.main: Creating...',
    'aws_subnet.public["pub-a"]: Creating...',
    'aws_subnet.public["pub-b"]: Creating...',
    '...',
    'aws_nat_gateway.main: Still creating... [1m30s elapsed]',
    'aws_nat_gateway.main: Creation complete after 2m5s [id=nat-0abc123]',
    '',
    'Apply complete! Resources: 13 added, 0 changed, 0 destroyed.',
    '',
    'Outputs:',
    '',
    'nat_gateway_ip = "34.201.xx.xx"',
    'private_subnet_ids = {',
    '  "priv-a" = "subnet-0abc123"',
    '  "priv-b" = "subnet-0def456"',
    '}',
    'public_subnet_ids = {',
    '  "pub-a" = "subnet-0ghi789"',
    '  "pub-b" = "subnet-0jkl012"',
    '}',
    'vpc_id = "vpc-0abc123def456"',
    ])

    db.note('\U0001f512',
    'In production, never use -auto-approve. Always review the plan output before '
    'applying. In CI/CD pipelines, the plan is saved to a file and a human approves '
    'before apply runs.')

    db.summary_list([
    'Created a complete VPC with public/private subnets, IGW, NAT, and route tables',
    'Used for_each with maps for DRY subnet creation',
    'Added outputs to expose VPC and subnet IDs for use by other modules',
    'Ran terraform plan to preview and terraform apply to create resources',
    ])

    # =====================================================================
    # SECTION 4: Remote State Management
    # =====================================================================

    db.h1('4. Remote State Management')
    db.para(
    'By default, Terraform stores state locally in terraform.tfstate. In a team '
    'environment, state must be stored remotely with locking to prevent concurrent '
    'modifications.'
    )

    db.h2('State Backend Comparison')
    db.add_table(
    ['Backend', 'Locking', 'Encryption', 'Best For'],
    [
    ['Local (default)', 'None', 'None', 'Learning, single-user projects'],
    ['S3 + DynamoDB', 'DynamoDB', 'S3 SSE-KMS', 'AWS teams (most common)'],
    ['Terraform Cloud', 'Built-in', 'Built-in', 'Multi-cloud teams, governance'],
    ['GCS', 'Built-in', 'GCS encryption', 'GCP teams'],
    ['Azure Blob', 'Azure Lease', 'Azure encryption', 'Azure teams'],
    ]
    )

    db.h2('Step 1 \u2014 Create the State Backend Resources')
    db.code_block([
    '# Create S3 bucket for state (must be globally unique)',
    'ACCOUNT_ID=$(aws sts get-caller-identity --query Account --output text)',
    'STATE_BUCKET="fresheats-terraform-state-${ACCOUNT_ID}"',
    '',
    'aws s3api create-bucket --bucket $STATE_BUCKET --region us-east-1',
    '',
    '# Enable versioning (protects against state corruption)',
    'aws s3api put-bucket-versioning --bucket $STATE_BUCKET \\',
    '    --versioning-configuration Status=Enabled',
    '',
    '# Enable encryption',
    'aws s3api put-bucket-encryption --bucket $STATE_BUCKET \\',
    '    --server-side-encryption-configuration \'{',
    '        "Rules": [{"ApplyServerSideEncryptionByDefault": {"SSEAlgorithm": "AES256"}, "BucketKeyEnabled": true}]',
    '    }\'',
    '',
    '# Block public access',
    'aws s3api put-public-access-block --bucket $STATE_BUCKET \\',
    '    --public-access-block-configuration \\',
    '        BlockPublicAcls=true,IgnorePublicAcls=true,BlockPublicPolicy=true,RestrictPublicBuckets=true',
    '',
    '# Create DynamoDB table for state locking',
    'aws dynamodb create-table \\',
    '    --table-name fresheats-terraform-locks \\',
    '    --attribute-definitions AttributeName=LockID,AttributeType=S \\',
    '    --key-schema AttributeName=LockID,KeyType=HASH \\',
    '    --billing-mode PAY_PER_REQUEST',
    ])

    db.expected_output([
    '# From aws dynamodb create-table:',
    '{',
    '    "TableDescription": {',
    '        "TableName": "fresheats-terraform-locks",',
    '        "TableStatus": "CREATING",',
    '        "KeySchema": [{"AttributeName": "LockID", "KeyType": "HASH"}],',
    '        ...',
    '    }',
    '}',
    ])

    db.h2('Step 2 \u2014 Configure the Backend')
    db.code_block([
    '# Update main.tf to use S3 backend',
    '# Replace the terraform block in main.tf:',
    "cat > main.tf << 'EOF'",
    'terraform {',
    '  required_version = ">= 1.5.0"',
    '',
    '  required_providers {',
    '    aws = {',
    '      source  = "hashicorp/aws"',
    '      version = "~> 5.0"',
    '    }',
    '  }',
    '',
    '  backend "s3" {',
    '    bucket         = "fresheats-terraform-state-ACCOUNT_ID"  # Replace with your bucket name',
    '    key            = "dev/terraform.tfstate"',
    '    region         = "us-east-1"',
    '    dynamodb_table = "fresheats-terraform-locks"',
    '    encrypt        = true',
    '  }',
    '}',
    '',
    'provider "aws" {',
    '  region = var.aws_region',
    '',
    '  default_tags {',
    '    tags = {',
    '      Project     = "FreshEats"',
    '      ManagedBy   = "Terraform"',
    '      Environment = var.environment',
    '    }',
    '  }',
    '}',
    'EOF',
    '',
    '# Re-initialize with the new backend (migrate existing state)',
    'terraform init -migrate-state',
    ])

    db.expected_output([
    'Initializing the backend...',
    'Do you want to copy existing state to the new backend?',
    '  Enter a value: yes',
    '',
    'Successfully configured the backend "s3"! Terraform will automatically',
    'use this backend unless the backend configuration changes.',
    ])

    db.note('\U0001f512',
    'The state file contains sensitive data (resource IDs, sometimes passwords). '
    'Always enable encryption on the S3 bucket. The DynamoDB table prevents two '
    'engineers from running terraform apply simultaneously, which would corrupt state.')

    db.h2('Step 3 \u2014 Verify State Locking')
    db.code_block([
    '# Run plan to verify the backend works',
    'terraform plan',
    '',
    '# Check the S3 bucket for the state file',
    'aws s3 ls s3://$STATE_BUCKET/dev/',
    ])

    db.expected_output([
    '# From aws s3 ls:',
    '2024-01-15 14:30:00      12345 terraform.tfstate',
    ])

    db.summary_list([
    'Created an S3 bucket with versioning, encryption, and public access block for state',
    'Created a DynamoDB table for state locking (prevents concurrent modifications)',
    'Migrated local state to the S3 backend',
    'Verified state is stored remotely and locking works',
    ])

    # =====================================================================
    # SECTION 5: Terraform Modules
    # =====================================================================

    db.h1('5. Terraform Modules')
    db.para(
    'Modules are reusable packages of Terraform resources. They enforce consistency, '
    'reduce duplication, and allow teams to share proven infrastructure patterns.'
    )

    db.h2('Step 1 \u2014 Create a VPC Module')
    db.code_block([
    '# Create module directory',
    'mkdir -p modules/vpc',
    '',
    '# Module variables',
    "cat > modules/vpc/variables.tf << 'EOF'",
    'variable "name_prefix" {',
    '  description = "Prefix for resource names"',
    '  type        = string',
    '}',
    '',
    'variable "vpc_cidr" {',
    '  description = "CIDR block for the VPC"',
    '  type        = string',
    '}',
    '',
    'variable "public_subnets" {',
    '  description = "Map of public subnet configurations"',
    '  type = map(object({',
    '    cidr = string',
    '    az   = string',
    '  }))',
    '}',
    '',
    'variable "private_subnets" {',
    '  description = "Map of private subnet configurations"',
    '  type = map(object({',
    '    cidr = string',
    '    az   = string',
    '  }))',
    '}',
    '',
    'variable "tags" {',
    '  description = "Common tags for all resources"',
    '  type        = map(string)',
    '  default     = {}',
    '}',
    'EOF',
    ])

    db.code_block([
    '# Module main resources',
    "cat > modules/vpc/main.tf << 'EOF'",
    'resource "aws_vpc" "this" {',
    '  cidr_block           = var.vpc_cidr',
    '  enable_dns_support   = true',
    '  enable_dns_hostnames = true',
    '',
    '  tags = merge(var.tags, {',
    '    Name = "${var.name_prefix}-vpc"',
    '  })',
    '}',
    '',
    'resource "aws_internet_gateway" "this" {',
    '  vpc_id = aws_vpc.this.id',
    '',
    '  tags = merge(var.tags, {',
    '    Name = "${var.name_prefix}-igw"',
    '  })',
    '}',
    '',
    'resource "aws_subnet" "public" {',
    '  for_each = var.public_subnets',
    '',
    '  vpc_id                  = aws_vpc.this.id',
    '  cidr_block              = each.value.cidr',
    '  availability_zone       = each.value.az',
    '  map_public_ip_on_launch = true',
    '',
    '  tags = merge(var.tags, {',
    '    Name = "${var.name_prefix}-${each.key}"',
    '    Tier = "public"',
    '  })',
    '}',
    '',
    'resource "aws_subnet" "private" {',
    '  for_each = var.private_subnets',
    '',
    '  vpc_id            = aws_vpc.this.id',
    '  cidr_block        = each.value.cidr',
    '  availability_zone = each.value.az',
    '',
    '  tags = merge(var.tags, {',
    '    Name = "${var.name_prefix}-${each.key}"',
    '    Tier = "private"',
    '  })',
    '}',
    '',
    'resource "aws_eip" "nat" {',
    '  domain = "vpc"',
    '  tags   = merge(var.tags, { Name = "${var.name_prefix}-nat-eip" })',
    '}',
    '',
    'resource "aws_nat_gateway" "this" {',
    '  allocation_id = aws_eip.nat.id',
    '  subnet_id     = values(aws_subnet.public)[0].id',
    '',
    '  tags       = merge(var.tags, { Name = "${var.name_prefix}-nat" })',
    '  depends_on = [aws_internet_gateway.this]',
    '}',
    '',
    'resource "aws_route_table" "public" {',
    '  vpc_id = aws_vpc.this.id',
    '  route {',
    '    cidr_block = "0.0.0.0/0"',
    '    gateway_id = aws_internet_gateway.this.id',
    '  }',
    '  tags = merge(var.tags, { Name = "${var.name_prefix}-public-rt" })',
    '}',
    '',
    'resource "aws_route_table" "private" {',
    '  vpc_id = aws_vpc.this.id',
    '  route {',
    '    cidr_block     = "0.0.0.0/0"',
    '    nat_gateway_id = aws_nat_gateway.this.id',
    '  }',
    '  tags = merge(var.tags, { Name = "${var.name_prefix}-private-rt" })',
    '}',
    '',
    'resource "aws_route_table_association" "public" {',
    '  for_each       = aws_subnet.public',
    '  subnet_id      = each.value.id',
    '  route_table_id = aws_route_table.public.id',
    '}',
    '',
    'resource "aws_route_table_association" "private" {',
    '  for_each       = aws_subnet.private',
    '  subnet_id      = each.value.id',
    '  route_table_id = aws_route_table.private.id',
    '}',
    'EOF',
    ])

    db.code_block([
    '# Module outputs',
    "cat > modules/vpc/outputs.tf << 'EOF'",
    'output "vpc_id" {',
    '  value = aws_vpc.this.id',
    '}',
    '',
    'output "public_subnet_ids" {',
    '  value = { for k, v in aws_subnet.public : k => v.id }',
    '}',
    '',
    'output "private_subnet_ids" {',
    '  value = { for k, v in aws_subnet.private : k => v.id }',
    '}',
    '',
    'output "vpc_cidr" {',
    '  value = aws_vpc.this.cidr_block',
    '}',
    'EOF',
    ])

    db.h2('Step 2 \u2014 Create a Security Group Module')
    db.code_block([
    'mkdir -p modules/security',
    '',
    "cat > modules/security/variables.tf << 'EOF'",
    'variable "name_prefix" { type = string }',
    'variable "vpc_id" { type = string }',
    'variable "vpc_cidr" { type = string }',
    'variable "tags" { type = map(string); default = {} }',
    'EOF',
    '',
    "cat > modules/security/main.tf << 'EOF'",
    '# Web server security group',
    'resource "aws_security_group" "web" {',
    '  name_prefix = "${var.name_prefix}-web-"',
    '  vpc_id      = var.vpc_id',
    '  description = "Web server - HTTP/HTTPS from internet, SSH from VPC"',
    '',
    '  ingress {',
    '    from_port   = 80',
    '    to_port     = 80',
    '    protocol    = "tcp"',
    '    cidr_blocks = ["0.0.0.0/0"]',
    '    description = "HTTP from internet"',
    '  }',
    '',
    '  ingress {',
    '    from_port   = 443',
    '    to_port     = 443',
    '    protocol    = "tcp"',
    '    cidr_blocks = ["0.0.0.0/0"]',
    '    description = "HTTPS from internet"',
    '  }',
    '',
    '  ingress {',
    '    from_port   = 22',
    '    to_port     = 22',
    '    protocol    = "tcp"',
    '    cidr_blocks = [var.vpc_cidr]',
    '    description = "SSH from within VPC only"',
    '  }',
    '',
    '  egress {',
    '    from_port   = 0',
    '    to_port     = 0',
    '    protocol    = "-1"',
    '    cidr_blocks = ["0.0.0.0/0"]',
    '    description = "All outbound"',
    '  }',
    '',
    '  tags = merge(var.tags, { Name = "${var.name_prefix}-web-sg" })',
    '',
    '  lifecycle {',
    '    create_before_destroy = true',
    '  }',
    '}',
    '',
    '# Database security group',
    'resource "aws_security_group" "db" {',
    '  name_prefix = "${var.name_prefix}-db-"',
    '  vpc_id      = var.vpc_id',
    '  description = "Database - PostgreSQL from web SG only"',
    '',
    '  ingress {',
    '    from_port       = 5432',
    '    to_port         = 5432',
    '    protocol        = "tcp"',
    '    security_groups = [aws_security_group.web.id]',
    '    description     = "PostgreSQL from web servers"',
    '  }',
    '',
    '  egress {',
    '    from_port   = 0',
    '    to_port     = 0',
    '    protocol    = "-1"',
    '    cidr_blocks = ["0.0.0.0/0"]',
    '  }',
    '',
    '  tags = merge(var.tags, { Name = "${var.name_prefix}-db-sg" })',
    '',
    '  lifecycle {',
    '    create_before_destroy = true',
    '  }',
    '}',
    'EOF',
    '',
    "cat > modules/security/outputs.tf << 'EOF'",
    'output "web_sg_id" { value = aws_security_group.web.id }',
    'output "db_sg_id" { value = aws_security_group.db.id }',
    'EOF',
    ])

    db.h2('Step 3 \u2014 Use the Modules from Root')
    db.code_block([
    '# Remove the inline vpc.tf (we are replacing it with the module)',
    'rm -f vpc.tf',
    '',
    '# Update main.tf to use modules (append after provider block)',
    "cat >> main.tf << 'EOF'",
    '',
    '# ── VPC Module ──',
    'module "vpc" {',
    '  source = "./modules/vpc"',
    '',
    '  name_prefix     = local.name_prefix',
    '  vpc_cidr        = var.vpc_cidr',
    '  public_subnets  = local.public_subnets',
    '  private_subnets = local.private_subnets',
    '  tags            = local.common_tags',
    '}',
    '',
    '# ── Security Module ──',
    'module "security" {',
    '  source = "./modules/security"',
    '',
    '  name_prefix = local.name_prefix',
    '  vpc_id      = module.vpc.vpc_id',
    '  vpc_cidr    = module.vpc.vpc_cidr',
    '  tags        = local.common_tags',
    '}',
    'EOF',
    '',
    '# Update outputs.tf to use module outputs',
    "cat > outputs.tf << 'EOF'",
    'output "vpc_id" {',
    '  value = module.vpc.vpc_id',
    '}',
    '',
    'output "public_subnet_ids" {',
    '  value = module.vpc.public_subnet_ids',
    '}',
    '',
    'output "web_sg_id" {',
    '  value = module.security.web_sg_id',
    '}',
    '',
    'output "db_sg_id" {',
    '  value = module.security.db_sg_id',
    '}',
    'EOF',
    ])

    db.code_block([
    '# Re-initialize to register the modules',
    'terraform init',
    '',
    '# Plan with modules',
    'terraform plan',
    ])

    db.expected_output([
    'Initializing modules...',
    '- security in modules/security',
    '- vpc in modules/vpc',
    '',
    'Initializing the backend...',
    '',
    'Terraform has been successfully initialized!',
    '',
    '# From terraform plan:',
    'Plan: 15 to add, 0 to change, 0 to destroy.',
    ])

    db.code_block([
    '# Apply',
    'terraform apply -auto-approve',
    ])

    db.expected_output([
    'module.vpc.aws_vpc.this: Creating...',
    'module.vpc.aws_vpc.this: Creation complete after 3s',
    'module.security.aws_security_group.web: Creating...',
    'module.security.aws_security_group.db: Creating...',
    '...',
    'Apply complete! Resources: 15 added, 0 changed, 0 destroyed.',
    ])

    db.summary_list([
    'Created a reusable VPC module with configurable subnets and tags',
    'Created a security group module with web and database SGs',
    'Used module outputs to pass data between modules (vpc_id, vpc_cidr)',
    'Modules enforce consistent patterns\u2014any team deploying a VPC gets the same structure',
    ])

    # =====================================================================
    # SECTION 6: Compute & Storage
    # =====================================================================

    db.h1('6. Deploying Compute & Storage')

    db.h2('Step 1 \u2014 Create a Compute Module')
    db.code_block([
    'mkdir -p modules/compute',
    '',
    "cat > modules/compute/variables.tf << 'EOF'",
    'variable "name_prefix" { type = string }',
    'variable "ami_id" { type = string }',
    'variable "instance_type" { type = string; default = "t2.micro" }',
    'variable "subnet_id" { type = string }',
    'variable "security_group_ids" { type = list(string) }',
    'variable "tags" { type = map(string); default = {} }',
    'EOF',
    '',
    "cat > modules/compute/main.tf << 'EOF'",
    '# IAM role for EC2',
    'resource "aws_iam_role" "ec2" {',
    '  name = "${var.name_prefix}-ec2-role"',
    '',
    '  assume_role_policy = jsonencode({',
    '    Version = "2012-10-17"',
    '    Statement = [{',
    '      Action    = "sts:AssumeRole"',
    '      Effect    = "Allow"',
    '      Principal = { Service = "ec2.amazonaws.com" }',
    '    }]',
    '  })',
    '',
    '  tags = var.tags',
    '}',
    '',
    'resource "aws_iam_role_policy_attachment" "ssm" {',
    '  role       = aws_iam_role.ec2.name',
    '  policy_arn = "arn:aws:iam::aws:policy/AmazonSSMManagedInstanceCore"',
    '}',
    '',
    'resource "aws_iam_instance_profile" "ec2" {',
    '  name = "${var.name_prefix}-ec2-profile"',
    '  role = aws_iam_role.ec2.name',
    '}',
    '',
    '# EC2 instance',
    'resource "aws_instance" "web" {',
    '  ami                    = var.ami_id',
    '  instance_type          = var.instance_type',
    '  subnet_id              = var.subnet_id',
    '  vpc_security_group_ids = var.security_group_ids',
    '  iam_instance_profile   = aws_iam_instance_profile.ec2.name',
    '',
    '  metadata_options {',
    '    http_tokens   = "required"  # IMDSv2',
    '    http_endpoint = "enabled"',
    '  }',
    '',
    '  root_block_device {',
    '    encrypted   = true',
    '    volume_size = 20',
    '  }',
    '',
    '  tags = merge(var.tags, {',
    '    Name = "${var.name_prefix}-web"',
    '  })',
    '}',
    'EOF',
    '',
    "cat > modules/compute/outputs.tf << 'EOF'",
    'output "instance_id" { value = aws_instance.web.id }',
    'output "public_ip" { value = aws_instance.web.public_ip }',
    'output "iam_role_arn" { value = aws_iam_role.ec2.arn }',
    'EOF',
    ])

    db.note('\U0001f512',
    'The compute module enforces security by default: IMDSv2 is required '
    '(http_tokens = "required"), the root volume is encrypted, and the instance '
    'uses an IAM role with SSM access instead of SSH keys.')

    db.h2('Step 2 \u2014 Add Compute to Root Module')
    db.code_block([
    "cat >> main.tf << 'EOF'",
    '',
    '# ── Compute Module ──',
    'module "compute" {',
    '  source = "./modules/compute"',
    '',
    '  name_prefix        = local.name_prefix',
    '  ami_id             = data.aws_ami.ubuntu.id',
    '  subnet_id          = module.vpc.public_subnet_ids["pub-a"]',
    '  security_group_ids = [module.security.web_sg_id]',
    '  tags               = local.common_tags',
    '}',
    'EOF',
    '',
    "cat >> outputs.tf << 'EOF'",
    '',
    'output "instance_public_ip" {',
    '  value = module.compute.public_ip',
    '}',
    'EOF',
    ])

    db.code_block([
    'terraform init && terraform apply -auto-approve',
    ])

    db.expected_output([
    'module.compute.aws_iam_role.ec2: Creating...',
    'module.compute.aws_iam_instance_profile.ec2: Creating...',
    'module.compute.aws_instance.web: Creating...',
    'module.compute.aws_instance.web: Still creating... [10s elapsed]',
    'module.compute.aws_instance.web: Creation complete after 35s',
    '',
    'Apply complete! Resources: 4 added, 0 changed, 0 destroyed.',
    '',
    'Outputs:',
    'instance_public_ip = "54.xx.xx.xx"',
    ])

    db.h2('Step 3 \u2014 Add an S3 Bucket')
    db.code_block([
    "cat >> main.tf << 'EOF'",
    '',
    '# ── S3 Bucket (secure defaults) ──',
    'resource "aws_s3_bucket" "app" {',
    '  bucket = "${local.name_prefix}-app-${data.aws_caller_identity.current.account_id}"',
    '',
    '  tags = merge(local.common_tags, {',
    '    Name = "${local.name_prefix}-app-bucket"',
    '  })',
    '}',
    '',
    'resource "aws_s3_bucket_versioning" "app" {',
    '  bucket = aws_s3_bucket.app.id',
    '  versioning_configuration { status = "Enabled" }',
    '}',
    '',
    'resource "aws_s3_bucket_server_side_encryption_configuration" "app" {',
    '  bucket = aws_s3_bucket.app.id',
    '  rule {',
    '    apply_server_side_encryption_by_default {',
    '      sse_algorithm = "AES256"',
    '    }',
    '    bucket_key_enabled = true',
    '  }',
    '}',
    '',
    'resource "aws_s3_bucket_public_access_block" "app" {',
    '  bucket = aws_s3_bucket.app.id',
    '',
    '  block_public_acls       = true',
    '  block_public_policy     = true',
    '  ignore_public_acls      = true',
    '  restrict_public_buckets = true',
    '}',
    'EOF',
    '',
    'terraform apply -auto-approve',
    ])

    db.expected_output([
    'aws_s3_bucket.app: Creating...',
    'aws_s3_bucket.app: Creation complete after 2s',
    'aws_s3_bucket_versioning.app: Creating...',
    'aws_s3_bucket_server_side_encryption_configuration.app: Creating...',
    'aws_s3_bucket_public_access_block.app: Creating...',
    '',
    'Apply complete! Resources: 4 added, 0 changed, 0 destroyed.',
    ])

    db.summary_list([
    'Created a compute module with IMDSv2, encrypted root volume, and IAM role baked in',
    'Deployed an EC2 instance using the module with SSM access (no SSH keys needed)',
    'Added an S3 bucket with encryption, versioning, and public access block as separate resources',
    'All resources reference modules and locals\u2014no hardcoded values',
    ])

    # =====================================================================
    # SECTION 7: Lifecycle Management
    # =====================================================================

    db.h1('7. Lifecycle Management')
    db.para('Understanding terraform plan, apply, destroy, and state operations is essential for day-to-day operations.')

    db.h2('Step 1 \u2014 Inspect State')
    db.code_block([
    '# List all resources in state',
    'terraform state list',
    ])

    db.expected_output([
    'data.aws_ami.ubuntu',
    'data.aws_availability_zones.available',
    'data.aws_caller_identity.current',
    'aws_s3_bucket.app',
    'aws_s3_bucket_public_access_block.app',
    'aws_s3_bucket_server_side_encryption_configuration.app',
    'aws_s3_bucket_versioning.app',
    'module.compute.aws_iam_instance_profile.ec2',
    'module.compute.aws_iam_role.ec2',
    'module.compute.aws_iam_role_policy_attachment.ssm',
    'module.compute.aws_instance.web',
    'module.vpc.aws_eip.nat',
    'module.vpc.aws_internet_gateway.this',
    'module.vpc.aws_nat_gateway.this',
    'module.vpc.aws_route_table.private',
    'module.vpc.aws_route_table.public',
    '...',
    ])

    db.code_block([
    '# Show details of a specific resource',
    'terraform state show module.compute.aws_instance.web',
    ])

    db.expected_output([
    '# module.compute.aws_instance.web:',
    'resource "aws_instance" "web" {',
    '    ami                          = "ami-0abc123..."',
    '    instance_type                = "t2.micro"',
    '    metadata_options {',
    '        http_tokens = "required"',
    '    }',
    '    root_block_device {',
    '        encrypted   = true',
    '        volume_size = 20',
    '    }',
    '    ...',
    '}',
    ])

    db.h2('Step 2 \u2014 Import Existing Resources')
    db.code_block([
    '# If a resource was created outside Terraform, import it:',
    '# terraform import aws_s3_bucket.existing my-existing-bucket',
    '',
    '# Example: import an existing VPC',
    '# terraform import module.vpc.aws_vpc.this vpc-0abc123',
    '',
    '# After importing, run plan to see if Terraform wants to change anything',
    '# terraform plan',
    ])

    db.note('\U0001f4a1',
    'terraform import adds an existing resource to state but does NOT generate '
    'the HCL configuration. You must write the resource block manually and run '
    'plan to verify it matches.')

    db.h2('Step 3 \u2014 Taint and Replace')
    db.code_block([
    '# Force recreation of a specific resource (e.g., after patching AMI)',
    'terraform plan -replace=module.compute.aws_instance.web',
    ])

    db.expected_output([
    'Terraform will perform the following actions:',
    '',
    '  # module.compute.aws_instance.web will be replaced, as requested',
    '-/+ resource "aws_instance" "web" {',
    '      ~ id            = "i-0abc123" -> (known after apply)',
    '      ~ public_ip     = "54.xx.xx.xx" -> (known after apply)',
    '        # (10 unchanged attributes hidden)',
    '    }',
    '',
    'Plan: 1 to add, 0 to change, 1 to destroy.',
    ])

    db.h2('Common Terraform Commands')
    db.add_table(
    ['Command', 'Purpose', 'When to Use'],
    [
    ['terraform init', 'Initialize working directory', 'After adding providers, modules, or changing backend'],
    ['terraform plan', 'Preview changes', 'Before every apply; save to file for CI/CD'],
    ['terraform apply', 'Execute changes', 'After reviewing plan output'],
    ['terraform destroy', 'Delete all resources', 'Tear down an environment (lab, dev)'],
    ['terraform fmt', 'Format .tf files', 'Before every commit'],
    ['terraform validate', 'Check syntax', 'After editing .tf files'],
    ['terraform state list', 'List tracked resources', 'Auditing, debugging'],
    ['terraform state show', 'Show resource details', 'Inspecting current state'],
    ['terraform import', 'Import existing resource', 'Migrating from console-deployed infra'],
    ['terraform plan -replace', 'Force resource recreation', 'After AMI updates, certificate rotation'],
    ]
    )

    db.summary_list([
    'Inspected Terraform state to see all tracked resources and their configurations',
    'Learned terraform import for bringing existing resources under Terraform management',
    'Used -replace flag to force recreation of specific resources',
    'Reviewed the complete set of day-to-day Terraform commands',
    ])

    # =====================================================================
    # SECTION 8: Best Practices & Code Organization
    # =====================================================================

    db.h1('8. Best Practices & Code Organization')

    db.h2('Terraform Naming Conventions')
    db.add_table(
    ['Element', 'Convention', 'Example'],
    [
    ['Variables', 'snake_case, descriptive', 'vpc_cidr, instance_type, enable_monitoring'],
    ['Resources', 'snake_case, purpose-based', 'aws_vpc.main, aws_s3_bucket.app_assets'],
    ['Modules', 'snake_case, noun-based', 'module "vpc", module "security"'],
    ['Outputs', 'snake_case, resource_attribute', 'vpc_id, public_subnet_ids, web_sg_id'],
    ['Files', 'lowercase, purpose-based', 'main.tf, variables.tf, outputs.tf, vpc.tf'],
    ['Tags', 'PascalCase keys', 'Name, Environment, ManagedBy, Project'],
    ]
    )

    db.h2('Project Structure Best Practices')
    db.code_block([
    '# Recommended directory structure:',
    'fresheats-infra/',
    '\u251c\u2500\u2500 main.tf            # Provider config, backend, module calls',
    '\u251c\u2500\u2500 variables.tf       # All input variables',
    '\u251c\u2500\u2500 outputs.tf         # All outputs',
    '\u251c\u2500\u2500 locals.tf          # Computed values and maps',
    '\u251c\u2500\u2500 data.tf            # Data sources',
    '\u251c\u2500\u2500 versions.tf        # Required versions (optional, can be in main.tf)',
    '\u251c\u2500\u2500 terraform.tfvars   # Default variable values (DO NOT commit secrets)',
    '\u251c\u2500\u2500 .gitignore         # Ignore .terraform/, *.tfstate, *.tfvars',
    '\u251c\u2500\u2500 modules/',
    '\u2502   \u251c\u2500\u2500 vpc/',
    '\u2502   \u2502   \u251c\u2500\u2500 main.tf',
    '\u2502   \u2502   \u251c\u2500\u2500 variables.tf',
    '\u2502   \u2502   \u2514\u2500\u2500 outputs.tf',
    '\u2502   \u251c\u2500\u2500 security/',
    '\u2502   \u2514\u2500\u2500 compute/',
    '\u2514\u2500\u2500 environments/',
    '    \u251c\u2500\u2500 dev.tfvars',
    '    \u251c\u2500\u2500 staging.tfvars',
    '    \u2514\u2500\u2500 prod.tfvars',
    ])

    db.h2('Create .gitignore')
    db.code_block([
    "cat > .gitignore << 'EOF'",
    '# Terraform state (stored remotely, never in git)',
    '*.tfstate',
    '*.tfstate.*',
    '',
    '# Terraform working directory',
    '.terraform/',
    '.terraform.lock.hcl',
    '',
    '# Variable files with secrets',
    '*.tfvars',
    '!terraform.tfvars.example',
    '',
    '# Crash log files',
    'crash.log',
    'crash.*.log',
    '',
    '# Override files',
    'override.tf',
    'override.tf.json',
    '*_override.tf',
    '*_override.tf.json',
    'EOF',
    ])

    db.h2('Create Environment-Specific tfvars')
    db.code_block([
    '# Dev environment',
    "cat > environments/dev.tfvars << 'EOF'",
    'environment   = "dev"',
    'instance_type = "t2.micro"',
    'vpc_cidr      = "10.0.0.0/16"',
    'EOF',
    '',
    '# Production environment (same code, different values)',
    "cat > environments/prod.tfvars << 'EOF'",
    'environment   = "prod"',
    'instance_type = "t3.medium"',
    'vpc_cidr      = "10.1.0.0/16"',
    'EOF',
    '',
    '# Usage: terraform apply -var-file=environments/dev.tfvars',
    ])

    db.h2('Final Format and Validate')
    db.code_block([
    '# Format all files recursively',
    'terraform fmt -recursive',
    '',
    '# Validate',
    'terraform validate',
    ])

    db.expected_output([
    'Success! The configuration is valid.',
    ])

    db.summary_list([
    'Established naming conventions: snake_case for HCL, PascalCase for tag keys',
    'Organized files by purpose: main.tf, variables.tf, outputs.tf, locals.tf, data.tf',
    'Created .gitignore to prevent state files and secrets from being committed',
    'Used environment-specific .tfvars for dev/staging/prod differentiation',
    ])

    # =====================================================================
    # SECTION 9: Verification & Cleanup
    # =====================================================================

    db.h1('9. Verification & Cleanup')

    db.h2('Step 1 \u2014 Verify Deployed Resources')
    db.code_block([
    '# List all resources managed by Terraform',
    'terraform state list | wc -l',
    ])

    db.expected_output([
    '19',
    ])

    db.code_block([
    '# Show all outputs',
    'terraform output',
    ])

    db.expected_output([
    'db_sg_id = "sg-0abc123..."',
    'instance_public_ip = "54.xx.xx.xx"',
    'public_subnet_ids = {',
    '  "pub-a" = "subnet-0abc..."',
    '  "pub-b" = "subnet-0def..."',
    '}',
    'vpc_id = "vpc-0abc123..."',
    'web_sg_id = "sg-0def456..."',
    ])

    db.code_block([
    '# Verify VPC in AWS',
    'aws ec2 describe-vpcs --filters "Name=tag:Project,Values=FreshEats" \\',
    '    --query "Vpcs[].{VpcId: VpcId, CidrBlock: CidrBlock}" --output table',
    ])

    db.expected_output([
    '-----------------------------------',
    '|          DescribeVpcs           |',
    '+------------+--------------------+',
    '|  CidrBlock |      VpcId         |',
    '+------------+--------------------+',
    '|  10.0.0.0/16 |  vpc-0abc123def  |',
    '+------------+--------------------+',
    ])

    db.h2('Step 2 \u2014 Destroy All Resources')
    db.code_block([
    '# Preview the destruction',
    'terraform plan -destroy',
    ])

    db.expected_output([
    'Plan: 0 to add, 0 to change, 19 to destroy.',
    ])

    db.code_block([
    '# Destroy everything',
    'terraform destroy -auto-approve',
    ])

    db.expected_output([
    'module.compute.aws_instance.web: Destroying...',
    'module.compute.aws_instance.web: Still destroying... [20s elapsed]',
    'module.compute.aws_instance.web: Destruction complete after 32s',
    'module.vpc.aws_nat_gateway.this: Destroying...',
    '...',
    '',
    'Destroy complete! Resources: 19 destroyed.',
    ])

    db.code_block([
    '# Clean up the state backend (S3 bucket and DynamoDB table)',
    'ACCOUNT_ID=$(aws sts get-caller-identity --query Account --output text)',
    'aws s3 rm "s3://fresheats-terraform-state-${ACCOUNT_ID}" --recursive',
    'aws s3api delete-bucket --bucket "fresheats-terraform-state-${ACCOUNT_ID}"',
    'aws dynamodb delete-table --table-name fresheats-terraform-locks',
    '',
    '# Clean up local files',
    'rm -rf ~/fresheats-infra',
    ])

    db.expected_output([
    'delete: s3://fresheats-terraform-state-.../dev/terraform.tfstate',
    '{',
    '    "TableDescription": {',
    '        "TableStatus": "DELETING",',
    '        ...',
    '    }',
    '}',
    ])

    db.summary_list([
    'Verified all 19 resources are deployed and outputs are correct',
    'Used terraform destroy to cleanly remove all infrastructure',
    'Cleaned up the state backend (S3 bucket and DynamoDB table)',
    ])

    # =====================================================================
    # CLEANUP
    # =====================================================================

    db.h1('Cleanup')
    db.para('All resources were destroyed in Step 2 above. Verify nothing remains:')
    db.code_block([
    '# Verify no FreshEats resources remain',
    'aws ec2 describe-vpcs --filters "Name=tag:Project,Values=FreshEats" \\',
    '    --query "Vpcs[].VpcId" --output text',
    '# Expected: empty (no output)',
    ])

    db.expected_output([
    '# (no output - all resources deleted)',
    ])

    # =====================================================================
    # BEST PRACTICE NOTES
    # =====================================================================

    db.h1('Best Practice Notes')

    db.numbered('1. Remote state is non-negotiable: Never store state locally in team environments. Use S3 + DynamoDB (AWS), GCS (GCP), or Terraform Cloud.')
    db.numbered('2. Modules for everything: If you write a resource block more than once, it should be a module. Modules enforce consistency and are reviewable in PRs.')
    db.numbered('3. Pin provider versions: Use ~> (pessimistic constraint) to allow patch updates but block breaking changes. Example: "~> 5.0" allows 5.x.x but not 6.0.0.')
    db.numbered('4. Use for_each over count: for_each creates resources with meaningful names (aws_subnet.public["pub-a"]), while count creates indexed resources (aws_subnet.public[0]) that break when items are removed.')
    db.numbered('5. Default tags on the provider: Set Project, ManagedBy, and Environment as default_tags on the provider so every resource gets tagged automatically.')
    db.numbered('6. Never hardcode: Use variables, locals, and data sources instead of hardcoded values. This enables multi-environment deployments with the same code.')
    db.numbered('7. terraform plan before every apply: In CI/CD, save the plan to a file (terraform plan -out=tfplan) and apply from the saved plan (terraform apply tfplan).')
    db.numbered('8. .gitignore state and secrets: Never commit .tfstate files or .tfvars files containing secrets. Use remote state and environment variables for sensitive values.')

    db.add_table(
    ['Best Practice', 'Framework Reference', 'This Project Section'],
    [
    ['Remote state with locking', 'HashiCorp Recommended Practices', 'Section 4 (Remote State)'],
    ['Modular architecture', 'HashiCorp Module Registry Guidelines', 'Section 5 (Modules)'],
    ['Security defaults in modules', 'CIS AWS, NIST 800-171 3.13', 'Section 6 (Compute: IMDSv2, encryption)'],
    ['Version pinning', 'Terraform Best Practices', 'Section 1 (Provider config)'],
    ['DRY with for_each', 'Terraform Best Practices', 'Section 3 (VPC subnets)'],
    ['Environment separation', 'HashiCorp Workspaces Guide', 'Section 8 (tfvars per environment)'],
    ]
    )

    # =====================================================================
    # PROJECT COMPLETE
    # =====================================================================

    db.h1('Project Complete')
    db.para('You have built a production-ready Terraform project from scratch:')
    db.bullet('Terraform CLI installation and AWS provider configuration with default tags')
    db.bullet('HCL fundamentals: variables with validation, locals, data sources, outputs')
    db.bullet('Secure VPC with for_each-based subnets, IGW, NAT, and route tables')
    db.bullet('Remote state on S3 with DynamoDB locking and encryption')
    db.bullet('Three reusable modules: VPC, Security Groups, and Compute')
    db.bullet('Compute module with security defaults: IMDSv2, encrypted root volume, IAM role')
    db.bullet('S3 bucket with encryption, versioning, and public access block')
    db.bullet('Lifecycle management: plan, apply, destroy, state inspection, import')
    db.bullet('Code organization: naming conventions, file structure, .gitignore, env-specific tfvars')

    db.para(
    'These Terraform skills are the foundation for Module 4.2 (IaC Security Scanning), '
    'where you will run Checkov and tfsec against this code to catch misconfigurations '
    'before deployment.'
    )

    db.note('\U0001f4a1',
    'Next module: Module 4.2 \u2014 IaC Security Scanning. You will scan this '
    'Terraform code with Checkov, tfsec, and KICS, write custom OPA/Rego policies, '
    'and integrate security scanning into your Terraform workflow.')

    # =====================================================================
    # SAVE
    # =====================================================================


    # Save
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    db.save(
        os.path.join(base, 'docx', '5.1_Terraform-Project.docx'),
        os.path.join(base, 'markdown', '5.1_Terraform-Project.md'),
    )


if __name__ == '__main__':
    generate()
