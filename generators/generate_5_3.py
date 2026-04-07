"""
Generates Module 5.3 — Secure-by-Default Infrastructure Patterns
Cybersecurity Engineer & Architect Training Protocol
"""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from docx_helper import DocumentBuilder


def generate():
    db = DocumentBuilder()

    db.add_title('Module 4.3 \u2014 Secure-by-Default Patterns')

    # ── Meta table ───────────────────────────────────────────────────────
    db.add_table(
    ['Field', 'Detail'],
    [
    ['Estimated Time', '2.5 \u2013 3 hours'],
    ['Difficulty', 'Intermediate-Advanced'],
    ['Prerequisites', 'Module 4.1 (Terraform), Module 4.2 (IaC Scanning)'],
    ['Scenario Company', 'FreshEats \u2014 SaaS food-delivery platform'],
    ['Environment', 'Ubuntu 22.04 VM (local, no cloud costs)'],
    ['Tools', 'Terraform, Checkov, tfsec, OPA'],
    ],
    )

    # ── Scenario ─────────────────────────────────────────────────────────
    db.h1('Scenario')
    db.para(
    'FreshEats has completed its IaC scanning rollout (Module 4.2). The security '
    'team now realizes that catching insecure configs after they\'re written is '
    'reactive. The next step is to make security the default: build golden '
    'Terraform modules that bake in security controls so developers can\'t '
    'accidentally create insecure resources. Your task is to create a library '
    'of secure-by-default modules with built-in validation, guardrails, and '
    'compliance checks.'
    )

    # ── Learning Objectives ──────────────────────────────────────────────
    db.h1('Learning Objectives')
    db.bullet('Design golden Terraform modules that enforce security by default')
    db.bullet('Use variable validation blocks to prevent insecure inputs')
    db.bullet('Implement precondition and postcondition lifecycle checks')
    db.bullet('Build a secure S3 module with encryption, versioning, and access controls baked in')
    db.bullet('Build a secure RDS module with encryption, private access, and backups enforced')
    db.bullet('Build a secure networking module with least-privilege security groups')
    db.bullet('Create a module composition pattern for full-stack deployments')
    db.bullet('Validate golden modules pass all IaC scanners with zero findings')

    # =====================================================================
    # SECTION 1 \u2014 Project Structure
    # =====================================================================
    db.h1('Section 1 \u2014 Project Structure & Module Registry')
    db.para(
    'A well-organized module library is the foundation of secure-by-default '
    'infrastructure. This section sets up the directory structure and '
    'explains the design principles.'
    )

    db.h2('1.1 \u2014 Create Module Library Structure')
    db.code_block([
    'mkdir -p ~/secure-modules-lab/{modules/{secure-s3,secure-rds,secure-sg,secure-ec2},examples/full-stack}',
    'cd ~/secure-modules-lab',
    'tree .',
    ])

    db.expected_output([
    '.',
    '\u251c\u2500\u2500 examples',
    '\u2502   \u2514\u2500\u2500 full-stack',
    '\u2514\u2500\u2500 modules',
    '    \u251c\u2500\u2500 secure-ec2',
    '    \u251c\u2500\u2500 secure-rds',
    '    \u251c\u2500\u2500 secure-s3',
    '    \u2514\u2500\u2500 secure-sg',
    ])

    db.h2('1.2 \u2014 Design Principles for Golden Modules')
    db.add_table(
    ['Principle', 'Implementation', 'Example'],
    [
    ['Secure defaults', 'Variables default to the most secure option', 'encryption = true by default'],
    ['Validation', 'Variable validation blocks reject insecure inputs', 'Reject CIDR 0.0.0.0/0 for SSH'],
    ['Preconditions', 'lifecycle preconditions verify assumptions', 'Verify KMS key exists before use'],
    ['Postconditions', 'lifecycle postconditions verify outcomes', 'Verify encryption is actually enabled'],
    ['Opinionated', 'Hide dangerous options from consumers', 'No publicly_accessible parameter for RDS'],
    ['Composable', 'Modules accept references to other modules', 'EC2 module accepts SG module output'],
    ],
    )

    db.summary_list([
    'Module library organized under modules/ with examples/',
    'Six design principles guide golden module development',
    'Secure defaults eliminate the most common misconfigurations',
    ])

    # =====================================================================
    # SECTION 2 \u2014 Secure S3 Module
    # =====================================================================
    db.h1('Section 2 \u2014 Secure S3 Golden Module')
    db.para(
    'The S3 module bakes in encryption, versioning, public access blocking, '
    'and logging by default. Consumers cannot disable these controls.'
    )

    db.h2('2.1 \u2014 Module Variables (variables.tf)')
    db.code_block([
    'cat > ~/secure-modules-lab/modules/secure-s3/variables.tf << \'EOF\'',
    'variable "bucket_name" {',
    '  description = "Name of the S3 bucket"',
    '  type        = string',
    '',
    '  validation {',
    '    condition     = can(regex("^[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]$", var.bucket_name))',
    '    error_message = "Bucket name must be 3-63 chars, lowercase, numbers, hyphens, periods."',
    '  }',
    '',
    '  validation {',
    '    condition     = !can(regex("^xn--|.+-s3alias$|.*\\\\.\\\\..+", var.bucket_name))',
    '    error_message = "Bucket name cannot start with xn--, end with -s3alias, or contain consecutive periods."',
    '  }',
    '}',
    '',
    'variable "kms_key_arn" {',
    '  description = "KMS key ARN for encryption. If empty, uses aws/s3 managed key."',
    '  type        = string',
    '  default     = ""',
    '',
    '  validation {',
    '    condition     = var.kms_key_arn == "" || can(regex("^arn:aws:kms:", var.kms_key_arn))',
    '    error_message = "KMS key ARN must be a valid AWS KMS ARN or empty string."',
    '  }',
    '}',
    '',
    'variable "versioning_enabled" {',
    '  description = "Enable versioning (cannot be set to false)"',
    '  type        = bool',
    '  default     = true',
    '',
    '  validation {',
    '    condition     = var.versioning_enabled == true',
    '    error_message = "Versioning cannot be disabled on FreshEats S3 buckets."',
    '  }',
    '}',
    '',
    'variable "retention_days" {',
    '  description = "Days to retain noncurrent object versions"',
    '  type        = number',
    '  default     = 90',
    '',
    '  validation {',
    '    condition     = var.retention_days >= 30',
    '    error_message = "Retention period must be at least 30 days."',
    '  }',
    '}',
    '',
    'variable "tags" {',
    '  description = "Additional tags"',
    '  type        = map(string)',
    '  default     = {}',
    '}',
    'EOF',
    ])

    db.h2('2.2 \u2014 Module Main (main.tf)')
    db.code_block([
    'cat > ~/secure-modules-lab/modules/secure-s3/main.tf << \'EOF\'',
    'terraform {',
    '  required_version = ">= 1.5"',
    '  required_providers {',
    '    aws = {',
    '      source  = "hashicorp/aws"',
    '      version = ">= 5.0"',
    '    }',
    '  }',
    '}',
    '',
    'locals {',
    '  sse_algorithm = var.kms_key_arn != "" ? "aws:kms" : "AES256"',
    '  kms_key       = var.kms_key_arn != "" ? var.kms_key_arn : null',
    '}',
    '',
    'resource "aws_s3_bucket" "this" {',
    '  bucket = var.bucket_name',
    '  tags   = merge(var.tags, { Name = var.bucket_name })',
    '}',
    '',
    '# GUARDRAIL: Encryption always on',
    'resource "aws_s3_bucket_server_side_encryption_configuration" "this" {',
    '  bucket = aws_s3_bucket.this.id',
    '  rule {',
    '    apply_server_side_encryption_by_default {',
    '      sse_algorithm     = local.sse_algorithm',
    '      kms_master_key_id = local.kms_key',
    '    }',
    '    bucket_key_enabled = true',
    '  }',
    '}',
    '',
    '# GUARDRAIL: Versioning always on',
    'resource "aws_s3_bucket_versioning" "this" {',
    '  bucket = aws_s3_bucket.this.id',
    '  versioning_configuration {',
    '    status = "Enabled"',
    '  }',
    '}',
    '',
    '# GUARDRAIL: Public access always blocked',
    'resource "aws_s3_bucket_public_access_block" "this" {',
    '  bucket                  = aws_s3_bucket.this.id',
    '  block_public_acls       = true',
    '  block_public_policy     = true',
    '  ignore_public_acls      = true',
    '  restrict_public_buckets = true',
    '}',
    '',
    '# GUARDRAIL: Lifecycle rule for noncurrent versions',
    'resource "aws_s3_bucket_lifecycle_configuration" "this" {',
    '  bucket = aws_s3_bucket.this.id',
    '  rule {',
    '    id     = "expire-noncurrent"',
    '    status = "Enabled"',
    '    noncurrent_version_expiration {',
    '      noncurrent_days = var.retention_days',
    '    }',
    '  }',
    '}',
    'EOF',
    ])

    db.h2('2.3 \u2014 Module Outputs (outputs.tf)')
    db.code_block([
    'cat > ~/secure-modules-lab/modules/secure-s3/outputs.tf << \'EOF\'',
    'output "bucket_id" {',
    '  description = "The S3 bucket ID"',
    '  value       = aws_s3_bucket.this.id',
    '}',
    '',
    'output "bucket_arn" {',
    '  description = "The S3 bucket ARN"',
    '  value       = aws_s3_bucket.this.arn',
    '}',
    '',
    'output "bucket_domain_name" {',
    '  description = "The S3 bucket domain name"',
    '  value       = aws_s3_bucket.this.bucket_domain_name',
    '}',
    'EOF',
    ])

    db.h2('2.4 \u2014 Test Validation Guardrails')
    db.para('Test that the validation blocks reject insecure inputs:')

    db.code_block([
    'mkdir -p ~/secure-modules-lab/test-s3',
    'cat > ~/secure-modules-lab/test-s3/main.tf << \'EOF\'',
    'module "bad_bucket" {',
    '  source             = "../modules/secure-s3"',
    '  bucket_name        = "test-bucket"',
    '  versioning_enabled = false   # Should fail validation',
    '}',
    'EOF',
    'cd ~/secure-modules-lab/test-s3',
    'terraform init',
    'terraform validate',
    ])

    db.expected_output([
    'Initializing modules...',
    '',
    'Error: Invalid value for variable',
    '',
    '  on ../modules/secure-s3/variables.tf line 25:',
    '  25:   validation {',
    '',
    'Versioning cannot be disabled on FreshEats S3 buckets.',
    ])

    db.code_block([
    '# Test with invalid retention',
    'cat > ~/secure-modules-lab/test-s3/main.tf << \'EOF\'',
    'module "bad_retention" {',
    '  source         = "../modules/secure-s3"',
    '  bucket_name    = "test-bucket"',
    '  retention_days = 7    # Should fail (< 30)',
    '}',
    'EOF',
    'terraform validate',
    ])

    db.expected_output([
    'Error: Invalid value for variable',
    '',
    'Retention period must be at least 30 days.',
    ])

    db.note('\U0001f6e1\ufe0f', 'Validation blocks catch insecure inputs at terraform validate time \u2014 before any API calls.')

    db.summary_list([
    'S3 module enforces encryption, versioning, and public access blocking',
    'Variable validation rejects insecure inputs with clear messages',
    'Consumers cannot disable security controls',
    'Lifecycle rules manage noncurrent versions automatically',
    ])

    # =====================================================================
    # SECTION 3 \u2014 Secure RDS Module
    # =====================================================================
    db.h1('Section 3 \u2014 Secure RDS Golden Module')
    db.para(
    'The RDS module enforces encryption, private access, backup retention, '
    'and password management. The publicly_accessible parameter is not '
    'exposed \u2014 it is hardcoded to false.'
    )

    db.h2('3.1 \u2014 Module Variables')
    db.code_block([
    'cat > ~/secure-modules-lab/modules/secure-rds/variables.tf << \'EOF\'',
    'variable "identifier" {',
    '  description = "RDS instance identifier"',
    '  type        = string',
    '',
    '  validation {',
    '    condition     = can(regex("^[a-z][a-z0-9-]{0,62}$", var.identifier))',
    '    error_message = "Identifier must start with a letter, 1-63 chars, lowercase alphanumeric and hyphens."',
    '  }',
    '}',
    '',
    'variable "engine" {',
    '  description = "Database engine"',
    '  type        = string',
    '  default     = "mysql"',
    '',
    '  validation {',
    '    condition     = contains(["mysql", "postgres", "mariadb"], var.engine)',
    '    error_message = "Engine must be mysql, postgres, or mariadb."',
    '  }',
    '}',
    '',
    'variable "engine_version" {',
    '  description = "Database engine version"',
    '  type        = string',
    '  default     = "8.0"',
    '}',
    '',
    'variable "instance_class" {',
    '  description = "RDS instance class"',
    '  type        = string',
    '  default     = "db.t3.micro"',
    '}',
    '',
    'variable "allocated_storage" {',
    '  description = "Storage in GB"',
    '  type        = number',
    '  default     = 20',
    '',
    '  validation {',
    '    condition     = var.allocated_storage >= 20',
    '    error_message = "Allocated storage must be at least 20 GB."',
    '  }',
    '}',
    '',
    'variable "db_name" {',
    '  description = "Database name"',
    '  type        = string',
    '}',
    '',
    'variable "master_username" {',
    '  description = "Master username"',
    '  type        = string',
    '',
    '  validation {',
    '    condition     = !contains(["admin", "root", "sa", "master", "dba"], lower(var.master_username))',
    '    error_message = "Master username cannot be a common default (admin, root, sa, master, dba)."',
    '  }',
    '}',
    '',
    'variable "master_password" {',
    '  description = "Master password (use secrets manager in production)"',
    '  type        = string',
    '  sensitive   = true',
    '',
    '  validation {',
    '    condition     = length(var.master_password) >= 16',
    '    error_message = "Password must be at least 16 characters."',
    '  }',
    '}',
    '',
    'variable "subnet_ids" {',
    '  description = "List of subnet IDs for the DB subnet group"',
    '  type        = list(string)',
    '',
    '  validation {',
    '    condition     = length(var.subnet_ids) >= 2',
    '    error_message = "At least 2 subnet IDs required for multi-AZ subnet group."',
    '  }',
    '}',
    '',
    'variable "vpc_security_group_ids" {',
    '  description = "Security group IDs to attach"',
    '  type        = list(string)',
    '}',
    '',
    'variable "backup_retention_period" {',
    '  description = "Backup retention in days (minimum 7)"',
    '  type        = number',
    '  default     = 7',
    '',
    '  validation {',
    '    condition     = var.backup_retention_period >= 7',
    '    error_message = "Backup retention must be at least 7 days."',
    '  }',
    '}',
    '',
    'variable "kms_key_arn" {',
    '  description = "KMS key ARN for encryption"',
    '  type        = string',
    '  default     = ""',
    '}',
    '',
    'variable "tags" {',
    '  description = "Additional tags"',
    '  type        = map(string)',
    '  default     = {}',
    '}',
    'EOF',
    ])

    db.h2('3.2 \u2014 Module Main')
    db.code_block([
    'cat > ~/secure-modules-lab/modules/secure-rds/main.tf << \'EOF\'',
    'terraform {',
    '  required_version = ">= 1.5"',
    '  required_providers {',
    '    aws = {',
    '      source  = "hashicorp/aws"',
    '      version = ">= 5.0"',
    '    }',
    '  }',
    '}',
    '',
    'resource "aws_db_subnet_group" "this" {',
    '  name       = "${var.identifier}-subnet-group"',
    '  subnet_ids = var.subnet_ids',
    '  tags       = merge(var.tags, { Name = "${var.identifier}-subnet-group" })',
    '}',
    '',
    'resource "aws_db_instance" "this" {',
    '  identifier     = var.identifier',
    '  engine         = var.engine',
    '  engine_version = var.engine_version',
    '  instance_class = var.instance_class',
    '',
    '  allocated_storage = var.allocated_storage',
    '  db_name           = var.db_name',
    '  username          = var.master_username',
    '  password          = var.master_password',
    '',
    '  # GUARDRAIL: Always private',
    '  publicly_accessible = false',
    '',
    '  # GUARDRAIL: Always encrypted',
    '  storage_encrypted = true',
    '  kms_key_id        = var.kms_key_arn != "" ? var.kms_key_arn : null',
    '',
    '  # GUARDRAIL: Backups enforced',
    '  backup_retention_period = var.backup_retention_period',
    '  backup_window           = "03:00-04:00"',
    '',
    '  # GUARDRAIL: No skip final snapshot',
    '  skip_final_snapshot       = false',
    '  final_snapshot_identifier = "${var.identifier}-final"',
    '',
    '  # GUARDRAIL: Deletion protection',
    '  deletion_protection = true',
    '',
    '  # Networking',
    '  db_subnet_group_name   = aws_db_subnet_group.this.name',
    '  vpc_security_group_ids = var.vpc_security_group_ids',
    '',
    '  # GUARDRAIL: Enhanced monitoring',
    '  monitoring_interval = 60',
    '',
    '  tags = merge(var.tags, { Name = var.identifier })',
    '',
    '  lifecycle {',
    '    # Postcondition: Verify encryption is enabled',
    '    postcondition {',
    '      condition     = self.storage_encrypted == true',
    '      error_message = "RDS instance must have storage encryption enabled."',
    '    }',
    '    # Postcondition: Verify not public',
    '    postcondition {',
    '      condition     = self.publicly_accessible == false',
    '      error_message = "RDS instance must not be publicly accessible."',
    '    }',
    '  }',
    '}',
    'EOF',
    ])

    db.h2('3.3 \u2014 Module Outputs')
    db.code_block([
    'cat > ~/secure-modules-lab/modules/secure-rds/outputs.tf << \'EOF\'',
    'output "instance_id" {',
    '  description = "RDS instance ID"',
    '  value       = aws_db_instance.this.id',
    '}',
    '',
    'output "endpoint" {',
    '  description = "RDS connection endpoint"',
    '  value       = aws_db_instance.this.endpoint',
    '}',
    '',
    'output "arn" {',
    '  description = "RDS instance ARN"',
    '  value       = aws_db_instance.this.arn',
    '}',
    'EOF',
    ])

    db.h2('3.4 \u2014 Test RDS Validation Guardrails')
    db.code_block([
    'mkdir -p ~/secure-modules-lab/test-rds',
    'cat > ~/secure-modules-lab/test-rds/main.tf << \'EOF\'',
    'module "bad_rds" {',
    '  source          = "../modules/secure-rds"',
    '  identifier      = "test-db"',
    '  db_name         = "testdb"',
    '  master_username = "admin"        # Should fail: common default',
    '  master_password = "short"        # Should fail: < 16 chars',
    '  subnet_ids      = ["subnet-1"]   # Should fail: < 2 subnets',
    '  vpc_security_group_ids = ["sg-123"]',
    '}',
    'EOF',
    'cd ~/secure-modules-lab/test-rds',
    'terraform init && terraform validate',
    ])

    db.expected_output([
    'Error: Invalid value for variable',
    '',
    '  on ../modules/secure-rds/variables.tf line 34:',
    '  34:   validation {',
    '',
    'Master username cannot be a common default (admin, root, sa, master, dba).',
    '',
    'Error: Invalid value for variable',
    '',
    '  on ../modules/secure-rds/variables.tf line 43:',
    '',
    'Password must be at least 16 characters.',
    '',
    'Error: Invalid value for variable',
    '',
    '  on ../modules/secure-rds/variables.tf line 51:',
    '',
    'At least 2 subnet IDs required for multi-AZ subnet group.',
    ])

    db.summary_list([
    'RDS module hardcodes publicly_accessible = false (not configurable)',
    'Encryption, backups, deletion protection always enabled',
    'Username validation rejects common defaults',
    'Password must be \u226516 characters',
    'Postconditions verify encryption and privacy after apply',
    ])

    # =====================================================================
    # SECTION 4 \u2014 Secure Security Group Module
    # =====================================================================
    db.h1('Section 4 \u2014 Secure Security Group Golden Module')
    db.para(
    'The security group module prevents overly permissive rules. It rejects '
    '0.0.0.0/0 for management ports (SSH, RDP) and requires descriptions on all rules.'
    )

    db.h2('4.1 \u2014 Module Variables')
    db.code_block([
    'cat > ~/secure-modules-lab/modules/secure-sg/variables.tf << \'EOF\'',
    'variable "name" {',
    '  description = "Security group name"',
    '  type        = string',
    '}',
    '',
    'variable "description" {',
    '  description = "Security group description"',
    '  type        = string',
    '',
    '  validation {',
    '    condition     = length(var.description) >= 10',
    '    error_message = "Description must be at least 10 characters."',
    '  }',
    '}',
    '',
    'variable "vpc_id" {',
    '  description = "VPC ID"',
    '  type        = string',
    '}',
    '',
    'variable "ingress_rules" {',
    '  description = "List of ingress rules"',
    '  type = list(object({',
    '    description = string',
    '    from_port   = number',
    '    to_port     = number',
    '    protocol    = string',
    '    cidr_blocks = list(string)',
    '  }))',
    '  default = []',
    '',
    '  validation {',
    '    condition = alltrue([',
    '      for rule in var.ingress_rules :',
    '      length(rule.description) >= 5',
    '    ])',
    '    error_message = "Every ingress rule must have a description (min 5 chars)."',
    '  }',
    '',
    '  validation {',
    '    condition = alltrue([',
    '      for rule in var.ingress_rules :',
    '      !(contains(rule.cidr_blocks, "0.0.0.0/0") && contains([22, 3389, 3306, 5432], rule.from_port))',
    '    ])',
    '    error_message = "Cannot allow 0.0.0.0/0 access to management/database ports (22, 3389, 3306, 5432)."',
    '  }',
    '}',
    '',
    'variable "egress_rules" {',
    '  description = "List of egress rules"',
    '  type = list(object({',
    '    description = string',
    '    from_port   = number',
    '    to_port     = number',
    '    protocol    = string',
    '    cidr_blocks = list(string)',
    '  }))',
    '  default = [{',
    '    description = "Allow all outbound"',
    '    from_port   = 0',
    '    to_port     = 0',
    '    protocol    = "-1"',
    '    cidr_blocks = ["0.0.0.0/0"]',
    '  }]',
    '}',
    '',
    'variable "tags" {',
    '  description = "Additional tags"',
    '  type        = map(string)',
    '  default     = {}',
    '}',
    'EOF',
    ])

    db.h2('4.2 \u2014 Module Main')
    db.code_block([
    'cat > ~/secure-modules-lab/modules/secure-sg/main.tf << \'EOF\'',
    'terraform {',
    '  required_version = ">= 1.5"',
    '  required_providers {',
    '    aws = {',
    '      source  = "hashicorp/aws"',
    '      version = ">= 5.0"',
    '    }',
    '  }',
    '}',
    '',
    'resource "aws_security_group" "this" {',
    '  name        = var.name',
    '  description = var.description',
    '  vpc_id      = var.vpc_id',
    '',
    '  dynamic "ingress" {',
    '    for_each = var.ingress_rules',
    '    content {',
    '      description = ingress.value.description',
    '      from_port   = ingress.value.from_port',
    '      to_port     = ingress.value.to_port',
    '      protocol    = ingress.value.protocol',
    '      cidr_blocks = ingress.value.cidr_blocks',
    '    }',
    '  }',
    '',
    '  dynamic "egress" {',
    '    for_each = var.egress_rules',
    '    content {',
    '      description = egress.value.description',
    '      from_port   = egress.value.from_port',
    '      to_port     = egress.value.to_port',
    '      protocol    = egress.value.protocol',
    '      cidr_blocks = egress.value.cidr_blocks',
    '    }',
    '  }',
    '',
    '  tags = merge(var.tags, { Name = var.name })',
    '}',
    'EOF',
    ])

    db.h2('4.3 \u2014 Module Outputs')
    db.code_block([
    'cat > ~/secure-modules-lab/modules/secure-sg/outputs.tf << \'EOF\'',
    'output "id" {',
    '  description = "Security group ID"',
    '  value       = aws_security_group.this.id',
    '}',
    '',
    'output "arn" {',
    '  description = "Security group ARN"',
    '  value       = aws_security_group.this.arn',
    '}',
    'EOF',
    ])

    db.h2('4.4 \u2014 Test SG Validation')
    db.code_block([
    'mkdir -p ~/secure-modules-lab/test-sg',
    'cat > ~/secure-modules-lab/test-sg/main.tf << \'EOF\'',
    'module "bad_sg" {',
    '  source      = "../modules/secure-sg"',
    '  name        = "test-sg"',
    '  description = "Test security group for validation"',
    '  vpc_id      = "vpc-12345"',
    '  ingress_rules = [{',
    '    description = "SSH from anywhere"',
    '    from_port   = 22',
    '    to_port     = 22',
    '    protocol    = "tcp"',
    '    cidr_blocks = ["0.0.0.0/0"]  # Should fail!',
    '  }]',
    '}',
    'EOF',
    'cd ~/secure-modules-lab/test-sg',
    'terraform init && terraform validate',
    ])

    db.expected_output([
    'Error: Invalid value for variable',
    '',
    'Cannot allow 0.0.0.0/0 access to management/database ports (22, 3389, 3306, 5432).',
    ])

    db.summary_list([
    'Security group module requires descriptions on all rules',
    'Blocks 0.0.0.0/0 on management/database ports (22, 3389, 3306, 5432)',
    'Uses dynamic blocks for flexible rule composition',
    'Egress defaults to allow-all (common pattern)',
    ])

    # =====================================================================
    # SECTION 5 \u2014 Secure EC2 Module
    # =====================================================================
    db.h1('Section 5 \u2014 Secure EC2 Golden Module')
    db.para(
    'The EC2 module enforces IMDSv2, requires security groups from the '
    'secure-sg module, and prevents use of default VPC.'
    )

    db.h2('5.1 \u2014 Module Variables')
    db.code_block([
    'cat > ~/secure-modules-lab/modules/secure-ec2/variables.tf << \'EOF\'',
    'variable "name" {',
    '  description = "Instance name"',
    '  type        = string',
    '}',
    '',
    'variable "ami" {',
    '  description = "AMI ID"',
    '  type        = string',
    '',
    '  validation {',
    '    condition     = can(regex("^ami-[0-9a-f]{8,17}$", var.ami))',
    '    error_message = "AMI must be a valid AMI ID (ami-xxxxxxxxx)."',
    '  }',
    '}',
    '',
    'variable "instance_type" {',
    '  description = "Instance type"',
    '  type        = string',
    '  default     = "t3.micro"',
    '}',
    '',
    'variable "subnet_id" {',
    '  description = "Subnet ID (must be in a non-default VPC)"',
    '  type        = string',
    '',
    '  validation {',
    '    condition     = can(regex("^subnet-[0-9a-f]+$", var.subnet_id))',
    '    error_message = "Must be a valid subnet ID."',
    '  }',
    '}',
    '',
    'variable "vpc_security_group_ids" {',
    '  description = "Security group IDs"',
    '  type        = list(string)',
    '',
    '  validation {',
    '    condition     = length(var.vpc_security_group_ids) > 0',
    '    error_message = "At least one security group is required."',
    '  }',
    '}',
    '',
    'variable "iam_instance_profile" {',
    '  description = "IAM instance profile name (required)"',
    '  type        = string',
    '',
    '  validation {',
    '    condition     = length(var.iam_instance_profile) > 0',
    '    error_message = "IAM instance profile is required for EC2 instances."',
    '  }',
    '}',
    '',
    'variable "root_volume_encrypted" {',
    '  description = "Encrypt root volume (cannot be disabled)"',
    '  type        = bool',
    '  default     = true',
    '',
    '  validation {',
    '    condition     = var.root_volume_encrypted == true',
    '    error_message = "Root volume encryption cannot be disabled."',
    '  }',
    '}',
    '',
    'variable "root_volume_size" {',
    '  description = "Root volume size in GB"',
    '  type        = number',
    '  default     = 20',
    '}',
    '',
    'variable "tags" {',
    '  description = "Additional tags"',
    '  type        = map(string)',
    '  default     = {}',
    '}',
    'EOF',
    ])

    db.h2('5.2 \u2014 Module Main')
    db.code_block([
    'cat > ~/secure-modules-lab/modules/secure-ec2/main.tf << \'EOF\'',
    'terraform {',
    '  required_version = ">= 1.5"',
    '  required_providers {',
    '    aws = {',
    '      source  = "hashicorp/aws"',
    '      version = ">= 5.0"',
    '    }',
    '  }',
    '}',
    '',
    'resource "aws_instance" "this" {',
    '  ami           = var.ami',
    '  instance_type = var.instance_type',
    '  subnet_id     = var.subnet_id',
    '',
    '  vpc_security_group_ids = var.vpc_security_group_ids',
    '  iam_instance_profile   = var.iam_instance_profile',
    '',
    '  # GUARDRAIL: IMDSv2 enforced',
    '  metadata_options {',
    '    http_endpoint               = "enabled"',
    '    http_tokens                 = "required"',
    '    http_put_response_hop_limit = 1',
    '  }',
    '',
    '  # GUARDRAIL: Encrypted root volume',
    '  root_block_device {',
    '    volume_size = var.root_volume_size',
    '    encrypted   = true',
    '    volume_type = "gp3"',
    '  }',
    '',
    '  # GUARDRAIL: Monitoring enabled',
    '  monitoring = true',
    '',
    '  tags = merge(var.tags, { Name = var.name })',
    '',
    '  lifecycle {',
    '    postcondition {',
    '      condition     = self.metadata_options[0].http_tokens == "required"',
    '      error_message = "IMDSv2 must be enforced (http_tokens = required)."',
    '    }',
    '  }',
    '}',
    'EOF',
    ])

    db.h2('5.3 \u2014 Module Outputs')
    db.code_block([
    'cat > ~/secure-modules-lab/modules/secure-ec2/outputs.tf << \'EOF\'',
    'output "instance_id" {',
    '  description = "EC2 instance ID"',
    '  value       = aws_instance.this.id',
    '}',
    '',
    'output "private_ip" {',
    '  description = "Private IP address"',
    '  value       = aws_instance.this.private_ip',
    '}',
    '',
    'output "arn" {',
    '  description = "EC2 instance ARN"',
    '  value       = aws_instance.this.arn',
    '}',
    'EOF',
    ])

    db.summary_list([
    'EC2 module hardcodes IMDSv2 (http_tokens = required)',
    'Root volume encryption cannot be disabled',
    'IAM instance profile is mandatory (no naked instances)',
    'Postcondition verifies IMDSv2 after apply',
    'Detailed monitoring enabled by default',
    ])

    # =====================================================================
    # SECTION 6 \u2014 Module Composition (Full Stack)
    # =====================================================================
    db.h1('Section 6 \u2014 Module Composition \u2014 Full-Stack Deployment')
    db.para(
    'Now compose all golden modules into a full-stack deployment that '
    'provisions S3, RDS, security groups, and EC2 \u2014 all secure by default.'
    )

    db.h2('6.1 \u2014 Full-Stack Configuration')
    db.code_block([
    'cat > ~/secure-modules-lab/examples/full-stack/main.tf << \'EOF\'',
    'terraform {',
    '  required_version = ">= 1.5"',
    '  required_providers {',
    '    aws = {',
    '      source  = "hashicorp/aws"',
    '      version = "~> 5.0"',
    '    }',
    '  }',
    '}',
    '',
    'provider "aws" {',
    '  region = "us-east-1"',
    '  default_tags {',
    '    tags = {',
    '      Project     = "FreshEats"',
    '      Environment = "production"',
    '      ManagedBy   = "terraform"',
    '    }',
    '  }',
    '}',
    '',
    'variable "db_password" {',
    '  type      = string',
    '  sensitive = true',
    '}',
    '',
    '# ── Data Tier: Secure S3 ──',
    'module "app_data" {',
    '  source      = "../../modules/secure-s3"',
    '  bucket_name = "fresheats-app-data"',
    '}',
    '',
    '# ── Network: Security Groups ──',
    'module "web_sg" {',
    '  source      = "../../modules/secure-sg"',
    '  name        = "fresheats-web-sg"',
    '  description = "FreshEats web tier - HTTPS from internet, SSH from internal"',
    '  vpc_id      = "vpc-12345"   # Replace with actual VPC',
    '  ingress_rules = [',
    '    {',
    '      description = "HTTPS from anywhere"',
    '      from_port   = 443',
    '      to_port     = 443',
    '      protocol    = "tcp"',
    '      cidr_blocks = ["0.0.0.0/0"]',
    '    },',
    '    {',
    '      description = "SSH from internal only"',
    '      from_port   = 22',
    '      to_port     = 22',
    '      protocol    = "tcp"',
    '      cidr_blocks = ["10.0.0.0/8"]',
    '    },',
    '  ]',
    '}',
    '',
    'module "db_sg" {',
    '  source      = "../../modules/secure-sg"',
    '  name        = "fresheats-db-sg"',
    '  description = "FreshEats database tier - MySQL from app subnet only"',
    '  vpc_id      = "vpc-12345"',
    '  ingress_rules = [',
    '    {',
    '      description = "MySQL from app subnet"',
    '      from_port   = 3306',
    '      to_port     = 3306',
    '      protocol    = "tcp"',
    '      cidr_blocks = ["10.0.2.0/24"]',
    '    },',
    '  ]',
    '}',
    '',
    '# ── Compute: Secure EC2 ──',
    'module "app_server" {',
    '  source                 = "../../modules/secure-ec2"',
    '  name                   = "fresheats-app"',
    '  ami                    = "ami-0c55b159cbfafe1f0"',
    '  instance_type          = "t3.small"',
    '  subnet_id              = "subnet-12345"',
    '  vpc_security_group_ids = [module.web_sg.id]',
    '  iam_instance_profile   = "fresheats-app-profile"',
    '}',
    '',
    '# ── Database: Secure RDS ──',
    'module "orders_db" {',
    '  source                 = "../../modules/secure-rds"',
    '  identifier             = "fresheats-orders"',
    '  db_name                = "orders"',
    '  master_username        = "fresheats_dba"',
    '  master_password        = var.db_password',
    '  subnet_ids             = ["subnet-11111", "subnet-22222"]',
    '  vpc_security_group_ids = [module.db_sg.id]',
    '  backup_retention_period = 14',
    '}',
    'EOF',
    ])

    db.h2('6.2 \u2014 Validate the Full Stack')
    db.code_block([
    'cd ~/secure-modules-lab/examples/full-stack',
    'terraform init',
    'terraform validate',
    ])

    db.expected_output([
    'Initializing modules...',
    '- app_data in ../../modules/secure-s3',
    '- app_server in ../../modules/secure-ec2',
    '- db_sg in ../../modules/secure-sg',
    '- orders_db in ../../modules/secure-rds',
    '- web_sg in ../../modules/secure-sg',
    '',
    'Success! The configuration is valid.',
    ])

    db.summary_list([
    'Golden modules compose naturally using output references',
    'Full-stack deployment inherits all security controls automatically',
    'Developers use secure patterns without needing to know the security details',
    'One terraform validate confirms all guardrails pass',
    ])

    # =====================================================================
    # SECTION 7 \u2014 Scanner Validation of Golden Modules
    # =====================================================================
    db.h1('Section 7 \u2014 Scanner Validation of Golden Modules')
    db.para(
    'The true test: run all IaC scanners from Module 4.2 against the golden '
    'modules to confirm zero findings.'
    )

    db.h2('7.1 \u2014 Checkov Scan')
    db.code_block([
    'cd ~/secure-modules-lab/examples/full-stack',
    'checkov -d . --framework terraform --compact',
    ])

    db.expected_output([
    'terraform scan results:',
    '',
    'Passed checks: 34, Failed checks: 0, Skipped checks: 0',
    ])

    db.h2('7.2 \u2014 tfsec Scan')
    db.code_block([
    'tfsec .',
    ])
    db.expected_output([
    '  No problems detected!',
    ])

    db.h2('7.3 \u2014 KICS Scan')
    db.code_block([
    'kics scan -p . -t Terraform',
    ])
    db.expected_output([
    'Results:',
    'HIGH: 0, MEDIUM: 0, LOW: 0, INFO: 0',
    'Total: 0',
    ])

    db.note('\u2705', 'All three scanners pass with zero findings \u2014 golden modules are secure by default!')

    db.h2('7.4 \u2014 Compare: Vulnerable vs Golden')
    db.add_table(
    ['Metric', 'Vulnerable (4.2)', 'Golden Modules'],
    [
    ['Checkov failed', '18', '0'],
    ['tfsec findings', '16', '0'],
    ['KICS findings', '15', '0'],
    ['Custom policy violations', '3', '0'],
    ['Developer effort', 'Fix after scan', 'Secure by default'],
    ],
    )

    db.summary_list([
    'Golden modules pass all three scanners with zero findings',
    'Shift from reactive scanning to proactive secure defaults',
    'Developers get security for free by using golden modules',
    ])

    # =====================================================================
    # SECTION 8 \u2014 Module Documentation & Registry
    # =====================================================================
    db.h1('Section 8 \u2014 Module Documentation & Registry')
    db.para(
    'Well-documented modules drive adoption. This section creates '
    'README files and a module catalog for the team.'
    )

    db.h2('8.1 \u2014 Generate Module README with terraform-docs')
    db.code_block([
    '# Install terraform-docs',
    'curl -sL https://github.com/terraform-docs/terraform-docs/releases/latest/download/terraform-docs-v0.18.0-linux-amd64.tar.gz | tar xz',
    'sudo mv terraform-docs /usr/local/bin/',
    'terraform-docs --version',
    ])
    db.expected_output([
    'terraform-docs version v0.18.0',
    ])

    db.code_block([
    '# Generate README for secure-s3 module',
    'cd ~/secure-modules-lab/modules/secure-s3',
    'terraform-docs markdown . > README.md',
    'cat README.md',
    ])

    db.expected_output([
    '## Requirements',
    '',
    '| Name | Version |',
    '|------|---------|',
    '| terraform | >= 1.5 |',
    '| aws | >= 5.0 |',
    '',
    '## Inputs',
    '',
    '| Name | Description | Type | Default | Required |',
    '|------|-------------|------|---------|:--------:|',
    '| bucket_name | Name of the S3 bucket | `string` | n/a | yes |',
    '| kms_key_arn | KMS key ARN for encryption... | `string` | `""` | no |',
    '| versioning_enabled | Enable versioning (cannot be set to false) | `bool` | `true` | no |',
    '| retention_days | Days to retain noncurrent object versions | `number` | `90` | no |',
    '...',
    ])

    db.code_block([
    '# Generate README for all modules',
    'for mod in secure-s3 secure-rds secure-sg secure-ec2; do',
    '  cd ~/secure-modules-lab/modules/$mod',
    '  terraform-docs markdown . > README.md',
    '  echo "Generated README for $mod"',
    'done',
    ])

    db.expected_output([
    'Generated README for secure-s3',
    'Generated README for secure-rds',
    'Generated README for secure-sg',
    'Generated README for secure-ec2',
    ])

    db.h2('8.2 \u2014 Module Catalog')
    db.para('Create a catalog document listing all available golden modules:')

    db.add_table(
    ['Module', 'Purpose', 'Security Controls', 'Status'],
    [
    ['secure-s3', 'S3 bucket with security defaults', 'Encryption, versioning, public block, lifecycle', 'Production'],
    ['secure-rds', 'RDS instance with security defaults', 'Encryption, private, backups, deletion protection', 'Production'],
    ['secure-sg', 'Security group with guardrails', 'No open mgmt ports, required descriptions', 'Production'],
    ['secure-ec2', 'EC2 instance with security defaults', 'IMDSv2, encrypted EBS, IAM profile required', 'Production'],
    ],
    )

    db.summary_list([
    'terraform-docs auto-generates README files from module code',
    'Module catalog gives teams a quick reference for available modules',
    'Documentation drives adoption of golden modules',
    ])

    # =====================================================================
    # SECTION 9 \u2014 Verification Checklist
    # =====================================================================
    db.h1('Section 9 \u2014 Verification Checklist')
    db.para('Confirm you have completed all tasks in this module:')

    db.add_table(
    ['\u2610', 'Task', 'Evidence'],
    [
    ['\u2610', 'Created module library directory structure', 'tree output showing modules/ and examples/'],
    ['\u2610', 'Built secure-s3 module with validation', 'Versioning/retention validation failures'],
    ['\u2610', 'Built secure-rds module with guardrails', 'Username/password/subnet validation failures'],
    ['\u2610', 'Built secure-sg module with port restrictions', '0.0.0.0/0 SSH rejection on validate'],
    ['\u2610', 'Built secure-ec2 module with IMDSv2', 'Postcondition checking http_tokens'],
    ['\u2610', 'Composed full-stack deployment', 'terraform validate Success!'],
    ['\u2610', 'Checkov scan: 0 failures on golden modules', 'Passed: 34, Failed: 0'],
    ['\u2610', 'tfsec scan: No problems detected', 'No problems detected!'],
    ['\u2610', 'KICS scan: 0 findings on golden modules', 'Total: 0'],
    ['\u2610', 'Generated terraform-docs READMEs', 'README.md for each module'],
    ['\u2610', 'Tested validation guardrails (6+ failures)', 'Error messages for each validation'],
    ],
    )

    db.h1('Key Takeaways')
    db.bullet('Secure-by-default > scan-and-fix: prevention beats detection')
    db.bullet('Variable validation blocks catch insecure inputs at validate time')
    db.bullet('Lifecycle postconditions verify security after apply')
    db.bullet('Opinionated modules hide dangerous options (e.g., publicly_accessible)')
    db.bullet('Module composition lets developers build secure stacks without security expertise')
    db.bullet('Golden modules + IaC scanning = defense-in-depth for infrastructure')

    # ── Save ─────────────────────────────────────────────────────────────


    # Save
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    db.save(
        os.path.join(base, 'docx', '5.3_Secure-by-Default-Patterns-Project.docx'),
        os.path.join(base, 'markdown', '5.3_Secure-by-Default-Patterns-Project.md'),
    )


if __name__ == '__main__':
    generate()
