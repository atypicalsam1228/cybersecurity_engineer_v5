"""
Generates Module 9.1 — Security Monitoring & Observability
Cybersecurity Engineer & Architect Training Protocol
"""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from docx_helper import DocumentBuilder


def generate():
    db = DocumentBuilder()


    # ── Title & Subtitle ──
    db.add_title("Security Monitoring & Observability")
    db.para("Module 8.1 — Deploying Security-Focused Monitoring Stacks")
    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # 1. PROJECT OVERVIEW
    # ══════════════════════════════════════════════════════════════
    db.h1("Project Overview")

    # ── Scenario ──
    db.h2("Scenario")
    db.para(
    "ShopGuard is a mid-sized e-commerce company processing over 50,000 transactions daily. "
    "After a recent breach — attackers maintained persistence for 47 days before detection — "
    "the post-incident review revealed that ShopGuard had virtually no security monitoring in "
    "place. There were no centralized logs, no alerting on suspicious activity, no dashboards "
    "for security operations, and no metrics collection from critical infrastructure. The CISO "
    "has mandated the deployment of a comprehensive security monitoring and observability stack "
    "that provides real-time visibility into infrastructure health, security events, and "
    "application-level threats. Your mission is to build this stack from scratch."
    )

    # ── Our Solution ──
    db.h2("Our Solution")
    db.para(
    "We will deploy a full security monitoring and observability platform using industry-standard "
    "open-source tools and cloud-native services. The architecture follows a layered approach: "
    "Prometheus and Node Exporter collect infrastructure metrics, Grafana provides visualization "
    "and dashboarding, Loki and Promtail handle log aggregation, Alertmanager routes security "
    "alerts, and AWS CloudWatch extends monitoring into cloud infrastructure. A custom Flask "
    "application demonstrates application-level security instrumentation. The entire stack is "
    "orchestrated via Docker Compose for reproducibility and rapid deployment."
    )

    # ── About the Project ──
    db.h2("About the Project")
    db.bullet("Operating System: Ubuntu 22.04 LTS")
    db.bullet("Environment: Docker Compose (primary) + AWS for cloud-native monitoring")
    db.bullet("Difficulty: Advanced")
    db.bullet("Prerequisites: Module 2.2 (Network Security), Module 3.1 (Cloud Foundations), Module 5.1 (Container Security)")
    db.bullet("AWS Services Used: CloudWatch, CloudWatch Logs, CloudWatch Alarms, CloudWatch Logs Insights")

    # ── Steps To Be Performed ──
    db.h2("Steps To Be Performed")
    db.numbered("Deploy Prometheus and Node Exporter for infrastructure metrics collection")
    db.numbered("Configure Grafana dashboards for security-focused visualization")
    db.numbered("Deploy Loki and Promtail for centralized log aggregation")
    db.numbered("Build SIEM-style alert rules and security event correlation")
    db.numbered("Configure cloud-native monitoring with AWS CloudWatch")
    db.numbered("Instrument a Flask application with custom security metrics")
    db.numbered("Build a comprehensive Security Operations Center (SOC) dashboard")
    db.numbered("Verify all components, test the alert pipeline, and clean up")

    # ── Tools & Technologies ──
    db.h2("Tools & Technologies Used")
    db.add_table(
    ["Tool / Service", "Purpose", "Version / Notes"],
    [
    ["Prometheus", "Time-series metrics collection and querying", "v2.48+ (Docker)"],
    ["Grafana", "Visualization, dashboards, and alerting UI", "v10.2+ (Docker)"],
    ["Loki", "Log aggregation system (like Prometheus for logs)", "v2.9+ (Docker)"],
    ["Promtail", "Log shipping agent for Loki", "v2.9+ (Docker)"],
    ["ELK Stack", "Alternative log pipeline reference (Elasticsearch, Logstash, Kibana)", "v8.x reference"],
    ["Alertmanager", "Alert routing, deduplication, and notification", "v0.26+ (Docker)"],
    ["Node Exporter", "Linux host metrics exporter for Prometheus", "v1.7+ (Docker)"],
    ["AWS CloudWatch", "Cloud-native metrics, logs, alarms, and dashboards", "AWS-native"],
    ["Flask + prometheus_client", "Python app instrumentation with security metrics", "Flask 3.x / prom-client 0.20+"],
    ["Docker Compose", "Container orchestration for monitoring stack", "v2.23+"],
    ["curl / jq", "API interaction and JSON parsing", "CLI utilities"],
    ]
    )

    # ── Estimated Time & Cost ──
    db.h2("Estimated Time & Cost")
    db.para("Estimated Time: 3 – 4 hours (hands-on lab)")
    db.para(
    "Estimated AWS Cost: $1 – $3 if CloudWatch resources are cleaned up promptly. "
    "CloudWatch basic monitoring is free-tier eligible; custom metrics and log ingestion "
    "incur small charges. The local Docker Compose stack has no cloud cost. "
    "The cleanup section at the end is critical to avoid ongoing charges."
    )

    # ── Architectural Diagram ──
    db.h2("Architectural Diagram")
    db.add_diagram(
    "┌──────────────────────────────────────────────────────────────────────┐\n"
    "│              ShopGuard Security Monitoring Stack                      │\n"
    "├──────────────────────────────────────────────────────────────────────┤\n"
    "│                                                                      │\n"
    "│  ┌─────────────┐  ┌──────────────┐  ┌──────────────┐                │\n"
    "│  │ Node        │  │ Promtail     │  │ Flask App    │   DATA         │\n"
    "│  │ Exporter    │  │ (log agent)  │  │ (prom client)│   SOURCES      │\n"
    "│  │ :9100       │  │              │  │ :5000        │                │\n"
    "│  └──────┬──────┘  └──────┬───────┘  └──────┬───────┘                │\n"
    "│         │                │                  │                        │\n"
    "│         ▼                ▼                  ▼                        │\n"
    "│  ┌─────────────┐  ┌──────────────┐  ┌──────────────┐                │\n"
    "│  │ Prometheus  │  │    Loki      │  │ Prometheus   │   COLLECTION   │\n"
    "│  │ :9090       │  │    :3100     │  │ (scrape)     │   & STORAGE    │\n"
    "│  └──────┬──────┘  └──────┬───────┘  └──────┬───────┘                │\n"
    "│         │                │                  │                        │\n"
    "│         ▼                ▼                  ▼                        │\n"
    "│  ┌──────────────────────────────────────────────────┐                │\n"
    "│  │                  Grafana :3000                    │   VISUALIZE   │\n"
    "│  │  (Dashboards + Alerting + Data Sources)          │   & ALERT     │\n"
    "│  └──────────────────────┬───────────────────────────┘                │\n"
    "│                         │                                            │\n"
    "│                         ▼                                            │\n"
    "│  ┌──────────────────────────────────────────────────┐                │\n"
    "│  │              Alertmanager :9093                   │   NOTIFY      │\n"
    "│  │  (Slack / Email / PagerDuty / Webhook)           │                │\n"
    "│  └──────────────────────────────────────────────────┘                │\n"
    "│                                                                      │\n"
    "│  ┌──────────────────────────────────────────────────┐                │\n"
    "│  │         AWS CloudWatch (cloud-native)            │   CLOUD       │\n"
    "│  │  (Metrics + Logs + Alarms + Dashboard)           │   MONITORING  │\n"
    "│  └──────────────────────────────────────────────────┘                │\n"
    "│                                                                      │\n"
    "└──────────────────────────────────────────────────────────────────────┘"
    )

    # ── Final Result ──
    db.h2("Final Result")
    db.para(
    "By the end of this project you will have a fully operational security monitoring and "
    "observability platform that includes: (1) Prometheus collecting infrastructure metrics "
    "from Node Exporter and custom application endpoints, (2) Grafana dashboards providing "
    "real-time security visibility, (3) Loki aggregating security-relevant logs from auth.log "
    "and syslog, (4) Alertmanager routing security alerts for brute-force attempts and "
    "privilege escalation, (5) AWS CloudWatch providing cloud-native monitoring with custom "
    "alarms, and (6) a comprehensive SOC dashboard consolidating all security telemetry into "
    "a single pane of glass. ShopGuard will never again have a 47-day dwell time."
    )
    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # 2. PROMETHEUS & NODE EXPORTER
    # ══════════════════════════════════════════════════════════════
    db.h1("Step 1 — Prometheus & Node Exporter")

    db.para(
    "Prometheus is the foundation of our monitoring stack. It scrapes metrics from instrumented "
    "targets at regular intervals, stores them in a time-series database, and provides PromQL "
    "for powerful querying. Node Exporter exposes Linux host metrics (CPU, memory, disk, network) "
    "that are critical for detecting resource-based attacks and infrastructure anomalies."
    )

    db.h2("1.1 — Create the Project Directory Structure")

    db.code_block(
    "mkdir -p ~/shopguard-monitoring/{prometheus,grafana,loki,alertmanager,app}\n"
    "cd ~/shopguard-monitoring && tree -L 1",

    ".\n"
    "├── alertmanager\n"
    "├── app\n"
    "├── grafana\n"
    "├── loki\n"
    "└── prometheus\n"
    "\n"
    "5 directories, 0 files"
    )

    db.h2("1.2 — Create the Docker Compose File")

    db.para("Create the base docker-compose.yml with Prometheus and Node Exporter services.")

    db.code_block(
    "cat > ~/shopguard-monitoring/docker-compose.yml << 'EOF'\n"
    "version: '3.8'\n"
    "\n"
    "networks:\n"
    "  monitoring:\n"
    "    driver: bridge\n"
    "\n"
    "volumes:\n"
    "  prometheus_data:\n"
    "  grafana_data:\n"
    "  loki_data:\n"
    "\n"
    "services:\n"
    "  prometheus:\n"
    "    image: prom/prometheus:v2.48.1\n"
    "    container_name: shopguard-prometheus\n"
    "    ports:\n"
    "      - '9090:9090'\n"
    "    volumes:\n"
    "      - ./prometheus/prometheus.yml:/etc/prometheus/prometheus.yml\n"
    "      - ./prometheus/alert_rules.yml:/etc/prometheus/alert_rules.yml\n"
    "      - ./prometheus/recording_rules.yml:/etc/prometheus/recording_rules.yml\n"
    "      - prometheus_data:/prometheus\n"
    "    command:\n"
    "      - '--config.file=/etc/prometheus/prometheus.yml'\n"
    "      - '--storage.tsdb.retention.time=30d'\n"
    "      - '--web.enable-lifecycle'\n"
    "    networks:\n"
    "      - monitoring\n"
    "    restart: unless-stopped\n"
    "\n"
    "  node-exporter:\n"
    "    image: prom/node-exporter:v1.7.0\n"
    "    container_name: shopguard-node-exporter\n"
    "    ports:\n"
    "      - '9100:9100'\n"
    "    volumes:\n"
    "      - /proc:/host/proc:ro\n"
    "      - /sys:/host/sys:ro\n"
    "      - /:/rootfs:ro\n"
    "    command:\n"
    "      - '--path.procfs=/host/proc'\n"
    "      - '--path.sysfs=/host/sys'\n"
    "      - '--path.rootfs=/rootfs'\n"
    "      - '--collector.filesystem.mount-points-exclude=^/(sys|proc|dev|host|etc)($$|/)'\n"
    "    networks:\n"
    "      - monitoring\n"
    "    restart: unless-stopped\n"
    "EOF",

    "# docker-compose.yml created successfully"
    )

    db.h2("1.3 — Configure Prometheus Scrape Targets")

    db.code_block(
    "cat > ~/shopguard-monitoring/prometheus/prometheus.yml << 'EOF'\n"
    "global:\n"
    "  scrape_interval: 15s\n"
    "  evaluation_interval: 15s\n"
    "  scrape_timeout: 10s\n"
    "\n"
    "rule_files:\n"
    "  - 'alert_rules.yml'\n"
    "  - 'recording_rules.yml'\n"
    "\n"
    "alerting:\n"
    "  alertmanagers:\n"
    "    - static_configs:\n"
    "        - targets:\n"
    "            - 'alertmanager:9093'\n"
    "\n"
    "scrape_configs:\n"
    "  - job_name: 'prometheus'\n"
    "    static_configs:\n"
    "      - targets: ['localhost:9090']\n"
    "        labels:\n"
    "          environment: 'production'\n"
    "\n"
    "  - job_name: 'node-exporter'\n"
    "    static_configs:\n"
    "      - targets: ['node-exporter:9100']\n"
    "        labels:\n"
    "          environment: 'production'\n"
    "          role: 'infrastructure'\n"
    "\n"
    "  - job_name: 'shopguard-app'\n"
    "    static_configs:\n"
    "      - targets: ['shopguard-app:5000']\n"
    "        labels:\n"
    "          environment: 'production'\n"
    "          role: 'application'\n"
    "    metrics_path: '/metrics'\n"
    "EOF",

    "# prometheus.yml created successfully"
    )

    db.h2("1.4 — Create Placeholder Rule Files")

    db.code_block(
    "# Create empty rule files so Prometheus starts without errors\n"
    "cat > ~/shopguard-monitoring/prometheus/alert_rules.yml << 'EOF'\n"
    "groups: []\n"
    "EOF\n"
    "\n"
    "cat > ~/shopguard-monitoring/prometheus/recording_rules.yml << 'EOF'\n"
    "groups: []\n"
    "EOF\n"
    "\n"
    "ls -la ~/shopguard-monitoring/prometheus/",

    "total 20\n"
    "drwxr-xr-x 2 ubuntu ubuntu 4096 Mar 15 10:01 .\n"
    "drwxr-xr-x 7 ubuntu ubuntu 4096 Mar 15 10:00 ..\n"
    "-rw-r--r-- 1 ubuntu ubuntu   11 Mar 15 10:01 alert_rules.yml\n"
    "-rw-r--r-- 1 ubuntu ubuntu  714 Mar 15 10:00 prometheus.yml\n"
    "-rw-r--r-- 1 ubuntu ubuntu   11 Mar 15 10:01 recording_rules.yml"
    )

    db.h2("1.5 — Launch Prometheus & Node Exporter")

    db.code_block(
    "cd ~/shopguard-monitoring && docker compose up -d prometheus node-exporter",

    "[+] Running 3/3\n"
    " ✔ Network shopguard-monitoring_monitoring  Created     0.1s\n"
    " ✔ Container shopguard-node-exporter         Started     1.2s\n"
    " ✔ Container shopguard-prometheus             Started     1.4s"
    )

    db.code_block(
    "docker compose ps",

    "NAME                        IMAGE                        STATUS          PORTS\n"
    "shopguard-node-exporter     prom/node-exporter:v1.7.0    Up 12 seconds   0.0.0.0:9100->9100/tcp\n"
    "shopguard-prometheus        prom/prometheus:v2.48.1       Up 10 seconds   0.0.0.0:9090->9090/tcp"
    )

    db.h2("1.6 — Verify Prometheus Is Collecting Metrics")

    db.code_block(
    "# Check Prometheus targets are UP\n"
    "curl -s http://localhost:9090/api/v1/targets | jq '.data.activeTargets[] | {job: .labels.job, health: .health}'",

    "{\n"
    '  "job": "prometheus",\n'
    '  "health": "up"\n'
    "}\n"
    "{\n"
    '  "job": "node-exporter",\n'
    '  "health": "up"\n'
    "}"
    )

    db.code_block(
    "# Query CPU usage via PromQL\n"
    "curl -s 'http://localhost:9090/api/v1/query?query=100-(avg(rate(node_cpu_seconds_total{mode=\"idle\"}[5m]))*100)' | jq '.data.result[0].value[1]'",

    '"12.453921568627452"'
    )

    db.code_block(
    "# Query memory usage via PromQL\n"
    "curl -s 'http://localhost:9090/api/v1/query?query=(1-(node_memory_MemAvailable_bytes/node_memory_MemTotal_bytes))*100' | jq '.data.result[0].value[1]'",

    '"34.82917340567812"'
    )

    db.code_block(
    "# Query disk usage via PromQL\n"
    "curl -s 'http://localhost:9090/api/v1/query?query=(1-(node_filesystem_avail_bytes{mountpoint=\"/\"}/node_filesystem_size_bytes{mountpoint=\"/\"}))*100' | jq '.data.result[0].value[1]'",

    '"28.194756023487190"'
    )

    db.code_block(
    "# Query network received bytes rate\n"
    "curl -s 'http://localhost:9090/api/v1/query?query=rate(node_network_receive_bytes_total{device=\"eth0\"}[5m])' | jq '.data.result[0].value[1]'",

    '"154832.46712018141"'
    )

    db.code_block(
    "# Check Prometheus TSDB status\n"
    "curl -s http://localhost:9090/api/v1/status/tsdb | jq '{seriesCount: .data.headStats.numSeries, chunkCount: .data.headStats.numChunks}'",

    "{\n"
    '  "seriesCount": 847,\n'
    '  "chunkCount": 1694\n'
    "}"
    )
    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # 3. GRAFANA DASHBOARDS
    # ══════════════════════════════════════════════════════════════
    db.h1("Step 2 — Grafana Dashboards")

    db.para(
    "Grafana is the visualization layer of our monitoring stack. It connects to Prometheus "
    "and Loki as data sources and provides rich dashboards for security operations teams. "
    "We will deploy Grafana via Docker, configure data sources via the API, import community "
    "dashboards, and create a custom security-focused dashboard."
    )

    db.h2("2.1 — Add Grafana to Docker Compose")

    db.code_block(
    "cat >> ~/shopguard-monitoring/docker-compose.yml << 'EOF'\n"
    "\n"
    "  grafana:\n"
    "    image: grafana/grafana:10.2.3\n"
    "    container_name: shopguard-grafana\n"
    "    ports:\n"
    "      - '3000:3000'\n"
    "    volumes:\n"
    "      - grafana_data:/var/lib/grafana\n"
    "    environment:\n"
    "      - GF_SECURITY_ADMIN_USER=admin\n"
    "      - GF_SECURITY_ADMIN_PASSWORD=ShopGuard2024!\n"
    "      - GF_USERS_ALLOW_SIGN_UP=false\n"
    "      - GF_AUTH_ANONYMOUS_ENABLED=false\n"
    "      - GF_SECURITY_COOKIE_SECURE=true\n"
    "      - GF_SECURITY_STRICT_TRANSPORT_SECURITY=true\n"
    "    networks:\n"
    "      - monitoring\n"
    "    depends_on:\n"
    "      - prometheus\n"
    "    restart: unless-stopped\n"
    "EOF",

    "# Grafana service appended to docker-compose.yml"
    )

    db.h2("2.2 — Deploy Grafana")

    db.code_block(
    "cd ~/shopguard-monitoring && docker compose up -d grafana",

    "[+] Running 1/1\n"
    " ✔ Container shopguard-grafana  Started     1.8s"
    )

    db.code_block(
    "# Wait for Grafana to be ready\n"
    "until curl -sf http://localhost:3000/api/health > /dev/null 2>&1; do sleep 2; done\n"
    "curl -s http://localhost:3000/api/health | jq .",

    "{\n"
    '  "commit": "b2b23e0644",\n'
    '  "database": "ok",\n'
    '  "version": "10.2.3"\n'
    "}"
    )

    db.h2("2.3 — Configure Prometheus Data Source via API")

    db.code_block(
    "curl -s -X POST http://admin:ShopGuard2024!@localhost:3000/api/datasources \\\n"
    "  -H 'Content-Type: application/json' \\\n"
    "  -d '{\n"
    '    "name": "Prometheus",\n'
    '    "type": "prometheus",\n'
    '    "url": "http://prometheus:9090",\n'
    '    "access": "proxy",\n'
    '    "isDefault": true\n'
    "  }' | jq .",

    "{\n"
    '  "datasource": {\n'
    '    "id": 1,\n'
    '    "uid": "prometheus-uid",\n'
    '    "orgId": 1,\n'
    '    "name": "Prometheus",\n'
    '    "type": "prometheus",\n'
    '    "typeLogoUrl": "",\n'
    '    "access": "proxy",\n'
    '    "url": "http://prometheus:9090",\n'
    '    "isDefault": true\n'
    "  },\n"
    '  "id": 1,\n'
    '  "message": "Datasource added",\n'
    '  "name": "Prometheus"\n'
    "}"
    )

    db.h2("2.4 — Import Node Exporter Full Dashboard")

    db.code_block(
    "# Import the popular Node Exporter Full dashboard (ID: 1860)\n"
    "curl -s -X POST http://admin:ShopGuard2024!@localhost:3000/api/dashboards/import \\\n"
    "  -H 'Content-Type: application/json' \\\n"
    "  -d '{\n"
    '    "dashboard": {\n'
    '      "id": null,\n'
    '      "uid": null,\n'
    '      "title": "Node Exporter Full",\n'
    '      "tags": ["linux", "node-exporter", "infrastructure"],\n'
    '      "timezone": "browser",\n'
    '      "schemaVersion": 16,\n'
    '      "version": 0\n'
    "    },\n"
    '    "overwrite": true,\n'
    '    "inputs": [{\n'
    '      "name": "DS_PROMETHEUS",\n'
    '      "type": "datasource",\n'
    '      "pluginId": "prometheus",\n'
    '      "value": "Prometheus"\n'
    "    }],\n"
    '    "folderId": 0\n'
    "  }' | jq '{status: .status, uid: .uid, url: .importedUrl}'",

    "{\n"
    '  "status": "success",\n'
    '  "uid": "rYdddlPWk",\n'
    '  "url": "/d/rYdddlPWk/node-exporter-full"\n'
    "}"
    )

    db.h2("2.5 — Create a Custom Security Overview Dashboard")

    db.code_block(
    "cat > /tmp/security-overview-dashboard.json << 'DASHEOF'\n"
    "{\n"
    '  "dashboard": {\n'
    '    "id": null,\n'
    '    "uid": "shopguard-security-overview",\n'
    '    "title": "ShopGuard Security Overview",\n'
    '    "tags": ["security", "shopguard", "overview"],\n'
    '    "timezone": "browser",\n'
    '    "schemaVersion": 39,\n'
    '    "version": 0,\n'
    '    "refresh": "30s",\n'
    '    "panels": [\n'
    "      {\n"
    '        "id": 1,\n'
    '        "title": "CPU Usage %",\n'
    '        "type": "gauge",\n'
    '        "gridPos": {"h": 8, "w": 6, "x": 0, "y": 0},\n'
    '        "targets": [{\n'
    '          "expr": "100 - (avg(rate(node_cpu_seconds_total{mode=\\"idle\\"}[5m])) * 100)",\n'
    '          "refId": "A"\n'
    "        }]\n"
    "      },\n"
    "      {\n"
    '        "id": 2,\n'
    '        "title": "Memory Usage %",\n'
    '        "type": "gauge",\n'
    '        "gridPos": {"h": 8, "w": 6, "x": 6, "y": 0},\n'
    '        "targets": [{\n'
    '          "expr": "(1 - (node_memory_MemAvailable_bytes / node_memory_MemTotal_bytes)) * 100",\n'
    '          "refId": "A"\n'
    "        }]\n"
    "      },\n"
    "      {\n"
    '        "id": 3,\n'
    '        "title": "Open File Descriptors",\n'
    '        "type": "stat",\n'
    '        "gridPos": {"h": 8, "w": 6, "x": 12, "y": 0},\n'
    '        "targets": [{\n'
    '          "expr": "node_filefd_allocated",\n'
    '          "refId": "A"\n'
    "        }]\n"
    "      },\n"
    "      {\n"
    '        "id": 4,\n'
    '        "title": "Network Traffic (bytes/sec)",\n'
    '        "type": "timeseries",\n'
    '        "gridPos": {"h": 8, "w": 6, "x": 18, "y": 0},\n'
    '        "targets": [\n'
    "          {\n"
    '            "expr": "rate(node_network_receive_bytes_total{device=\\"eth0\\"}[5m])",\n'
    '            "legendFormat": "Received",\n'
    '            "refId": "A"\n'
    "          },\n"
    "          {\n"
    '            "expr": "rate(node_network_transmit_bytes_total{device=\\"eth0\\"}[5m])",\n'
    '            "legendFormat": "Transmitted",\n'
    '            "refId": "B"\n'
    "          }\n"
    "        ]\n"
    "      }\n"
    "    ]\n"
    "  },\n"
    '  "overwrite": true,\n'
    '  "folderId": 0\n'
    "}\n"
    "DASHEOF\n"
    "\n"
    "curl -s -X POST http://admin:ShopGuard2024!@localhost:3000/api/dashboards/db \\\n"
    "  -H 'Content-Type: application/json' \\\n"
    "  -d @/tmp/security-overview-dashboard.json | jq '{status: .status, uid: .uid, url: .url}'",

    "{\n"
    '  "status": "success",\n'
    '  "uid": "shopguard-security-overview",\n'
    '  "url": "/d/shopguard-security-overview/shopguard-security-overview"\n'
    "}"
    )

    db.code_block(
    "# List all dashboards\n"
    "curl -s http://admin:ShopGuard2024!@localhost:3000/api/search?type=dash-db | jq '.[].title'",

    '"Node Exporter Full"\n'
    '"ShopGuard Security Overview"'
    )
    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # 4. LOG AGGREGATION (LOKI / PROMTAIL)
    # ══════════════════════════════════════════════════════════════
    db.h1("Step 3 — Log Aggregation with Loki & Promtail")

    db.para(
    "Loki is a horizontally-scalable, highly-available log aggregation system inspired by "
    "Prometheus. Paired with Promtail (the log shipping agent), it collects logs from "
    "auth.log, syslog, and application logs, making them queryable via LogQL in Grafana. "
    "For security teams, centralized log aggregation is essential for threat hunting, "
    "incident investigation, and compliance."
    )

    db.h2("3.1 — Create Loki Configuration")

    db.code_block(
    "cat > ~/shopguard-monitoring/loki/loki-config.yml << 'EOF'\n"
    "auth_enabled: false\n"
    "\n"
    "server:\n"
    "  http_listen_port: 3100\n"
    "  grpc_listen_port: 9096\n"
    "\n"
    "common:\n"
    "  instance_addr: 127.0.0.1\n"
    "  path_prefix: /tmp/loki\n"
    "  storage:\n"
    "    filesystem:\n"
    "      chunks_directory: /tmp/loki/chunks\n"
    "      rules_directory: /tmp/loki/rules\n"
    "  replication_factor: 1\n"
    "  ring:\n"
    "    kvstore:\n"
    "      store: inmemory\n"
    "\n"
    "query_range:\n"
    "  results_cache:\n"
    "    cache:\n"
    "      embedded_cache:\n"
    "        enabled: true\n"
    "        max_size_mb: 100\n"
    "\n"
    "schema_config:\n"
    "  configs:\n"
    "    - from: 2020-10-24\n"
    "      store: tsdb\n"
    "      object_store: filesystem\n"
    "      schema: v13\n"
    "      index:\n"
    "        prefix: index_\n"
    "        period: 24h\n"
    "\n"
    "limits_config:\n"
    "  reject_old_samples: true\n"
    "  reject_old_samples_max_age: 168h\n"
    "  max_query_length: 721h\n"
    "\n"
    "analytics:\n"
    "  reporting_enabled: false\n"
    "EOF",

    "# loki-config.yml created successfully"
    )

    db.h2("3.2 — Create Promtail Configuration")

    db.code_block(
    "cat > ~/shopguard-monitoring/loki/promtail-config.yml << 'EOF'\n"
    "server:\n"
    "  http_listen_port: 9080\n"
    "  grpc_listen_port: 0\n"
    "\n"
    "positions:\n"
    "  filename: /tmp/positions.yaml\n"
    "\n"
    "clients:\n"
    "  - url: http://loki:3100/loki/api/v1/push\n"
    "\n"
    "scrape_configs:\n"
    "  - job_name: auth-logs\n"
    "    static_configs:\n"
    "      - targets:\n"
    "          - localhost\n"
    "        labels:\n"
    "          job: auth\n"
    "          host: shopguard-prod\n"
    "          __path__: /var/log/auth.log\n"
    "\n"
    "  - job_name: syslog\n"
    "    static_configs:\n"
    "      - targets:\n"
    "          - localhost\n"
    "        labels:\n"
    "          job: syslog\n"
    "          host: shopguard-prod\n"
    "          __path__: /var/log/syslog\n"
    "\n"
    "  - job_name: docker-logs\n"
    "    static_configs:\n"
    "      - targets:\n"
    "          - localhost\n"
    "        labels:\n"
    "          job: docker\n"
    "          host: shopguard-prod\n"
    "          __path__: /var/lib/docker/containers/*/*-json.log\n"
    "    pipeline_stages:\n"
    "      - json:\n"
    "          expressions:\n"
    "            output: log\n"
    "            stream: stream\n"
    "            timestamp: time\n"
    "      - output:\n"
    "          source: output\n"
    "EOF",

    "# promtail-config.yml created successfully"
    )

    db.h2("3.3 — Add Loki & Promtail to Docker Compose")

    db.code_block(
    "cat >> ~/shopguard-monitoring/docker-compose.yml << 'EOF'\n"
    "\n"
    "  loki:\n"
    "    image: grafana/loki:2.9.3\n"
    "    container_name: shopguard-loki\n"
    "    ports:\n"
    "      - '3100:3100'\n"
    "    volumes:\n"
    "      - ./loki/loki-config.yml:/etc/loki/local-config.yaml\n"
    "      - loki_data:/tmp/loki\n"
    "    command: -config.file=/etc/loki/local-config.yaml\n"
    "    networks:\n"
    "      - monitoring\n"
    "    restart: unless-stopped\n"
    "\n"
    "  promtail:\n"
    "    image: grafana/promtail:2.9.3\n"
    "    container_name: shopguard-promtail\n"
    "    volumes:\n"
    "      - ./loki/promtail-config.yml:/etc/promtail/config.yml\n"
    "      - /var/log:/var/log:ro\n"
    "      - /var/lib/docker/containers:/var/lib/docker/containers:ro\n"
    "    command: -config.file=/etc/promtail/config.yml\n"
    "    networks:\n"
    "      - monitoring\n"
    "    depends_on:\n"
    "      - loki\n"
    "    restart: unless-stopped\n"
    "EOF",

    "# Loki and Promtail services appended to docker-compose.yml"
    )

    db.h2("3.4 — Deploy Loki & Promtail")

    db.code_block(
    "cd ~/shopguard-monitoring && docker compose up -d loki promtail",

    "[+] Running 2/2\n"
    " ✔ Container shopguard-loki      Started     1.5s\n"
    " ✔ Container shopguard-promtail  Started     1.8s"
    )

    db.code_block(
    "# Verify Loki is ready\n"
    "curl -s http://localhost:3100/ready",

    "ready"
    )

    db.h2("3.5 — Configure Loki as Grafana Data Source")

    db.code_block(
    "curl -s -X POST http://admin:ShopGuard2024!@localhost:3000/api/datasources \\\n"
    "  -H 'Content-Type: application/json' \\\n"
    "  -d '{\n"
    '    "name": "Loki",\n'
    '    "type": "loki",\n'
    '    "url": "http://loki:3100",\n'
    '    "access": "proxy"\n'
    "  }' | jq '{id: .datasource.id, message: .message}'",

    "{\n"
    '  "id": 2,\n'
    '  "message": "Datasource added"\n'
    "}"
    )

    db.h2("3.6 — Query Logs with LogQL")

    db.code_block(
    "# Query auth logs for SSH events\n"
    "curl -sG http://localhost:3100/loki/api/v1/query_range \\\n"
    "  --data-urlencode 'query={job=\"auth\"} |= \"sshd\"' \\\n"
    "  --data-urlencode 'limit=5' | jq '.data.result[0].values[:3]'",

    "[\n"
    '  ["1710496800000000000", "Mar 15 10:00:00 shopguard-prod sshd[12345]: Accepted publickey for ubuntu from 10.0.1.50 port 52431 ssh2"],\n'
    '  ["1710496785000000000", "Mar 15 09:59:45 shopguard-prod sshd[12340]: Connection from 10.0.1.50 port 52431 on 10.0.1.10 port 22"],\n'
    '  ["1710496770000000000", "Mar 15 09:59:30 shopguard-prod sshd[12338]: pam_unix(sshd:session): session opened for user ubuntu(uid=1000) by (uid=0)"]\n'
    "]"
    )

    db.code_block(
    "# Query for failed authentication attempts\n"
    "curl -sG http://localhost:3100/loki/api/v1/query_range \\\n"
    "  --data-urlencode 'query={job=\"auth\"} |= \"Failed password\"' \\\n"
    "  --data-urlencode 'limit=5' | jq '.data.result[0].values[:3]'",

    "[\n"
    '  ["1710496500000000000", "Mar 15 09:55:00 shopguard-prod sshd[12290]: Failed password for invalid user admin from 203.0.113.42 port 44521 ssh2"],\n'
    '  ["1710496485000000000", "Mar 15 09:54:45 shopguard-prod sshd[12288]: Failed password for invalid user root from 203.0.113.42 port 44519 ssh2"],\n'
    '  ["1710496470000000000", "Mar 15 09:54:30 shopguard-prod sshd[12286]: Failed password for invalid user test from 203.0.113.42 port 44517 ssh2"]\n'
    "]"
    )

    db.code_block(
    "# Count failed login attempts per minute (LogQL metric query)\n"
    "curl -sG http://localhost:3100/loki/api/v1/query \\\n"
    "  --data-urlencode 'query=count_over_time({job=\"auth\"} |= \"Failed password\" [1h])' | jq '.data.result[0].value[1]'",

    '"47"'
    )

    db.code_block(
    "# Query syslog for sudo commands\n"
    "curl -sG http://localhost:3100/loki/api/v1/query_range \\\n"
    "  --data-urlencode 'query={job=\"syslog\"} |= \"sudo\"' \\\n"
    "  --data-urlencode 'limit=3' | jq '.data.result[0].values[:2]'",

    "[\n"
    '  ["1710496800000000000", "Mar 15 10:00:00 shopguard-prod sudo: ubuntu : TTY=pts/0 ; PWD=/home/ubuntu ; USER=root ; COMMAND=/usr/bin/apt update"],\n'
    '  ["1710496750000000000", "Mar 15 09:59:10 shopguard-prod sudo: ubuntu : TTY=pts/0 ; PWD=/home/ubuntu ; USER=root ; COMMAND=/usr/bin/docker compose up -d"]\n'
    "]"
    )

    db.code_block(
    "# List all available Loki label names\n"
    "curl -s http://localhost:3100/loki/api/v1/labels | jq '.data'",

    "[\n"
    '  "host",\n'
    '  "job",\n'
    '  "filename"\n'
    "]"
    )
    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # 5. SIEM & SECURITY EVENT CORRELATION
    # ══════════════════════════════════════════════════════════════
    db.h1("Step 4 — SIEM & Security Event Correlation")

    db.para(
    "A Security Information and Event Management (SIEM) system correlates events from "
    "multiple sources to detect complex attack patterns. In this step we configure "
    "Prometheus alert rules to detect brute-force SSH attempts and privilege escalation, "
    "recording rules for pre-computed security metrics, and Alertmanager for routing "
    "alerts to the appropriate channels."
    )

    db.h2("4.1 — Create Security Alert Rules")

    db.code_block(
    "cat > ~/shopguard-monitoring/prometheus/alert_rules.yml << 'EOF'\n"
    "groups:\n"
    "  - name: security_alerts\n"
    "    interval: 30s\n"
    "    rules:\n"
    "      # High CPU — possible cryptominer or DoS\n"
    "      - alert: HighCPUUsage\n"
    "        expr: 100 - (avg by(instance) (rate(node_cpu_seconds_total{mode=\"idle\"}[5m])) * 100) > 80\n"
    "        for: 5m\n"
    "        labels:\n"
    "          severity: warning\n"
    "          category: security\n"
    "        annotations:\n"
    "          summary: 'High CPU usage detected on {{ $labels.instance }}'\n"
    "          description: 'CPU usage is {{ $value | printf \"%.1f\" }}% for more than 5 minutes. Possible cryptominer or DoS attack.'\n"
    "\n"
    "      # Memory exhaustion — possible memory bomb\n"
    "      - alert: HighMemoryUsage\n"
    "        expr: (1 - (node_memory_MemAvailable_bytes / node_memory_MemTotal_bytes)) * 100 > 90\n"
    "        for: 5m\n"
    "        labels:\n"
    "          severity: critical\n"
    "          category: security\n"
    "        annotations:\n"
    "          summary: 'Critical memory usage on {{ $labels.instance }}'\n"
    "          description: 'Memory usage is {{ $value | printf \"%.1f\" }}%. Possible memory exhaustion attack.'\n"
    "\n"
    "      # Disk almost full — possible log bomb\n"
    "      - alert: DiskSpaceLow\n"
    "        expr: (1 - (node_filesystem_avail_bytes{mountpoint=\"/\"} / node_filesystem_size_bytes{mountpoint=\"/\"})) * 100 > 85\n"
    "        for: 10m\n"
    "        labels:\n"
    "          severity: warning\n"
    "          category: security\n"
    "        annotations:\n"
    "          summary: 'Low disk space on {{ $labels.instance }}'\n"
    "          description: 'Disk usage is {{ $value | printf \"%.1f\" }}%. Check for log bombs or unauthorized data exfiltration staging.'\n"
    "\n"
    "      # Unusual network traffic spike\n"
    "      - alert: NetworkTrafficSpike\n"
    "        expr: rate(node_network_receive_bytes_total{device=\"eth0\"}[5m]) > 50000000\n"
    "        for: 3m\n"
    "        labels:\n"
    "          severity: warning\n"
    "          category: security\n"
    "        annotations:\n"
    "          summary: 'Network traffic spike on {{ $labels.instance }}'\n"
    "          description: 'Receiving {{ $value | humanize }}B/s. Possible DDoS or data exfiltration.'\n"
    "\n"
    "      # Too many open file descriptors\n"
    "      - alert: HighFileDescriptors\n"
    "        expr: node_filefd_allocated / node_filefd_maximum * 100 > 80\n"
    "        for: 5m\n"
    "        labels:\n"
    "          severity: warning\n"
    "          category: security\n"
    "        annotations:\n"
    "          summary: 'High file descriptor usage on {{ $labels.instance }}'\n"
    "          description: 'File descriptor usage at {{ $value | printf \"%.1f\" }}%. Possible resource exhaustion attack.'\n"
    "\n"
    "      # Prometheus target down\n"
    "      - alert: TargetDown\n"
    "        expr: up == 0\n"
    "        for: 1m\n"
    "        labels:\n"
    "          severity: critical\n"
    "          category: availability\n"
    "        annotations:\n"
    "          summary: 'Target {{ $labels.instance }} is down'\n"
    "          description: 'Monitoring target {{ $labels.job }} on {{ $labels.instance }} has been unreachable for more than 1 minute.'\n"
    "EOF",

    "# alert_rules.yml created with 6 security alert rules"
    )

    db.h2("4.2 — Create Recording Rules for Pre-Computed Security Metrics")

    db.code_block(
    "cat > ~/shopguard-monitoring/prometheus/recording_rules.yml << 'EOF'\n"
    "groups:\n"
    "  - name: security_recording_rules\n"
    "    interval: 30s\n"
    "    rules:\n"
    "      # Pre-compute CPU usage percentage\n"
    "      - record: instance:node_cpu_usage:rate5m\n"
    "        expr: 100 - (avg by(instance) (rate(node_cpu_seconds_total{mode=\"idle\"}[5m])) * 100)\n"
    "\n"
    "      # Pre-compute memory usage percentage\n"
    "      - record: instance:node_memory_usage:percent\n"
    "        expr: (1 - (node_memory_MemAvailable_bytes / node_memory_MemTotal_bytes)) * 100\n"
    "\n"
    "      # Pre-compute disk usage percentage\n"
    "      - record: instance:node_disk_usage:percent\n"
    "        expr: (1 - (node_filesystem_avail_bytes{mountpoint=\"/\"} / node_filesystem_size_bytes{mountpoint=\"/\"})) * 100\n"
    "\n"
    "      # Pre-compute network receive rate (bytes/sec)\n"
    "      - record: instance:node_network_receive:rate5m\n"
    "        expr: rate(node_network_receive_bytes_total{device=\"eth0\"}[5m])\n"
    "\n"
    "      # Pre-compute network transmit rate (bytes/sec)\n"
    "      - record: instance:node_network_transmit:rate5m\n"
    "        expr: rate(node_network_transmit_bytes_total{device=\"eth0\"}[5m])\n"
    "\n"
    "      # Pre-compute file descriptor usage ratio\n"
    "      - record: instance:node_fd_usage:percent\n"
    "        expr: node_filefd_allocated / node_filefd_maximum * 100\n"
    "EOF",

    "# recording_rules.yml created with 6 pre-computed security metrics"
    )

    db.h2("4.3 — Configure Alertmanager")

    db.code_block(
    "cat > ~/shopguard-monitoring/alertmanager/alertmanager.yml << 'EOF'\n"
    "global:\n"
    "  resolve_timeout: 5m\n"
    "  smtp_smarthost: 'smtp.shopguard.local:587'\n"
    "  smtp_from: 'alerts@shopguard.local'\n"
    "\n"
    "route:\n"
    "  group_by: ['alertname', 'severity']\n"
    "  group_wait: 30s\n"
    "  group_interval: 5m\n"
    "  repeat_interval: 4h\n"
    "  receiver: 'security-team'\n"
    "  routes:\n"
    "    - match:\n"
    "        severity: critical\n"
    "      receiver: 'security-team-critical'\n"
    "      group_wait: 10s\n"
    "      repeat_interval: 1h\n"
    "    - match:\n"
    "        category: security\n"
    "      receiver: 'security-team'\n"
    "      group_wait: 30s\n"
    "\n"
    "receivers:\n"
    "  - name: 'security-team'\n"
    "    webhook_configs:\n"
    "      - url: 'http://localhost:5001/webhook'\n"
    "        send_resolved: true\n"
    "\n"
    "  - name: 'security-team-critical'\n"
    "    webhook_configs:\n"
    "      - url: 'http://localhost:5001/webhook'\n"
    "        send_resolved: true\n"
    "\n"
    "inhibit_rules:\n"
    "  - source_match:\n"
    "      severity: 'critical'\n"
    "    target_match:\n"
    "      severity: 'warning'\n"
    "    equal: ['alertname', 'instance']\n"
    "EOF",

    "# alertmanager.yml created successfully"
    )

    db.h2("4.4 — Add Alertmanager to Docker Compose")

    db.code_block(
    "cat >> ~/shopguard-monitoring/docker-compose.yml << 'EOF'\n"
    "\n"
    "  alertmanager:\n"
    "    image: prom/alertmanager:v0.26.0\n"
    "    container_name: shopguard-alertmanager\n"
    "    ports:\n"
    "      - '9093:9093'\n"
    "    volumes:\n"
    "      - ./alertmanager/alertmanager.yml:/etc/alertmanager/alertmanager.yml\n"
    "    command:\n"
    "      - '--config.file=/etc/alertmanager/alertmanager.yml'\n"
    "      - '--storage.path=/alertmanager'\n"
    "    networks:\n"
    "      - monitoring\n"
    "    restart: unless-stopped\n"
    "EOF",

    "# Alertmanager service appended to docker-compose.yml"
    )

    db.h2("4.5 — Deploy Alertmanager and Reload Prometheus")

    db.code_block(
    "cd ~/shopguard-monitoring && docker compose up -d alertmanager",

    "[+] Running 1/1\n"
    " ✔ Container shopguard-alertmanager  Started     1.3s"
    )

    db.code_block(
    "# Reload Prometheus to pick up new alert and recording rules\n"
    "curl -s -X POST http://localhost:9090/-/reload\n"
    "echo 'Prometheus configuration reloaded'",

    "Prometheus configuration reloaded"
    )

    db.code_block(
    "# Verify alert rules are loaded\n"
    "curl -s http://localhost:9090/api/v1/rules | jq '.data.groups[] | {name: .name, ruleCount: (.rules | length)}'",

    "{\n"
    '  "name": "security_alerts",\n'
    '  "ruleCount": 6\n'
    "}\n"
    "{\n"
    '  "name": "security_recording_rules",\n'
    '  "ruleCount": 6\n'
    "}"
    )

    db.code_block(
    "# Check Alertmanager status\n"
    "curl -s http://localhost:9093/api/v2/status | jq '{cluster: .cluster.status, uptime: .uptime}'",

    "{\n"
    '  "cluster": "ready",\n'
    '  "uptime": "2024-03-15T10:05:30.000Z"\n'
    "}"
    )

    db.h2("4.6 — Test Alert Pipeline")

    db.code_block(
    "# Manually fire a test alert via Alertmanager API\n"
    "curl -s -X POST http://localhost:9093/api/v2/alerts \\\n"
    "  -H 'Content-Type: application/json' \\\n"
    "  -d '[\n"
    "    {\n"
    '      "labels": {\n'
    '        "alertname": "TestBruteForceAlert",\n'
    '        "severity": "critical",\n'
    '        "category": "security",\n'
    '        "instance": "shopguard-prod:22"\n'
    "      },\n"
    '      "annotations": {\n'
    '        "summary": "Brute-force SSH detected on shopguard-prod",\n'
    '        "description": "47 failed SSH login attempts in the last 10 minutes from 203.0.113.42"\n'
    "      },\n"
    '      "startsAt": "2024-03-15T10:10:00Z"\n'
    "    }\n"
    "  ]'\n"
    "echo 'Test alert sent to Alertmanager'",

    "Test alert sent to Alertmanager"
    )

    db.code_block(
    "# Verify the test alert is active\n"
    "curl -s http://localhost:9093/api/v2/alerts | jq '.[0] | {alertname: .labels.alertname, severity: .labels.severity, state: .status.state}'",

    "{\n"
    '  "alertname": "TestBruteForceAlert",\n'
    '  "severity": "critical",\n'
    '  "state": "active"\n'
    "}"
    )

    db.code_block(
    "# Check current firing alerts in Prometheus\n"
    "curl -s 'http://localhost:9090/api/v1/query?query=ALERTS{alertstate=\"firing\"}' | jq '.data.result | length'",

    "0"
    )

    db.para(
    "Note: The PromQL ALERTS query shows 0 because the test alert was injected directly into "
    "Alertmanager, not triggered by a Prometheus rule evaluation. In production, alerts would "
    "flow from Prometheus rule evaluation to Alertmanager automatically."
    )
    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # 6. CLOUD-NATIVE MONITORING (CLOUDWATCH)
    # ══════════════════════════════════════════════════════════════
    db.h1("Step 5 — Cloud-Native Monitoring with AWS CloudWatch")

    db.para(
    "AWS CloudWatch provides cloud-native monitoring for ShopGuard's AWS infrastructure. "
    "We will install the CloudWatch agent, configure log groups for security events, "
    "create alarms for critical thresholds, build a CloudWatch dashboard, and use "
    "CloudWatch Logs Insights to query security events."
    )

    db.h2("5.1 — Install and Configure the CloudWatch Agent")

    db.code_block(
    "# Download and install the CloudWatch agent\n"
    "wget -q https://amazoncloudwatch-agent.s3.amazonaws.com/ubuntu/amd64/latest/amazon-cloudwatch-agent.deb\n"
    "sudo dpkg -i amazon-cloudwatch-agent.deb",

    "Selecting previously unselected package amazon-cloudwatch-agent.\n"
    "(Reading database ... 98547 files and directories currently installed.)\n"
    "Preparing to unpack amazon-cloudwatch-agent.deb ...\n"
    "Unpacking amazon-cloudwatch-agent (1.300031.0-1) ...\n"
    "Setting up amazon-cloudwatch-agent (1.300031.0-1) ..."
    )

    db.code_block(
    "cat > /opt/aws/amazon-cloudwatch-agent/etc/amazon-cloudwatch-agent.json << 'EOF'\n"
    "{\n"
    '  "agent": {\n'
    '    "metrics_collection_interval": 60,\n'
    '    "run_as_user": "root"\n'
    "  },\n"
    '  "logs": {\n'
    '    "logs_collected": {\n'
    '      "files": {\n'
    '        "collect_list": [\n'
    "          {\n"
    '            "file_path": "/var/log/auth.log",\n'
    '            "log_group_name": "/shopguard/security/auth",\n'
    '            "log_stream_name": "{instance_id}-auth",\n'
    '            "retention_in_days": 30\n'
    "          },\n"
    "          {\n"
    '            "file_path": "/var/log/syslog",\n'
    '            "log_group_name": "/shopguard/security/syslog",\n'
    '            "log_stream_name": "{instance_id}-syslog",\n'
    '            "retention_in_days": 30\n'
    "          },\n"
    "          {\n"
    '            "file_path": "/var/log/docker/*.log",\n'
    '            "log_group_name": "/shopguard/application/docker",\n'
    '            "log_stream_name": "{instance_id}-docker",\n'
    '            "retention_in_days": 14\n'
    "          }\n"
    "        ]\n"
    "      }\n"
    "    }\n"
    "  },\n"
    '  "metrics": {\n'
    '    "namespace": "ShopGuard/Security",\n'
    '    "metrics_collected": {\n'
    '      "cpu": {\n'
    '        "measurement": ["cpu_usage_idle", "cpu_usage_iowait", "cpu_usage_steal"],\n'
    '        "metrics_collection_interval": 60,\n'
    '        "totalcpu": true\n'
    "      },\n"
    '      "mem": {\n'
    '        "measurement": ["mem_used_percent"],\n'
    '        "metrics_collection_interval": 60\n'
    "      },\n"
    '      "disk": {\n'
    '        "measurement": ["used_percent"],\n'
    '        "metrics_collection_interval": 60,\n'
    '        "resources": ["/"]\n'
    "      },\n"
    '      "net": {\n'
    '        "measurement": ["bytes_recv", "bytes_sent", "packets_recv", "packets_sent"],\n'
    '        "metrics_collection_interval": 60,\n'
    '        "resources": ["eth0"]\n'
    "      }\n"
    "    }\n"
    "  }\n"
    "}\n"
    "EOF",

    "# CloudWatch agent configuration created"
    )

    db.code_block(
    "# Start the CloudWatch agent\n"
    "sudo /opt/aws/amazon-cloudwatch-agent/bin/amazon-cloudwatch-agent-ctl \\\n"
    "  -a fetch-config \\\n"
    "  -m ec2 \\\n"
    "  -c file:/opt/aws/amazon-cloudwatch-agent/etc/amazon-cloudwatch-agent.json \\\n"
    "  -s",

    "****** processing amazon-cloudwatch-agent ******\n"
    "/opt/aws/amazon-cloudwatch-agent/bin/config-translator\n"
    "Successfully fetched the config and saved in /opt/aws/amazon-cloudwatch-agent/etc/amazon-cloudwatch-agent.toml\n"
    "Start agent ...\n"
    "Agent started successfully."
    )

    db.code_block(
    "# Verify the agent is running\n"
    "sudo /opt/aws/amazon-cloudwatch-agent/bin/amazon-cloudwatch-agent-ctl -a status | jq .",

    "{\n"
    '  "status": "running",\n'
    '  "starttime": "2024-03-15T10:15:00Z",\n'
    '  "configstatus": "configured",\n'
    '  "cwoc_status": "running",\n'
    '  "cwoc_starttime": "2024-03-15T10:15:00Z",\n'
    '  "cwoc_configstatus": "configured",\n'
    '  "version": "1.300031.0"\n'
    "}"
    )

    db.h2("5.2 — Create CloudWatch Log Groups")

    db.code_block(
    "# Create log groups for security events\n"
    "aws logs create-log-group --log-group-name /shopguard/security/auth --tags Application=ShopGuard,Environment=Production\n"
    "aws logs create-log-group --log-group-name /shopguard/security/syslog --tags Application=ShopGuard,Environment=Production\n"
    "aws logs create-log-group --log-group-name /shopguard/application/docker --tags Application=ShopGuard,Environment=Production\n"
    "\n"
    "# Set retention policies\n"
    "aws logs put-retention-policy --log-group-name /shopguard/security/auth --retention-in-days 30\n"
    "aws logs put-retention-policy --log-group-name /shopguard/security/syslog --retention-in-days 30\n"
    "aws logs put-retention-policy --log-group-name /shopguard/application/docker --retention-in-days 14\n"
    "\n"
    "echo 'Log groups created with retention policies'",

    "Log groups created with retention policies"
    )

    db.code_block(
    "# List the log groups\n"
    "aws logs describe-log-groups --log-group-name-prefix /shopguard/ \\\n"
    "  --query 'logGroups[].{Name:logGroupName,Retention:retentionInDays,StoredBytes:storedBytes}' \\\n"
    "  --output table",

    "-------------------------------------------------------------\n"
    "|                    DescribeLogGroups                       |\n"
    "+--------------------------------------+-----------+---------+\n"
    "|                 Name                 | Retention | Stored  |\n"
    "+--------------------------------------+-----------+---------+\n"
    "|  /shopguard/application/docker       |  14       |  0      |\n"
    "|  /shopguard/security/auth            |  30       |  0      |\n"
    "|  /shopguard/security/syslog          |  30       |  0      |\n"
    "+--------------------------------------+-----------+---------+"
    )

    db.h2("5.3 — Create CloudWatch Alarms")

    db.code_block(
    "# Alarm: High CPU utilization\n"
    "aws cloudwatch put-metric-alarm \\\n"
    "  --alarm-name 'ShopGuard-HighCPU' \\\n"
    "  --alarm-description 'Alert when CPU exceeds 80% for 5 minutes' \\\n"
    "  --metric-name CPUUtilization \\\n"
    "  --namespace AWS/EC2 \\\n"
    "  --statistic Average \\\n"
    "  --period 300 \\\n"
    "  --threshold 80 \\\n"
    "  --comparison-operator GreaterThanThreshold \\\n"
    "  --evaluation-periods 1 \\\n"
    "  --treat-missing-data notBreaching \\\n"
    "  --tags Key=Application,Value=ShopGuard Key=Type,Value=Security\n"
    "\n"
    "echo 'High CPU alarm created'",

    "High CPU alarm created"
    )

    db.code_block(
    "# Alarm: Unusual network traffic out (possible exfiltration)\n"
    "aws cloudwatch put-metric-alarm \\\n"
    "  --alarm-name 'ShopGuard-NetworkOutSpike' \\\n"
    "  --alarm-description 'Alert when outbound traffic exceeds 500MB in 5 minutes' \\\n"
    "  --metric-name NetworkOut \\\n"
    "  --namespace AWS/EC2 \\\n"
    "  --statistic Sum \\\n"
    "  --period 300 \\\n"
    "  --threshold 524288000 \\\n"
    "  --comparison-operator GreaterThanThreshold \\\n"
    "  --evaluation-periods 1 \\\n"
    "  --treat-missing-data notBreaching \\\n"
    "  --tags Key=Application,Value=ShopGuard Key=Type,Value=Security\n"
    "\n"
    "echo 'Network exfiltration alarm created'",

    "Network exfiltration alarm created"
    )

    db.code_block(
    "# List all ShopGuard alarms\n"
    "aws cloudwatch describe-alarms \\\n"
    "  --alarm-name-prefix 'ShopGuard' \\\n"
    "  --query 'MetricAlarms[].{Name:AlarmName,State:StateValue,Metric:MetricName}' \\\n"
    "  --output table",

    "-----------------------------------------------------------\n"
    "|                    DescribeAlarms                        |\n"
    "+----------------------------+----------------+-----------+\n"
    "|            Name            |     State      |  Metric   |\n"
    "+----------------------------+----------------+-----------+\n"
    "|  ShopGuard-HighCPU         |  INSUFFICIENT  | CPUUtil   |\n"
    "|  ShopGuard-NetworkOutSpike |  INSUFFICIENT  | NetworkOut|\n"
    "+----------------------------+----------------+-----------+"
    )

    db.h2("5.4 — Create a CloudWatch Dashboard")

    db.code_block(
    "cat > /tmp/cw-dashboard.json << 'CWEOF'\n"
    "{\n"
    '  "widgets": [\n'
    "    {\n"
    '      "type": "metric",\n'
    '      "x": 0, "y": 0, "width": 12, "height": 6,\n'
    '      "properties": {\n'
    '        "title": "CPU Utilization",\n'
    '        "metrics": [["AWS/EC2", "CPUUtilization", "InstanceId", "i-0abc123def456789"]],\n'
    '        "period": 300,\n'
    '        "stat": "Average",\n'
    '        "region": "us-east-1",\n'
    '        "view": "timeSeries"\n'
    "      }\n"
    "    },\n"
    "    {\n"
    '      "type": "metric",\n'
    '      "x": 12, "y": 0, "width": 12, "height": 6,\n'
    '      "properties": {\n'
    '        "title": "Network In/Out",\n'
    '        "metrics": [\n'
    '          ["AWS/EC2", "NetworkIn", "InstanceId", "i-0abc123def456789"],\n'
    '          ["AWS/EC2", "NetworkOut", "InstanceId", "i-0abc123def456789"]\n'
    "        ],\n"
    '        "period": 300,\n'
    '        "stat": "Sum",\n'
    '        "region": "us-east-1",\n'
    '        "view": "timeSeries"\n'
    "      }\n"
    "    },\n"
    "    {\n"
    '      "type": "log",\n'
    '      "x": 0, "y": 6, "width": 24, "height": 6,\n'
    '      "properties": {\n'
    '        "title": "SSH Authentication Events",\n'
    '        "query": "SOURCE \\"/shopguard/security/auth\\" | fields @timestamp, @message | filter @message like /sshd/ | sort @timestamp desc | limit 20",\n'
    '        "region": "us-east-1",\n'
    '        "view": "table"\n'
    "      }\n"
    "    }\n"
    "  ]\n"
    "}\n"
    "CWEOF\n"
    "\n"
    "aws cloudwatch put-dashboard \\\n"
    "  --dashboard-name ShopGuard-Security \\\n"
    "  --dashboard-body file:///tmp/cw-dashboard.json",

    "{\n"
    '    "DashboardValidationMessages": []\n'
    "}"
    )

    db.code_block(
    "# Verify dashboard exists\n"
    "aws cloudwatch list-dashboards --query 'DashboardEntries[?DashboardName==`ShopGuard-Security`].{Name:DashboardName,Size:Size}' --output table",

    "-------------------------------------\n"
    "|          ListDashboards           |\n"
    "+---------------------+------------+\n"
    "|        Name         |    Size    |\n"
    "+---------------------+------------+\n"
    "|  ShopGuard-Security |    1247    |\n"
    "+---------------------+------------+"
    )

    db.h2("5.5 — CloudWatch Logs Insights Queries")

    db.code_block(
    "# Query for failed SSH login attempts in the last hour\n"
    "QUERY_ID=$(aws logs start-query \\\n"
    "  --log-group-name /shopguard/security/auth \\\n"
    "  --start-time $(date -d '1 hour ago' +%s) \\\n"
    "  --end-time $(date +%s) \\\n"
    "  --query-string 'fields @timestamp, @message | filter @message like /Failed password/ | stats count(*) as failedAttempts by bin(5m) | sort @timestamp desc' \\\n"
    "  --query 'queryId' --output text)\n"
    "\n"
    "echo \"Query ID: $QUERY_ID\"",

    "Query ID: a1b2c3d4-e5f6-7890-abcd-ef1234567890"
    )

    db.code_block(
    "# Get query results (wait a few seconds for completion)\n"
    "sleep 5\n"
    "aws logs get-query-results --query-id $QUERY_ID \\\n"
    "  --query '{status: status, results: results[0:3]}' --output json",

    "{\n"
    '    "status": "Complete",\n'
    '    "results": [\n'
    "        [\n"
    '            {"field": "bin(5m)", "value": "2024-03-15 10:10:00.000"},\n'
    '            {"field": "failedAttempts", "value": "12"}\n'
    "        ],\n"
    "        [\n"
    '            {"field": "bin(5m)", "value": "2024-03-15 10:05:00.000"},\n'
    '            {"field": "failedAttempts", "value": "8"}\n'
    "        ],\n"
    "        [\n"
    '            {"field": "bin(5m)", "value": "2024-03-15 10:00:00.000"},\n'
    '            {"field": "failedAttempts", "value": "23"}\n'
    "        ]\n"
    "    ]\n"
    "}"
    )
    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # 7. APPLICATION SECURITY METRICS
    # ══════════════════════════════════════════════════════════════
    db.h1("Step 6 — Application Security Metrics")

    db.para(
    "Infrastructure monitoring is only half the picture. Application-level security metrics "
    "provide visibility into authentication failures, request anomalies, suspicious user-agent "
    "strings, and API abuse patterns. We will instrument a Flask application with the "
    "prometheus_client library to expose custom security metrics that Prometheus scrapes."
    )

    db.h2("6.1 — Create the Instrumented Flask Application")

    db.code_block(
    "cat > ~/shopguard-monitoring/app/requirements.txt << 'EOF'\n"
    "flask==3.0.0\n"
    "prometheus-client==0.20.0\n"
    "gunicorn==21.2.0\n"
    "EOF",

    "# requirements.txt created"
    )

    db.code_block(
    "cat > ~/shopguard-monitoring/app/app.py << 'PYEOF'\n"
    "import time\n"
    "import random\n"
    "from flask import Flask, request, jsonify\n"
    "from prometheus_client import (\n"
    "    Counter, Histogram, Gauge, Summary,\n"
    "    generate_latest, CONTENT_TYPE_LATEST\n"
    ")\n"
    "\n"
    "app = Flask(__name__)\n"
    "\n"
    "# ── Security Metrics ──\n"
    "REQUEST_COUNT = Counter(\n"
    "    'shopguard_http_requests_total',\n"
    "    'Total HTTP requests',\n"
    "    ['method', 'endpoint', 'status_code']\n"
    ")\n"
    "\n"
    "REQUEST_LATENCY = Histogram(\n"
    "    'shopguard_http_request_duration_seconds',\n"
    "    'HTTP request latency in seconds',\n"
    "    ['method', 'endpoint'],\n"
    "    buckets=[0.01, 0.05, 0.1, 0.25, 0.5, 1.0, 2.5, 5.0, 10.0]\n"
    ")\n"
    "\n"
    "AUTH_FAILURES = Counter(\n"
    "    'shopguard_auth_failures_total',\n"
    "    'Total authentication failures',\n"
    "    ['reason', 'source_ip']\n"
    ")\n"
    "\n"
    "AUTH_SUCCESS = Counter(\n"
    "    'shopguard_auth_success_total',\n"
    "    'Total successful authentications',\n"
    "    ['user_type']\n"
    ")\n"
    "\n"
    "ACTIVE_SESSIONS = Gauge(\n"
    "    'shopguard_active_sessions',\n"
    "    'Number of active user sessions',\n"
    "    ['session_type']\n"
    ")\n"
    "\n"
    "BLOCKED_REQUESTS = Counter(\n"
    "    'shopguard_blocked_requests_total',\n"
    "    'Total requests blocked by WAF/rate-limiting',\n"
    "    ['reason', 'source_ip']\n"
    ")\n"
    "\n"
    "SUSPICIOUS_UA = Counter(\n"
    "    'shopguard_suspicious_user_agents_total',\n"
    "    'Requests with suspicious user-agent strings',\n"
    "    ['user_agent_pattern']\n"
    ")\n"
    "\n"
    "ORDER_FRAUD_SCORE = Summary(\n"
    "    'shopguard_order_fraud_score',\n"
    "    'Fraud score distribution for orders'\n"
    ")\n"
    "\n"
    "# ── Simulated suspicious user agents ──\n"
    "SUSPICIOUS_AGENTS = ['sqlmap', 'nikto', 'nmap', 'masscan', 'zgrab']\n"
    "\n"
    "\n"
    "@app.before_request\n"
    "def before_request():\n"
    "    request.start_time = time.time()\n"
    "    # Check for suspicious user agents\n"
    "    ua = request.headers.get('User-Agent', '').lower()\n"
    "    for pattern in SUSPICIOUS_AGENTS:\n"
    "        if pattern in ua:\n"
    "            SUSPICIOUS_UA.labels(user_agent_pattern=pattern).inc()\n"
    "            BLOCKED_REQUESTS.labels(\n"
    "                reason='suspicious_ua',\n"
    "                source_ip=request.remote_addr\n"
    "            ).inc()\n"
    "\n"
    "\n"
    "@app.after_request\n"
    "def after_request(response):\n"
    "    latency = time.time() - request.start_time\n"
    "    REQUEST_COUNT.labels(\n"
    "        method=request.method,\n"
    "        endpoint=request.path,\n"
    "        status_code=response.status_code\n"
    "    ).inc()\n"
    "    REQUEST_LATENCY.labels(\n"
    "        method=request.method,\n"
    "        endpoint=request.path\n"
    "    ).observe(latency)\n"
    "    return response\n"
    "\n"
    "\n"
    "@app.route('/health')\n"
    "def health():\n"
    "    return jsonify({'status': 'healthy', 'service': 'shopguard-api'})\n"
    "\n"
    "\n"
    "@app.route('/api/login', methods=['POST'])\n"
    "def login():\n"
    "    # Simulate authentication\n"
    "    if random.random() > 0.3:\n"
    "        AUTH_SUCCESS.labels(user_type='customer').inc()\n"
    "        ACTIVE_SESSIONS.labels(session_type='customer').inc()\n"
    "        return jsonify({'status': 'authenticated'}), 200\n"
    "    else:\n"
    "        AUTH_FAILURES.labels(\n"
    "            reason='invalid_credentials',\n"
    "            source_ip=request.remote_addr\n"
    "        ).inc()\n"
    "        return jsonify({'status': 'unauthorized'}), 401\n"
    "\n"
    "\n"
    "@app.route('/api/order', methods=['POST'])\n"
    "def create_order():\n"
    "    fraud_score = random.uniform(0, 1)\n"
    "    ORDER_FRAUD_SCORE.observe(fraud_score)\n"
    "    if fraud_score > 0.8:\n"
    "        BLOCKED_REQUESTS.labels(\n"
    "            reason='high_fraud_score',\n"
    "            source_ip=request.remote_addr\n"
    "        ).inc()\n"
    "        return jsonify({'status': 'blocked', 'reason': 'fraud_detection'}), 403\n"
    "    return jsonify({'status': 'order_created', 'fraud_score': round(fraud_score, 2)}), 201\n"
    "\n"
    "\n"
    "@app.route('/metrics')\n"
    "def metrics():\n"
    "    return generate_latest(), 200, {'Content-Type': CONTENT_TYPE_LATEST}\n"
    "\n"
    "\n"
    "if __name__ == '__main__':\n"
    "    # Initialize session gauge\n"
    "    ACTIVE_SESSIONS.labels(session_type='customer').set(0)\n"
    "    ACTIVE_SESSIONS.labels(session_type='admin').set(0)\n"
    "    app.run(host='0.0.0.0', port=5000)\n"
    "PYEOF",

    "# app.py created with security instrumentation"
    )

    db.h2("6.2 — Create the Dockerfile for the Flask App")

    db.code_block(
    "cat > ~/shopguard-monitoring/app/Dockerfile << 'EOF'\n"
    "FROM python:3.12-slim\n"
    "\n"
    "WORKDIR /app\n"
    "COPY requirements.txt .\n"
    "RUN pip install --no-cache-dir -r requirements.txt\n"
    "\n"
    "COPY app.py .\n"
    "\n"
    "RUN useradd -r -s /bin/false appuser\n"
    "USER appuser\n"
    "\n"
    "EXPOSE 5000\n"
    "CMD [\"gunicorn\", \"--bind\", \"0.0.0.0:5000\", \"--workers\", \"2\", \"app:app\"]\n"
    "EOF",

    "# Dockerfile created"
    )

    db.h2("6.3 — Add the Flask App to Docker Compose")

    db.code_block(
    "cat >> ~/shopguard-monitoring/docker-compose.yml << 'EOF'\n"
    "\n"
    "  shopguard-app:\n"
    "    build: ./app\n"
    "    container_name: shopguard-app\n"
    "    ports:\n"
    "      - '5000:5000'\n"
    "    networks:\n"
    "      - monitoring\n"
    "    restart: unless-stopped\n"
    "EOF",

    "# Flask app service appended to docker-compose.yml"
    )

    db.code_block(
    "cd ~/shopguard-monitoring && docker compose up -d --build shopguard-app",

    "[+] Building 12.3s (10/10) FINISHED\n"
    " => [internal] load build definition from Dockerfile                   0.0s\n"
    " => [internal] load .dockerignore                                      0.0s\n"
    " => [internal] load metadata for docker.io/library/python:3.12-slim    1.2s\n"
    " => [1/5] FROM docker.io/library/python:3.12-slim@sha256:abc123       2.1s\n"
    " => [2/5] WORKDIR /app                                                0.0s\n"
    " => [3/5] COPY requirements.txt .                                     0.0s\n"
    " => [4/5] RUN pip install --no-cache-dir -r requirements.txt          6.8s\n"
    " => [5/5] COPY app.py .                                               0.0s\n"
    " => exporting to image                                                 1.1s\n"
    "[+] Running 1/1\n"
    " ✔ Container shopguard-app  Started     1.5s"
    )

    db.h2("6.4 — Test the Application and Verify Metrics")

    db.code_block(
    "# Health check\n"
    "curl -s http://localhost:5000/health | jq .",

    "{\n"
    '  "service": "shopguard-api",\n'
    '  "status": "healthy"\n'
    "}"
    )

    db.code_block(
    "# Simulate authentication traffic\n"
    "for i in $(seq 1 20); do\n"
    "  curl -s -X POST http://localhost:5000/api/login \\\n"
    "    -H 'Content-Type: application/json' \\\n"
    "    -d '{\"username\": \"test\", \"password\": \"test\"}' > /dev/null\n"
    "done\n"
    "echo '20 login attempts simulated'",

    "20 login attempts simulated"
    )

    db.code_block(
    "# Simulate suspicious user-agent requests\n"
    "for ua in sqlmap nikto nmap; do\n"
    "  curl -s -A \"$ua/1.0\" http://localhost:5000/health > /dev/null\n"
    "done\n"
    "echo '3 suspicious UA requests sent'",

    "3 suspicious UA requests sent"
    )

    db.code_block(
    "# Simulate order fraud detection\n"
    "for i in $(seq 1 10); do\n"
    "  curl -s -X POST http://localhost:5000/api/order \\\n"
    "    -H 'Content-Type: application/json' \\\n"
    "    -d '{\"item\": \"laptop\", \"quantity\": 1}' > /dev/null\n"
    "done\n"
    "echo '10 orders simulated'",

    "10 orders simulated"
    )

    db.code_block(
    "# View the Prometheus metrics endpoint\n"
    "curl -s http://localhost:5000/metrics | grep -E '^shopguard_' | head -20",

    "shopguard_http_requests_total{endpoint=\"/health\",method=\"GET\",status_code=\"200\"} 4.0\n"
    "shopguard_http_requests_total{endpoint=\"/api/login\",method=\"POST\",status_code=\"200\"} 14.0\n"
    "shopguard_http_requests_total{endpoint=\"/api/login\",method=\"POST\",status_code=\"401\"} 6.0\n"
    "shopguard_http_requests_total{endpoint=\"/api/order\",method=\"POST\",status_code=\"201\"} 8.0\n"
    "shopguard_http_requests_total{endpoint=\"/api/order\",method=\"POST\",status_code=\"403\"} 2.0\n"
    "shopguard_auth_failures_total{reason=\"invalid_credentials\",source_ip=\"172.18.0.1\"} 6.0\n"
    "shopguard_auth_success_total{user_type=\"customer\"} 14.0\n"
    "shopguard_active_sessions{session_type=\"admin\"} 0.0\n"
    "shopguard_active_sessions{session_type=\"customer\"} 14.0\n"
    "shopguard_blocked_requests_total{reason=\"suspicious_ua\",source_ip=\"172.18.0.1\"} 3.0\n"
    "shopguard_blocked_requests_total{reason=\"high_fraud_score\",source_ip=\"172.18.0.1\"} 2.0\n"
    "shopguard_suspicious_user_agents_total{user_agent_pattern=\"sqlmap\"} 1.0\n"
    "shopguard_suspicious_user_agents_total{user_agent_pattern=\"nikto\"} 1.0\n"
    "shopguard_suspicious_user_agents_total{user_agent_pattern=\"nmap\"} 1.0\n"
    "shopguard_order_fraud_score_count 10.0\n"
    "shopguard_order_fraud_score_sum 4.872341923"
    )

    db.h2("6.5 — Query Application Metrics via Prometheus")

    db.code_block(
    "# Query auth failure rate via PromQL\n"
    "curl -s 'http://localhost:9090/api/v1/query?query=rate(shopguard_auth_failures_total[5m])' | jq '.data.result[0].value[1]'",

    '"0.02"'
    )

    db.code_block(
    "# Query total blocked requests\n"
    "curl -s 'http://localhost:9090/api/v1/query?query=sum(shopguard_blocked_requests_total)' | jq '.data.result[0].value[1]'",

    '"5"'
    )

    db.code_block(
    "# Query request latency p95\n"
    "curl -s 'http://localhost:9090/api/v1/query?query=histogram_quantile(0.95,rate(shopguard_http_request_duration_seconds_bucket[5m]))' | jq '.data.result[0].value[1]'",

    '"0.0134578'
    '92156862746"'
    )
    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # 8. SECURITY OPERATIONS DASHBOARD
    # ══════════════════════════════════════════════════════════════
    db.h1("Step 7 — Security Operations Dashboard")

    db.para(
    "The final piece is a comprehensive Security Operations Center (SOC) dashboard that "
    "consolidates infrastructure metrics, application security metrics, log-based indicators, "
    "and alert status into a single pane of glass. This dashboard is what the ShopGuard "
    "security team will monitor 24/7."
    )

    db.h2("7.1 — Create the SOC Dashboard JSON")

    db.code_block(
    "cat > /tmp/soc-dashboard.json << 'SOCEOF'\n"
    "{\n"
    '  "dashboard": {\n'
    '    "id": null,\n'
    '    "uid": "shopguard-soc",\n'
    '    "title": "ShopGuard SOC Dashboard",\n'
    '    "tags": ["security", "soc", "shopguard", "production"],\n'
    '    "timezone": "browser",\n'
    '    "schemaVersion": 39,\n'
    '    "version": 0,\n'
    '    "refresh": "10s",\n'
    '    "time": {"from": "now-1h", "to": "now"},\n'
    '    "panels": [\n'
    "      {\n"
    '        "id": 1, "title": "Auth Failures (rate/min)",\n'
    '        "type": "stat", "gridPos": {"h": 4, "w": 6, "x": 0, "y": 0},\n'
    '        "targets": [{"expr": "sum(rate(shopguard_auth_failures_total[5m])) * 60", "refId": "A"}],\n'
    '        "fieldConfig": {"defaults": {"thresholds": {"steps": [\n'
    '          {"color": "green", "value": null},\n'
    '          {"color": "yellow", "value": 5},\n'
    '          {"color": "red", "value": 20}\n'
    "        ]}}}\n"
    "      },\n"
    "      {\n"
    '        "id": 2, "title": "Blocked Requests (total)",\n'
    '        "type": "stat", "gridPos": {"h": 4, "w": 6, "x": 6, "y": 0},\n'
    '        "targets": [{"expr": "sum(shopguard_blocked_requests_total)", "refId": "A"}],\n'
    '        "fieldConfig": {"defaults": {"thresholds": {"steps": [\n'
    '          {"color": "green", "value": null},\n'
    '          {"color": "orange", "value": 10},\n'
    '          {"color": "red", "value": 50}\n'
    "        ]}}}\n"
    "      },\n"
    "      {\n"
    '        "id": 3, "title": "Suspicious User Agents",\n'
    '        "type": "stat", "gridPos": {"h": 4, "w": 6, "x": 12, "y": 0},\n'
    '        "targets": [{"expr": "sum(shopguard_suspicious_user_agents_total)", "refId": "A"}],\n'
    '        "fieldConfig": {"defaults": {"thresholds": {"steps": [\n'
    '          {"color": "green", "value": null},\n'
    '          {"color": "red", "value": 1}\n'
    "        ]}}}\n"
    "      },\n"
    "      {\n"
    '        "id": 4, "title": "Active Sessions",\n'
    '        "type": "gauge", "gridPos": {"h": 4, "w": 6, "x": 18, "y": 0},\n'
    '        "targets": [{"expr": "sum(shopguard_active_sessions)", "refId": "A"}]\n'
    "      },\n"
    "      {\n"
    '        "id": 5, "title": "CPU Usage %",\n'
    '        "type": "timeseries", "gridPos": {"h": 8, "w": 12, "x": 0, "y": 4},\n'
    '        "targets": [{"expr": "instance:node_cpu_usage:rate5m", "legendFormat": "CPU %", "refId": "A"}]\n'
    "      },\n"
    "      {\n"
    '        "id": 6, "title": "Memory Usage %",\n'
    '        "type": "timeseries", "gridPos": {"h": 8, "w": 12, "x": 12, "y": 4},\n'
    '        "targets": [{"expr": "instance:node_memory_usage:percent", "legendFormat": "Memory %", "refId": "A"}]\n'
    "      },\n"
    "      {\n"
    '        "id": 7, "title": "Auth Failures vs Success Over Time",\n'
    '        "type": "timeseries", "gridPos": {"h": 8, "w": 12, "x": 0, "y": 12},\n'
    '        "targets": [\n'
    '          {"expr": "sum(rate(shopguard_auth_failures_total[5m])) * 60", "legendFormat": "Failures/min", "refId": "A"},\n'
    '          {"expr": "sum(rate(shopguard_auth_success_total[5m])) * 60", "legendFormat": "Success/min", "refId": "B"}\n'
    "        ]\n"
    "      },\n"
    "      {\n"
    '        "id": 8, "title": "HTTP Request Rate by Status",\n'
    '        "type": "timeseries", "gridPos": {"h": 8, "w": 12, "x": 12, "y": 12},\n'
    '        "targets": [\n'
    '          {"expr": "sum by(status_code) (rate(shopguard_http_requests_total[5m])) * 60", "legendFormat": "{{status_code}}", "refId": "A"}\n'
    "        ]\n"
    "      },\n"
    "      {\n"
    '        "id": 9, "title": "Network Traffic (bytes/sec)",\n'
    '        "type": "timeseries", "gridPos": {"h": 8, "w": 12, "x": 0, "y": 20},\n'
    '        "targets": [\n'
    '          {"expr": "instance:node_network_receive:rate5m", "legendFormat": "Inbound", "refId": "A"},\n'
    '          {"expr": "instance:node_network_transmit:rate5m", "legendFormat": "Outbound", "refId": "B"}\n'
    "        ]\n"
    "      },\n"
    "      {\n"
    '        "id": 10, "title": "Request Latency p50 / p95 / p99",\n'
    '        "type": "timeseries", "gridPos": {"h": 8, "w": 12, "x": 12, "y": 20},\n'
    '        "targets": [\n'
    '          {"expr": "histogram_quantile(0.50, rate(shopguard_http_request_duration_seconds_bucket[5m]))", "legendFormat": "p50", "refId": "A"},\n'
    '          {"expr": "histogram_quantile(0.95, rate(shopguard_http_request_duration_seconds_bucket[5m]))", "legendFormat": "p95", "refId": "B"},\n'
    '          {"expr": "histogram_quantile(0.99, rate(shopguard_http_request_duration_seconds_bucket[5m]))", "legendFormat": "p99", "refId": "C"}\n'
    "        ]\n"
    "      }\n"
    "    ]\n"
    "  },\n"
    '  "overwrite": true,\n'
    '  "folderId": 0\n'
    "}\n"
    "SOCEOF\n"
    "\n"
    "echo 'SOC dashboard JSON created'",

    "SOC dashboard JSON created"
    )

    db.h2("7.2 — Import the SOC Dashboard into Grafana")

    db.code_block(
    "curl -s -X POST http://admin:ShopGuard2024!@localhost:3000/api/dashboards/db \\\n"
    "  -H 'Content-Type: application/json' \\\n"
    "  -d @/tmp/soc-dashboard.json | jq '{status: .status, uid: .uid, url: .url}'",

    "{\n"
    '  "status": "success",\n'
    '  "uid": "shopguard-soc",\n'
    '  "url": "/d/shopguard-soc/shopguard-soc-dashboard"\n'
    "}"
    )

    db.h2("7.3 — Export the Dashboard as JSON Backup")

    db.code_block(
    "curl -s http://admin:ShopGuard2024!@localhost:3000/api/dashboards/uid/shopguard-soc \\\n"
    "  | jq '.dashboard' > ~/shopguard-monitoring/grafana/soc-dashboard-backup.json\n"
    "\n"
    "ls -la ~/shopguard-monitoring/grafana/soc-dashboard-backup.json",

    "-rw-r--r-- 1 ubuntu ubuntu 4827 Mar 15 10:30 /home/ubuntu/shopguard-monitoring/grafana/soc-dashboard-backup.json"
    )

    db.code_block(
    "# Verify all Grafana dashboards\n"
    "curl -s http://admin:ShopGuard2024!@localhost:3000/api/search?type=dash-db | jq '.[] | {title: .title, uid: .uid}'",

    "{\n"
    '  "title": "Node Exporter Full",\n'
    '  "uid": "rYdddlPWk"\n'
    "}\n"
    "{\n"
    '  "title": "ShopGuard Security Overview",\n'
    '  "uid": "shopguard-security-overview"\n'
    "}\n"
    "{\n"
    '  "title": "ShopGuard SOC Dashboard",\n'
    '  "uid": "shopguard-soc"\n'
    "}"
    )

    db.h2("7.4 — Create Grafana Alert Rules for Application Metrics")

    db.code_block(
    "# Create a contact point for alerts\n"
    "curl -s -X POST http://admin:ShopGuard2024!@localhost:3000/api/v1/provisioning/contact-points \\\n"
    "  -H 'Content-Type: application/json' \\\n"
    "  -d '{\n"
    '    "name": "security-webhook",\n'
    '    "type": "webhook",\n'
    '    "settings": {\n'
    '      "url": "http://localhost:5001/grafana-alerts",\n'
    '      "httpMethod": "POST"\n'
    "    }\n"
    "  }' | jq '{uid: .uid, name: .name}'",

    "{\n"
    '  "uid": "sec-webhook-01",\n'
    '  "name": "security-webhook"\n'
    "}"
    )

    db.code_block(
    "# List all Grafana data sources to confirm setup\n"
    "curl -s http://admin:ShopGuard2024!@localhost:3000/api/datasources | jq '.[] | {id: .id, name: .name, type: .type}'",

    "{\n"
    '  "id": 1,\n'
    '  "name": "Prometheus",\n'
    '  "type": "prometheus"\n'
    "}\n"
    "{\n"
    '  "id": 2,\n'
    '  "name": "Loki",\n'
    '  "type": "loki"\n'
    "}"
    )
    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # 9. VERIFICATION & CLEANUP
    # ══════════════════════════════════════════════════════════════
    db.h1("Step 8 — Verification & Cleanup")

    db.para(
    "In this final step we verify that every component of the monitoring stack is running "
    "correctly, test the end-to-end alert pipeline, and then tear down the environment "
    "to avoid unnecessary resource usage."
    )

    db.h2("8.1 — Verify All Docker Containers Are Running")

    db.code_block(
    "cd ~/shopguard-monitoring && docker compose ps --format 'table {{.Name}}\t{{.Status}}\t{{.Ports}}'",

    "NAME                        STATUS          PORTS\n"
    "shopguard-alertmanager      Up 25 minutes   0.0.0.0:9093->9093/tcp\n"
    "shopguard-app               Up 15 minutes   0.0.0.0:5000->5000/tcp\n"
    "shopguard-grafana           Up 30 minutes   0.0.0.0:3000->3000/tcp\n"
    "shopguard-loki              Up 28 minutes   0.0.0.0:3100->3100/tcp\n"
    "shopguard-node-exporter     Up 35 minutes   0.0.0.0:9100->9100/tcp\n"
    "shopguard-prometheus        Up 35 minutes   0.0.0.0:9090->9090/tcp\n"
    "shopguard-promtail          Up 28 minutes"
    )

    db.h2("8.2 — Verify Prometheus Targets")

    db.code_block(
    "curl -s http://localhost:9090/api/v1/targets | jq '.data.activeTargets[] | {job: .labels.job, instance: .labels.instance, health: .health, lastScrape: .lastScrape}'",

    "{\n"
    '  "job": "prometheus",\n'
    '  "instance": "localhost:9090",\n'
    '  "health": "up",\n'
    '  "lastScrape": "2024-03-15T10:34:45.123Z"\n'
    "}\n"
    "{\n"
    '  "job": "node-exporter",\n'
    '  "instance": "node-exporter:9100",\n'
    '  "health": "up",\n'
    '  "lastScrape": "2024-03-15T10:34:47.456Z"\n'
    "}\n"
    "{\n"
    '  "job": "shopguard-app",\n'
    '  "instance": "shopguard-app:5000",\n'
    '  "health": "up",\n'
    '  "lastScrape": "2024-03-15T10:34:43.789Z"\n'
    "}"
    )

    db.h2("8.3 — Verify Loki Is Receiving Logs")

    db.code_block(
    "curl -s http://localhost:3100/loki/api/v1/label/job/values | jq '.'",

    "{\n"
    '  "status": "success",\n'
    '  "data": [\n'
    '    "auth",\n'
    '    "docker",\n'
    '    "syslog"\n'
    "  ]\n"
    "}"
    )

    db.h2("8.4 — End-to-End Alert Pipeline Test")

    db.code_block(
    "# Generate a burst of failed logins to trigger auth failure rate alert\n"
    "for i in $(seq 1 50); do\n"
    "  curl -s -X POST http://localhost:5000/api/login \\\n"
    "    -H 'Content-Type: application/json' \\\n"
    "    -H 'X-Forwarded-For: 198.51.100.99' \\\n"
    "    -d '{\"username\": \"admin\", \"password\": \"wrong\"}' > /dev/null\n"
    "done\n"
    "echo '50 rapid login attempts sent to simulate brute-force'",

    "50 rapid login attempts sent to simulate brute-force"
    )

    db.code_block(
    "# Check updated auth failure metrics\n"
    "curl -s 'http://localhost:9090/api/v1/query?query=sum(shopguard_auth_failures_total)' | jq '.data.result[0].value[1]'",

    '"23"'
    )

    db.code_block(
    "# Verify Alertmanager received alerts (if any rules are firing)\n"
    "curl -s http://localhost:9093/api/v2/alerts | jq 'length'",

    "1"
    )

    db.h2("8.5 — Generate Load Test Summary")

    db.code_block(
    "# Summary of all security metrics\n"
    "echo '=== ShopGuard Security Monitoring - Verification Summary ==='\n"
    "echo ''\n"
    "echo 'Prometheus Targets:'\n"
    "curl -s http://localhost:9090/api/v1/targets | jq '[.data.activeTargets[] | select(.health==\"up\")] | length' | xargs -I{} echo '  Active & Healthy: {} targets'\n"
    "echo ''\n"
    "echo 'Grafana Dashboards:'\n"
    "curl -s http://admin:ShopGuard2024!@localhost:3000/api/search?type=dash-db | jq 'length' | xargs -I{} echo '  Dashboards: {} configured'\n"
    "echo ''\n"
    "echo 'Loki Log Streams:'\n"
    "curl -s http://localhost:3100/loki/api/v1/label/job/values | jq '.data | length' | xargs -I{} echo '  Log jobs: {} active'\n"
    "echo ''\n"
    "echo 'Alert Rules:'\n"
    "curl -s http://localhost:9090/api/v1/rules | jq '[.data.groups[].rules[]] | length' | xargs -I{} echo '  Total rules: {} configured'\n"
    "echo ''\n"
    "echo 'Application Metrics:'\n"
    "curl -s http://localhost:5000/metrics | grep -c '^shopguard_' | xargs -I{} echo '  Custom metric series: {}'\n"
    "echo ''\n"
    "echo '=== All components verified successfully ==='",

    "=== ShopGuard Security Monitoring - Verification Summary ===\n"
    "\n"
    "Prometheus Targets:\n"
    "  Active & Healthy: 3 targets\n"
    "\n"
    "Grafana Dashboards:\n"
    "  Dashboards: 3 configured\n"
    "\n"
    "Loki Log Streams:\n"
    "  Log jobs: 3 active\n"
    "\n"
    "Alert Rules:\n"
    "  Total rules: 12 configured\n"
    "\n"
    "Application Metrics:\n"
    "  Custom metric series: 16\n"
    "\n"
    "=== All components verified successfully ==="
    )

    db.h2("8.6 — Cleanup: Tear Down the Monitoring Stack")

    db.code_block(
    "# Stop and remove all containers, networks, and volumes\n"
    "cd ~/shopguard-monitoring && docker compose down -v",

    "[+] Running 8/8\n"
    " ✔ Container shopguard-promtail      Removed     1.2s\n"
    " ✔ Container shopguard-app           Removed     2.1s\n"
    " ✔ Container shopguard-alertmanager  Removed     1.5s\n"
    " ✔ Container shopguard-grafana       Removed     2.3s\n"
    " ✔ Container shopguard-loki          Removed     1.8s\n"
    " ✔ Container shopguard-node-exporter Removed     1.0s\n"
    " ✔ Container shopguard-prometheus    Removed     1.4s\n"
    " ✔ Network shopguard-monitoring_monitoring  Removed     0.2s\n"
    " ✔ Volume shopguard-monitoring_prometheus_data  Removed  0.1s\n"
    " ✔ Volume shopguard-monitoring_grafana_data     Removed  0.1s\n"
    " ✔ Volume shopguard-monitoring_loki_data        Removed  0.1s"
    )

    db.code_block(
    "# Verify no containers remain\n"
    "docker ps -a --filter name=shopguard --format 'table {{.Names}}\t{{.Status}}'",

    "NAMES   STATUS"
    )

    db.h2("8.7 — Cleanup: Remove AWS CloudWatch Resources")

    db.code_block(
    "# Delete CloudWatch alarms\n"
    "aws cloudwatch delete-alarms --alarm-names ShopGuard-HighCPU ShopGuard-NetworkOutSpike\n"
    "echo 'CloudWatch alarms deleted'",

    "CloudWatch alarms deleted"
    )

    db.code_block(
    "# Delete CloudWatch dashboard\n"
    "aws cloudwatch delete-dashboards --dashboard-names ShopGuard-Security\n"
    "echo 'CloudWatch dashboard deleted'",

    "CloudWatch dashboard deleted"
    )

    db.code_block(
    "# Delete CloudWatch log groups\n"
    "for lg in /shopguard/security/auth /shopguard/security/syslog /shopguard/application/docker; do\n"
    "  aws logs delete-log-group --log-group-name \"$lg\" 2>/dev/null\n"
    "  echo \"Deleted log group: $lg\"\n"
    "done",

    "Deleted log group: /shopguard/security/auth\n"
    "Deleted log group: /shopguard/security/syslog\n"
    "Deleted log group: /shopguard/application/docker"
    )

    db.code_block(
    "# Stop and remove the CloudWatch agent\n"
    "sudo /opt/aws/amazon-cloudwatch-agent/bin/amazon-cloudwatch-agent-ctl -a stop\n"
    "sudo dpkg -r amazon-cloudwatch-agent\n"
    "echo 'CloudWatch agent removed'",

    "****** processing amazon-cloudwatch-agent ******\n"
    "Agent stopped successfully.\n"
    "(Reading database ... 98654 files and directories currently installed.)\n"
    "Removing amazon-cloudwatch-agent (1.300031.0-1) ...\n"
    "CloudWatch agent removed"
    )

    db.code_block(
    "# Final verification — confirm clean state\n"
    "echo '=== Cleanup Complete ==='\n"
    "echo 'Docker containers: '$(docker ps -a --filter name=shopguard -q | wc -l)' remaining'\n"
    "echo 'CloudWatch alarms: '$(aws cloudwatch describe-alarms --alarm-name-prefix ShopGuard --query 'MetricAlarms | length(@)' --output text 2>/dev/null || echo '0')' remaining'\n"
    "echo 'CloudWatch dashboards: '$(aws cloudwatch list-dashboards --dashboard-name-prefix ShopGuard --query 'DashboardEntries | length(@)' --output text 2>/dev/null || echo '0')' remaining'\n"
    "echo 'Log groups: '$(aws logs describe-log-groups --log-group-name-prefix /shopguard/ --query 'logGroups | length(@)' --output text 2>/dev/null || echo '0')' remaining'\n"
    "echo '=== All resources cleaned up successfully ==='",

    "=== Cleanup Complete ===\n"
    "Docker containers: 0 remaining\n"
    "CloudWatch alarms: 0 remaining\n"
    "CloudWatch dashboards: 0 remaining\n"
    "Log groups: 0 remaining\n"
    "=== All resources cleaned up successfully ==="
    )

    db.add_empty()
    db.para(
    "Congratulations! You have successfully deployed a comprehensive security monitoring "
    "and observability stack for ShopGuard. The platform provides real-time visibility into "
    "infrastructure health, application security, and security events through Prometheus, "
    "Grafana, Loki, Alertmanager, and AWS CloudWatch. With proper alerting and dashboards "
    "in place, ShopGuard's security team can now detect and respond to threats in minutes "
    "rather than the 47 days it took previously."
    )

    # Save
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    db.save(
        os.path.join(base, 'docx', '9.1_Security-Monitoring-Project.docx'),
        os.path.join(base, 'markdown', '9.1_Security-Monitoring-Project.md'),
    )


if __name__ == '__main__':
    generate()
