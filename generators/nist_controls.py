"""
NIST 800-53 Rev 5 control name catalog.
Used by DocumentBuilder.nist_table() to look up official control names.
"""

NIST_CONTROLS = {
    # Access Control (AC)
    "AC-1": "Policy and Procedures",
    "AC-2": "Account Management",
    "AC-3": "Access Enforcement",
    "AC-4": "Information Flow Enforcement",
    "AC-5": "Separation of Duties",
    "AC-6": "Least Privilege",
    "AC-7": "Unsuccessful Logon Attempts",
    "AC-8": "System Use Notification",
    "AC-10": "Concurrent Session Control",
    "AC-11": "Device Lock",
    "AC-12": "Session Termination",
    "AC-14": "Permitted Actions Without Identification or Authentication",
    "AC-17": "Remote Access",
    "AC-18": "Wireless Access",
    "AC-19": "Access Control for Mobile Devices",
    "AC-20": "Use of External Systems",
    "AC-21": "Information Sharing",
    "AC-22": "Publicly Accessible Content",

    # Awareness and Training (AT)
    "AT-1": "Policy and Procedures",
    "AT-2": "Literacy Training and Awareness",
    "AT-3": "Role-Based Training",
    "AT-4": "Training Records",

    # Audit and Accountability (AU)
    "AU-2": "Event Logging",
    "AU-3": "Content of Audit Records",
    "AU-4": "Audit Log Storage Capacity",
    "AU-5": "Response to Audit Logging Process Failures",
    "AU-6": "Audit Record Review, Analysis, and Reporting",
    "AU-7": "Audit Record Reduction and Report Generation",
    "AU-8": "Time Stamps",
    "AU-9": "Protection of Audit Information",
    "AU-10": "Non-Repudiation",
    "AU-11": "Audit Record Retention",
    "AU-12": "Audit Record Generation",

    # Assessment, Authorization, and Monitoring (CA)
    "CA-2": "Control Assessments",
    "CA-3": "Information Exchange",
    "CA-5": "Plan of Action and Milestones",
    "CA-7": "Continuous Monitoring",
    "CA-8": "Penetration Testing",
    "CA-9": "Internal System Connections",

    # Configuration Management (CM)
    "CM-2": "Baseline Configuration",
    "CM-3": "Configuration Change Control",
    "CM-4": "Impact Analyses",
    "CM-5": "Access Restrictions for Change",
    "CM-6": "Configuration Settings",
    "CM-7": "Least Functionality",
    "CM-8": "System Component Inventory",
    "CM-9": "Configuration Management Plan",
    "CM-10": "Software Usage Restrictions",
    "CM-11": "User-Installed Software",

    # Contingency Planning (CP)
    "CP-1": "Policy and Procedures",
    "CP-2": "Contingency Plan",
    "CP-3": "Contingency Training",
    "CP-4": "Contingency Plan Testing",
    "CP-6": "Alternate Storage Site",
    "CP-7": "Alternate Processing Site",
    "CP-9": "System Backup",
    "CP-10": "System Recovery and Reconstitution",

    # Identification and Authentication (IA)
    "IA-2": "Identification and Authentication (Organizational Users)",
    "IA-3": "Device Identification and Authentication",
    "IA-4": "Identifier Management",
    "IA-5": "Authenticator Management",
    "IA-6": "Authentication Feedback",
    "IA-7": "Cryptographic Module Authentication",
    "IA-8": "Identification and Authentication (Non-Organizational Users)",
    "IA-11": "Re-Authentication",

    # Incident Response (IR)
    "IR-1": "Policy and Procedures",
    "IR-2": "Incident Response Training",
    "IR-3": "Incident Response Testing",
    "IR-4": "Incident Handling",
    "IR-5": "Incident Monitoring",
    "IR-6": "Incident Reporting",
    "IR-7": "Incident Response Assistance",
    "IR-8": "Incident Response Plan",

    # Maintenance (MA)
    "MA-2": "Controlled Maintenance",
    "MA-3": "Maintenance Tools",
    "MA-4": "Nonlocal Maintenance",
    "MA-5": "Maintenance Personnel",

    # Media Protection (MP)
    "MP-2": "Media Access",
    "MP-4": "Media Storage",
    "MP-5": "Media Transport",
    "MP-6": "Media Sanitization",
    "MP-7": "Media Use",

    # Physical and Environmental Protection (PE)
    "PE-3": "Physical Access Control",
    "PE-6": "Monitoring Physical Access",

    # Planning (PL)
    "PL-1": "Policy and Procedures",
    "PL-2": "System Security and Privacy Plans",
    "PL-4": "Rules of Behavior",
    "PL-8": "Security and Privacy Architectures",

    # Program Management (PM)
    "PM-1": "Information Security Program Plan",
    "PM-2": "Information Security Program Leadership Role",
    "PM-5": "System Inventory",
    "PM-6": "Measures of Performance",
    "PM-9": "Risk Management Strategy",
    "PM-10": "Authorization Process",
    "PM-11": "Mission and Business Process Definition",
    "PM-14": "Testing, Training, and Monitoring",
    "PM-28": "Risk Framing",

    # Personnel Security (PS)
    "PS-3": "Personnel Screening",
    "PS-4": "Personnel Termination",
    "PS-5": "Personnel Transfer",

    # Risk Assessment (RA)
    "RA-3": "Risk Assessment",
    "RA-5": "Vulnerability Monitoring and Scanning",
    "RA-7": "Risk Response",

    # System and Services Acquisition (SA)
    "SA-3": "System Development Life Cycle",
    "SA-4": "Acquisition Process",
    "SA-8": "Security and Privacy Engineering Principles",
    "SA-9": "External System Services",
    "SA-10": "Developer Configuration Management",
    "SA-11": "Developer Testing and Evaluation",
    "SA-12": "Supply Chain Protection",
    "SA-15": "Development Process, Standards, and Tools",
    "SA-17": "Developer Security and Privacy Architecture and Design",

    # System and Communications Protection (SC)
    "SC-2": "Separation of System and User Functionality",
    "SC-4": "Information in Shared System Resources",
    "SC-5": "Denial-of-Service Protection",
    "SC-7": "Boundary Protection",
    "SC-8": "Transmission Confidentiality and Integrity",
    "SC-10": "Network Disconnect",
    "SC-12": "Cryptographic Key Establishment and Management",
    "SC-13": "Cryptographic Protection",
    "SC-15": "Collaborative Computing Devices and Applications",
    "SC-17": "Public Key Infrastructure Certificates",
    "SC-18": "Mobile Code",
    "SC-20": "Secure Name/Address Resolution Service",
    "SC-21": "Secure Name/Address Resolution Service (Recursive or Caching Resolver)",
    "SC-22": "Architecture and Provisioning for Name/Address Resolution Service",
    "SC-23": "Session Authenticity",
    "SC-28": "Protection of Information at Rest",
    "SC-39": "Process Isolation",

    # System and Information Integrity (SI)
    "SI-2": "Flaw Remediation",
    "SI-3": "Malicious Code Protection",
    "SI-4": "System Monitoring",
    "SI-5": "Security Alerts, Advisories, and Directives",
    "SI-7": "Software, Firmware, and Information Integrity",
    "SI-10": "Information Input Validation",
    "SI-11": "Error Handling",
    "SI-12": "Information Management and Retention",
    "SI-16": "Memory Protection",

    # Supply Chain Risk Management (SR)
    "SR-3": "Supply Chain Controls and Processes",
    "SR-4": "Provenance",
    "SR-5": "Acquisition Strategies, Tools, and Methods",
    "SR-11": "Component Authenticity",
}
