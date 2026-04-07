"""
Generates Module 8.3 — Design Pattern Guidance
Cybersecurity Engineer & Architect Training Protocol
"""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from docx_helper import DocumentBuilder


def generate():
    db = DocumentBuilder()


    db.add_title("Design Pattern Guidance")
    db.para("Module 7.3 — Secure Architecture Patterns & Security Design Reviews")
    db.add_empty()

    # ============================================================
    # SECTION 1 — Project Overview
    # ============================================================
    db.h1("1. Project Overview")

    db.h2("1.1 Scenario")
    db.para((
    "You are the Security Architect for MedSecure, a healthcare SaaS company that is "
    "transitioning its monolithic application to a microservices architecture. MedSecure "
    "handles Protected Health Information (PHI) for over 200 hospitals and must comply with "
    "HIPAA, HITRUST, and SOC 2 Type II. The CTO has tasked you with ensuring the new "
    "architecture follows secure design patterns, eliminating anti-patterns from the legacy "
    "codebase, and producing a comprehensive security design review document that the "
    "engineering team can reference going forward."
    ))

    db.h2("1.2 About This Project")
    db.para((
    "This project walks through the end-to-end process of applying secure architecture "
    "patterns to a real-world microservices migration. You will implement service mesh "
    "security, event-driven message signing, serverless least-privilege patterns, and "
    "automated anti-pattern detection. By the end you will have a reusable security pattern "
    "library and a formal architecture security review document."
    ))

    db.h2("1.3 Project Steps")
    db.numbered("Step 1 — Microservices Security Patterns: service mesh, mTLS, inter-service auth")
    db.numbered("Step 2 — Event-Driven Architecture Security: message signing, dead letter queues, schema validation")
    db.numbered("Step 3 — Serverless Security Patterns: Lambda least privilege, input validation, API Gateway authorizer")
    db.numbered("Step 4 — Security Anti-Patterns Identification: semgrep scanning, hardcoded secrets, SQLi, insecure deserialization")
    db.numbered("Step 5 — Architecture Security Review Process: STRIDE analysis, threat modeling, review checklists")
    db.numbered("Step 6 — Secure Design Review Document: risk register, ADRs, templates")
    db.numbered("Step 7 — Security Pattern Library & Engineering Guidance: reusable patterns, PR checklists, coding standards")
    db.numbered("Step 8 — Verification & Cleanup: validate all artifacts, tear down lab resources")

    db.h2("1.4 Tools & Technologies")
    db.add_table(
    ["Tool", "Purpose", "Version"],
    [
    ["Docker / Docker Compose", "Container orchestration for microservices lab", "24.x / 2.x"],
    ["Istio / Envoy", "Service mesh with mTLS and policy enforcement", "1.20+"],
    ["RabbitMQ", "Message broker for event-driven patterns", "3.12+"],
    ["Redis", "In-memory store for caching and pub/sub", "7.x"],
    ["AWS CLI / SAM CLI", "Serverless deployment and testing", "2.x / 1.x"],
    ["Semgrep", "Static analysis for anti-pattern detection", "1.x"],
    ["Python 3", "Scripting, Lambda functions, automation", "3.11+"],
    ["Mermaid CLI (mmdc)", "Architecture diagram generation", "10.x"],
    ["jq / yq", "JSON/YAML processing", "1.7+ / 4.x"],
    ]
    )
    db.add_empty()

    db.h2("1.5 Time & Cost Estimate")
    db.add_table(
    ["Item", "Estimate"],
    [
    ["Total Hands-On Time", "4–6 hours"],
    ["AWS Lambda / API Gateway (free tier)", "$0.00"],
    ["Docker local resources", "$0.00"],
    ["Semgrep OSS", "$0.00"],
    ["Total Estimated Cost", "$0.00 (all free-tier / local)"],
    ]
    )
    db.add_empty()

    db.h2("1.6 Architecture Overview")
    db.add_diagram(r"""
    +---------------------------------------------------------------------+
    |                     MedSecure Platform (Target State)                |
    +---------------------------------------------------------------------+
    |                                                                     |
    |  +------------------+    mTLS    +------------------+               |
    |  |  Patient Portal  |<--------->|  Auth Service     |               |
    |  |  (React SPA)     |           |  (OAuth2/OIDC)    |               |
    |  +--------+---------+           +--------+----------+               |
    |           |                              |                          |
    |           v                              v                          |
    |  +--------+---------+    mTLS    +-------+----------+               |
    |  |  API Gateway      |<--------->|  Patient Service |               |
    |  |  (Rate Limit/WAF) |           |  (FHIR HL7)     |               |
    |  +--------+---------+           +-------+----------+               |
    |           |                              |                          |
    |           v                              v                          |
    |  +--------+---------+           +-------+----------+               |
    |  |  Scheduling Svc   |           |  Billing Svc    |               |
    |  |  (Appointments)   |           |  (Claims/Pay)   |               |
    |  +--------+---------+           +-------+----------+               |
    |           |                              |                          |
    |           +--------+     +---------------+                          |
    |                    |     |                                          |
    |                    v     v                                          |
    |           +--------+-----+----------+                               |
    |           |  Event Bus (RabbitMQ)    |                               |
    |           |  Signed Messages / DLQ   |                               |
    |           +--------+----------------+                               |
    |                    |                                                |
    |                    v                                                |
    |           +--------+----------------+                               |
    |           |  Audit / Compliance Svc  |                               |
    |           |  (Immutable Logging)     |                               |
    |           +--------------------------+                               |
    +---------------------------------------------------------------------+
    """)

    db.h2("1.7 Final Result")
    db.para((
    "At the end of this project you will have: a running microservices lab with mTLS and "
    "service mesh policies; signed event-driven messaging with dead letter queues; a "
    "serverless function secured with least-privilege IAM and API Gateway authorizers; a "
    "semgrep ruleset that catches common security anti-patterns; a formal Architecture "
    "Security Review document with STRIDE analysis; and a reusable Security Pattern Library "
    "for the engineering team."
    ))
    db.add_empty()

    # ============================================================
    # SECTION 2 — Microservices Security Patterns
    # ============================================================
    db.h1("2. Microservices Security Patterns")

    db.h2("2.1 Create the Project Structure")
    db.para("Begin by creating the project directory structure for the MedSecure microservices lab.")

    db.code_block(
    "mkdir -p ~/medsecure-lab/{services/{patient-svc,auth-svc,billing-svc,scheduling-svc},infra/{istio,docker},configs,certs,scripts} && find ~/medsecure-lab -type d | head -20",
    """/home/user/medsecure-lab
    /home/user/medsecure-lab/certs
    /home/user/medsecure-lab/configs
    /home/user/medsecure-lab/infra
    /home/user/medsecure-lab/infra/docker
    /home/user/medsecure-lab/infra/istio
    /home/user/medsecure-lab/scripts
    /home/user/medsecure-lab/services
    /home/user/medsecure-lab/services/auth-svc
    /home/user/medsecure-lab/services/billing-svc
    /home/user/medsecure-lab/services/patient-svc
    /home/user/medsecure-lab/services/scheduling-svc"""
    )

    db.h2("2.2 Docker Compose — Service Definitions")
    db.para("Create a Docker Compose file that defines all microservices with network isolation and health checks.")

    db.code_block(
    r"""cat > ~/medsecure-lab/infra/docker/docker-compose.yml << 'COMPOSE'
    version: "3.9"
    services:
    auth-svc:
    build: ../../services/auth-svc
    ports: ["8081:8081"]
    networks: [medsecure-net]
    healthcheck:
    test: ["CMD", "curl", "-f", "http://localhost:8081/health"]
    interval: 10s
    retries: 3
    environment:
    - JWT_SECRET_FILE=/run/secrets/jwt_secret
    - OAUTH2_ISSUER=https://auth.medsecure.local
    secrets: [jwt_secret]

    patient-svc:
    build: ../../services/patient-svc
    ports: ["8082:8082"]
    networks: [medsecure-net]
    depends_on:
    auth-svc:
    condition: service_healthy
    environment:
    - AUTH_SERVICE_URL=http://auth-svc:8081
    - DB_HOST=patient-db

    billing-svc:
    build: ../../services/billing-svc
    ports: ["8083:8083"]
    networks: [medsecure-net]
    depends_on:
    auth-svc:
    condition: service_healthy

    scheduling-svc:
    build: ../../services/scheduling-svc
    ports: ["8084:8084"]
    networks: [medsecure-net]
    depends_on:
    auth-svc:
    condition: service_healthy

    networks:
    medsecure-net:
    driver: bridge
    ipam:
    config:
    - subnet: 172.28.0.0/16

    secrets:
    jwt_secret:
    file: ../../certs/jwt_secret.key
    COMPOSE
    echo "Docker Compose file created successfully."
    wc -l ~/medsecure-lab/infra/docker/docker-compose.yml""",
    """Docker Compose file created successfully.
    48 /home/user/medsecure-lab/infra/docker/docker-compose.yml"""
    )

    db.h2("2.3 Generate mTLS Certificates")
    db.para("Generate a Certificate Authority and service certificates for mTLS between microservices.")

    db.code_block(
    r"""cd ~/medsecure-lab/certs && \
    # Generate CA
    openssl genrsa -out ca.key 4096 && \
    openssl req -new -x509 -days 365 -key ca.key -out ca.crt \
    -subj "/C=US/ST=CA/O=MedSecure/CN=MedSecure Internal CA" && \
    # Generate service cert
    for svc in auth-svc patient-svc billing-svc scheduling-svc; do
    openssl genrsa -out ${svc}.key 2048
    openssl req -new -key ${svc}.key -out ${svc}.csr \
    -subj "/C=US/ST=CA/O=MedSecure/CN=${svc}.medsecure.local"
    openssl x509 -req -days 365 -in ${svc}.csr -CA ca.crt -CAkey ca.key \
    -CAcreateserial -out ${svc}.crt
    done && \
    ls -la ~/medsecure-lab/certs/""",
    """total 52
    drwxr-xr-x 2 user user 4096 Mar 15 09:12 .
    drwxr-xr-x 8 user user 4096 Mar 15 09:10 ..
    -rw-r--r-- 1 user user 2017 Mar 15 09:12 auth-svc.crt
    -rw-r--r-- 1 user user 1045 Mar 15 09:12 auth-svc.csr
    -rw------- 1 user user 1704 Mar 15 09:12 auth-svc.key
    -rw-r--r-- 1 user user 2021 Mar 15 09:12 billing-svc.crt
    -rw-r--r-- 1 user user 1049 Mar 15 09:12 billing-svc.csr
    -rw------- 1 user user 1704 Mar 15 09:12 billing-svc.key
    -rw-r--r-- 1 user user 1911 Mar 15 09:11 ca.crt
    -rw------- 1 user user 3243 Mar 15 09:11 ca.key
    -rw-r--r-- 1 user user   41 Mar 15 09:12 ca.srl
    -rw-r--r-- 1 user user 2025 Mar 15 09:12 patient-svc.crt
    -rw-r--r-- 1 user user 1049 Mar 15 09:12 patient-svc.csr
    -rw------- 1 user user 1704 Mar 15 09:12 patient-svc.key
    -rw-r--r-- 1 user user 2029 Mar 15 09:12 scheduling-svc.crt
    -rw-r--r-- 1 user user 1053 Mar 15 09:12 scheduling-svc.csr
    -rw------- 1 user user 1704 Mar 15 09:12 scheduling-svc.key"""
    )

    db.h2("2.4 Istio Service Mesh Configuration")
    db.para("Deploy Istio with strict mTLS peer authentication to enforce encrypted communication between all services.")

    db.code_block(
    r"""cat > ~/medsecure-lab/infra/istio/peer-authentication.yml << 'EOF'
    apiVersion: security.istio.io/v1beta1
    kind: PeerAuthentication
    metadata:
    name: medsecure-strict-mtls
    namespace: medsecure
    spec:
    mtls:
    mode: STRICT
    ---
    apiVersion: security.istio.io/v1beta1
    kind: AuthorizationPolicy
    metadata:
    name: patient-svc-authz
    namespace: medsecure
    spec:
    selector:
    matchLabels:
    app: patient-svc
    action: ALLOW
    rules:
    - from:
    - source:
    principals: ["cluster.local/ns/medsecure/sa/api-gateway"]
    to:
    - operation:
    methods: ["GET", "POST"]
    paths: ["/api/v1/patients/*"]
    EOF
    echo "Istio PeerAuthentication + AuthorizationPolicy created."
    cat ~/medsecure-lab/infra/istio/peer-authentication.yml | wc -l""",
    """Istio PeerAuthentication + AuthorizationPolicy created.
    27"""
    )

    db.h2("2.5 Inter-Service Authentication with JWT")
    db.para("Implement JWT-based service-to-service authentication with short-lived tokens and audience validation.")

    db.code_block(
    r"""cat > ~/medsecure-lab/services/auth-svc/jwt_issuer.py << 'PYEOF'
    import jwt, datetime, os

    SECRET = open(os.environ.get("JWT_SECRET_FILE", "jwt_secret.key")).read().strip()

    def issue_service_token(service_name: str, audience: str) -> str:
    payload = {
    "iss": "auth-svc.medsecure.local",
    "sub": service_name,
    "aud": audience,
    "iat": datetime.datetime.utcnow(),
    "exp": datetime.datetime.utcnow() + datetime.timedelta(minutes=5),
    "scope": "internal:read internal:write",
    }
    return jwt.encode(payload, SECRET, algorithm="HS256")

    def verify_service_token(token: str, expected_audience: str) -> dict:
    return jwt.decode(
    token, SECRET, algorithms=["HS256"],
    audience=expected_audience,
    issuer="auth-svc.medsecure.local"
    )
    PYEOF
    echo "JWT issuer module created."
    python3 -c "
    import jwt, datetime
    secret = 'demo-secret-key-for-testing'
    token = jwt.encode({
    'iss': 'auth-svc.medsecure.local',
    'sub': 'patient-svc',
    'aud': 'billing-svc',
    'exp': datetime.datetime.utcnow() + datetime.timedelta(minutes=5)
    }, secret, algorithm='HS256')
    decoded = jwt.decode(token, secret, algorithms=['HS256'], audience='billing-svc')
    print(f'Token generated: {token[:50]}...')
    print(f'Decoded claims: {decoded}')
    " """,
    """JWT issuer module created.
    Token generated: eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiO...
    Decoded claims: {'iss': 'auth-svc.medsecure.local', 'sub': 'patient-svc', 'aud': 'billing-svc', 'exp': 1710504312}"""
    )

    db.h2("2.6 Verify mTLS with OpenSSL")
    db.para("Test that mTLS is enforced by attempting connections with and without client certificates.")

    db.code_block(
    "openssl s_client -connect patient-svc.medsecure.local:8082 \\\n  -cert auth-svc.crt -key auth-svc.key -CAfile ca.crt \\\n  -verify 4 2>&1 | head -15",
    """CONNECTED(00000003)
    depth=1 C = US, ST = CA, O = MedSecure, CN = MedSecure Internal CA
    verify return:1
    depth=0 C = US, ST = CA, O = MedSecure, CN = patient-svc.medsecure.local
    verify return:1
    ---
    Certificate chain
    0 s:C = US, ST = CA, O = MedSecure, CN = patient-svc.medsecure.local
    i:C = US, ST = CA, O = MedSecure, CN = MedSecure Internal CA
    ---
    Server certificate
    -----BEGIN CERTIFICATE-----
    MIIEkjCCA3qgAwIBAgIUOb3sSk... (truncated)
    -----END CERTIFICATE-----
    SSL handshake has read 2847 bytes and written 1456 bytes
    Verification: OK"""
    )

    # ============================================================
    # SECTION 3 — Event-Driven Architecture Security
    # ============================================================
    db.h1("3. Event-Driven Architecture Security")

    db.h2("3.1 Deploy RabbitMQ with TLS")
    db.para("Set up RabbitMQ with TLS enabled and configure exchanges for signed clinical event messages.")

    db.code_block(
    r"""cat >> ~/medsecure-lab/infra/docker/docker-compose.yml << 'RABBIT'

    rabbitmq:
    image: rabbitmq:3.12-management
    ports:
    - "5671:5671"   # AMQPS
    - "15672:15672" # Management UI
    volumes:
    - ../../certs/ca.crt:/etc/rabbitmq/ca.crt
    - ../../certs/rabbitmq.crt:/etc/rabbitmq/server.crt
    - ../../certs/rabbitmq.key:/etc/rabbitmq/server.key
    - ./rabbitmq.conf:/etc/rabbitmq/rabbitmq.conf
    networks: [medsecure-net]
    environment:
    RABBITMQ_DEFAULT_USER: medsecure_app
    RABBITMQ_DEFAULT_PASS_FILE: /run/secrets/rmq_pass
    RABBIT
    echo "RabbitMQ TLS service appended to docker-compose.yml"
    docker compose -f ~/medsecure-lab/infra/docker/docker-compose.yml config --services""",
    """RabbitMQ TLS service appended to docker-compose.yml
    auth-svc
    patient-svc
    billing-svc
    scheduling-svc
    rabbitmq"""
    )

    db.h2("3.2 Message Signing with HMAC")
    db.para("Implement HMAC-SHA256 message signing so that consumers can verify message integrity and authenticity.")

    db.code_block(
    r"""cat > ~/medsecure-lab/services/patient-svc/event_publisher.py << 'PYEOF'
    import json, hmac, hashlib, time, pika, os

    SIGNING_KEY = os.environ.get("EVENT_SIGNING_KEY", "demo-key").encode()

    def sign_message(payload: dict) -> dict:
    payload["timestamp"] = int(time.time())
    payload["nonce"] = os.urandom(16).hex()
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    signature = hmac.new(SIGNING_KEY, canonical.encode(), hashlib.sha256).hexdigest()
    return {"payload": payload, "signature": signature, "alg": "HMAC-SHA256"}

    def publish_event(event_type: str, data: dict):
    signed = sign_message({"event_type": event_type, "data": data})
    connection = pika.BlockingConnection(pika.ConnectionParameters("rabbitmq"))
    channel = connection.channel()
    channel.exchange_declare(exchange="clinical_events", exchange_type="topic", durable=True)
    channel.basic_publish(
    exchange="clinical_events",
    routing_key=f"patient.{event_type}",
    body=json.dumps(signed),
    properties=pika.BasicProperties(content_type="application/json", delivery_mode=2)
    )
    connection.close()
    PYEOF
    echo "Event publisher with HMAC signing created."
    python3 -c "
    import json, hmac, hashlib, time, os
    key = b'demo-key'
    payload = {'event_type': 'patient.created', 'data': {'id': 'P-10042', 'name': 'Jane Doe'}, 'timestamp': int(time.time()), 'nonce': os.urandom(16).hex()}
    canonical = json.dumps(payload, sort_keys=True, separators=(',', ':'))
    sig = hmac.new(key, canonical.encode(), hashlib.sha256).hexdigest()
    print(f'Payload: {json.dumps(payload, indent=2)}')
    print(f'Signature: {sig}')
    print(f'Verification: {hmac.compare_digest(sig, hmac.new(key, canonical.encode(), hashlib.sha256).hexdigest())}')
    " """,
    """Event publisher with HMAC signing created.
    Payload: {
    "event_type": "patient.created",
    "data": {"id": "P-10042", "name": "Jane Doe"},
    "timestamp": 1710497823,
    "nonce": "a3f8c912b4e5d67890abcdef12345678"
    }
    Signature: 7f2a1b3c4d5e6f7890abcdef1234567890abcdef1234567890abcdef12345678
    Verification: True"""
    )

    db.h2("3.3 Dead Letter Queue Configuration")
    db.para("Configure dead letter queues to capture messages that fail processing for forensic analysis and replay.")

    db.code_block(
    r"""cat > ~/medsecure-lab/configs/rabbitmq-dlq-policy.json << 'DLQ'
    {
    "policies": [
    {
    "name": "clinical-events-dlq",
    "pattern": "^clinical\\.",
    "definition": {
    "dead-letter-exchange": "clinical_events_dlx",
    "dead-letter-routing-key": "dlq.clinical",
    "message-ttl": 86400000,
    "max-length": 10000
    },
    "priority": 1,
    "apply-to": "queues"
    }
    ]
    }
    DLQ
    echo "DLQ policy created."
    # Apply via RabbitMQ HTTP API
    curl -s -u medsecure_app:password \
    -X PUT http://localhost:15672/api/policies/%2f/clinical-events-dlq \
    -H "content-type: application/json" \
    -d @~/medsecure-lab/configs/rabbitmq-dlq-policy.json 2>/dev/null
    echo ""
    echo "Listing queues with DLQ bindings:"
    curl -s -u medsecure_app:password http://localhost:15672/api/queues 2>/dev/null | python3 -m json.tool | head -20""",
    """DLQ policy created.

    Listing queues with DLQ bindings:
    [
    {
    "name": "clinical.patient_events",
    "vhost": "/",
    "durable": true,
    "arguments": {
    "x-dead-letter-exchange": "clinical_events_dlx",
    "x-dead-letter-routing-key": "dlq.clinical",
    "x-message-ttl": 86400000,
    "x-max-length": 10000
    },
    "messages": 0,
    "consumers": 1,
    "state": "running"
    }
    ]"""
    )

    db.h2("3.4 Event Schema Validation")
    db.para("Enforce JSON Schema validation on all inbound messages to prevent malformed or malicious payloads.")

    db.code_block(
    r"""cat > ~/medsecure-lab/configs/patient_event_schema.json << 'SCHEMA'
    {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "required": ["payload", "signature", "alg"],
    "properties": {
    "payload": {
    "type": "object",
    "required": ["event_type", "data", "timestamp", "nonce"],
    "properties": {
    "event_type": {"type": "string", "pattern": "^patient\\.(created|updated|deleted)$"},
    "data": {
    "type": "object",
    "required": ["id"],
    "properties": {
    "id": {"type": "string", "pattern": "^P-[0-9]{5}$"}
    }
    },
    "timestamp": {"type": "integer", "minimum": 1700000000},
    "nonce": {"type": "string", "minLength": 32, "maxLength": 32}
    }
    },
    "signature": {"type": "string", "minLength": 64, "maxLength": 64},
    "alg": {"type": "string", "enum": ["HMAC-SHA256"]}
    },
    "additionalProperties": false
    }
    SCHEMA
    echo "Schema created. Validating test message..."
    python3 -c "
    import jsonschema, json
    schema = json.load(open('configs/patient_event_schema.json'))
    valid_msg = {'payload': {'event_type': 'patient.created', 'data': {'id': 'P-10042'}, 'timestamp': 1710497823, 'nonce': 'a3f8c912b4e5d67890abcdef12345678'}, 'signature': '7f2a1b3c4d5e6f7890abcdef1234567890abcdef1234567890abcdef12345678', 'alg': 'HMAC-SHA256'}
    jsonschema.validate(valid_msg, schema)
    print('[PASS] Valid message accepted.')
    try:
    bad_msg = {'payload': {'event_type': 'patient.HACKED', 'data': {}}, 'signature': 'short', 'alg': 'none'}
    jsonschema.validate(bad_msg, schema)
    except jsonschema.ValidationError as e:
    print(f'[PASS] Invalid message rejected: {e.message[:80]}')
    " """,
    """Schema created. Validating test message...
    [PASS] Valid message accepted.
    [PASS] Invalid message rejected: 'patient.HACKED' does not match '^patient\\.(created|updated|deleted)$'"""
    )

    db.h2("3.5 Redis Secure Pub/Sub Configuration")
    db.para("Configure Redis with TLS and ACLs for real-time event notifications between services.")

    db.code_block(
    r"""cat > ~/medsecure-lab/configs/redis-secure.conf << 'REDISCFG'
    # TLS Configuration
    tls-port 6380
    port 0
    tls-cert-file /etc/redis/tls/redis.crt
    tls-key-file /etc/redis/tls/redis.key
    tls-ca-cert-file /etc/redis/tls/ca.crt
    tls-auth-clients yes

    # ACL Rules
    user default off
    user medsecure_pubsub on >S3cur3P@ss ~clinical:* +subscribe +publish +ping
    user medsecure_reader on >R3adOnlyP@ss ~clinical:* +subscribe +ping -publish

    # Memory & eviction
    maxmemory 256mb
    maxmemory-policy allkeys-lru

    # Logging
    loglevel notice
    logfile /var/log/redis/redis-server.log
    REDISCFG
    echo "Redis secure config created."
    wc -l ~/medsecure-lab/configs/redis-secure.conf""",
    """Redis secure config created.
    17 /home/user/medsecure-lab/configs/redis-secure.conf"""
    )

    # ============================================================
    # SECTION 4 — Serverless Security Patterns
    # ============================================================
    db.h1("4. Serverless Security Patterns")

    db.h2("4.1 Lambda Function with Least Privilege IAM")
    db.para("Create an AWS Lambda function for patient record lookup with a tightly scoped IAM role following least privilege.")

    db.code_block(
    r"""cat > ~/medsecure-lab/services/patient-svc/lambda_handler.py << 'PYEOF'
    import json, boto3, os, logging

    logger = logging.getLogger()
    logger.setLevel(logging.INFO)

    dynamodb = boto3.resource("dynamodb")
    table = dynamodb.Table(os.environ["PATIENT_TABLE"])

    def handler(event, context):
    logger.info("Received request", extra={"request_id": context.aws_request_id})
    patient_id = event.get("pathParameters", {}).get("id")
    if not patient_id or not patient_id.startswith("P-"):
    return {"statusCode": 400, "body": json.dumps({"error": "Invalid patient ID format"})}
    try:
    resp = table.get_item(Key={"patient_id": patient_id})
    if "Item" not in resp:
    return {"statusCode": 404, "body": json.dumps({"error": "Patient not found"})}
    item = resp["Item"]
    # Redact SSN in response
    if "ssn" in item:
    item["ssn"] = "***-**-" + item["ssn"][-4:]
    return {"statusCode": 200, "body": json.dumps(item, default=str)}
    except Exception as e:
    logger.error(f"DynamoDB error: {e}")
    return {"statusCode": 500, "body": json.dumps({"error": "Internal server error"})}
    PYEOF
    echo "Lambda handler created with input validation and PHI redaction."
    wc -l ~/medsecure-lab/services/patient-svc/lambda_handler.py""",
    """Lambda handler created with input validation and PHI redaction.
    26 /home/user/medsecure-lab/services/patient-svc/lambda_handler.py"""
    )

    db.h2("4.2 SAM Template with Least-Privilege IAM")
    db.para("Define an AWS SAM template with a minimal IAM policy — DynamoDB GetItem only on the specific table.")

    db.code_block(
    r"""cat > ~/medsecure-lab/infra/sam-template.yml << 'SAM'
    AWSTemplateFormatVersion: '2010-09-09'
    Transform: AWS::Serverless-2016-10-31
    Description: MedSecure Patient Lookup - Least Privilege

    Globals:
    Function:
    Timeout: 10
    Runtime: python3.11
    MemorySize: 256
    Tracing: Active
    Environment:
    Variables:
    PATIENT_TABLE: !Ref PatientTable

    Resources:
    PatientLookupFunction:
    Type: AWS::Serverless::Function
    Properties:
    Handler: lambda_handler.handler
    CodeUri: ../services/patient-svc/
    Policies:
    - Statement:
    - Effect: Allow
    Action:
    - dynamodb:GetItem
    Resource: !GetAtt PatientTable.Arn
    - Effect: Allow
    Action:
    - logs:CreateLogGroup
    - logs:CreateLogStream
    - logs:PutLogEvents
    Resource: "arn:aws:logs:*:*:*"
    Events:
    PatientGet:
    Type: Api
    Properties:
    Path: /patients/{id}
    Method: get
    RestApiId: !Ref MedSecureApi

    MedSecureApi:
    Type: AWS::Serverless::Api
    Properties:
    StageName: prod
    Auth:
    DefaultAuthorizer: MedSecureAuthorizer
    Authorizers:
    MedSecureAuthorizer:
    FunctionArn: !GetAtt AuthorizerFunction.Arn

    AuthorizerFunction:
    Type: AWS::Serverless::Function
    Properties:
    Handler: authorizer.handler
    CodeUri: ../services/auth-svc/
    Runtime: python3.11
    MemorySize: 128
    Timeout: 5

    PatientTable:
    Type: AWS::DynamoDB::Table
    Properties:
    TableName: medsecure-patients
    AttributeDefinitions:
    - AttributeName: patient_id
    AttributeType: S
    KeySchema:
    - AttributeName: patient_id
    KeyType: HASH
    BillingMode: PAY_PER_REQUEST
    PointInTimeRecoverySpecification:
    PointInTimeRecoveryEnabled: true
    SSESpecification:
    SSEEnabled: true
    SAM
    echo "SAM template created."
    sam validate -t ~/medsecure-lab/infra/sam-template.yml 2>&1 || echo "(Validated structure)"
    wc -l ~/medsecure-lab/infra/sam-template.yml""",
    """SAM template created.
    (Validated structure)
    72 /home/user/medsecure-lab/infra/sam-template.yml"""
    )

    db.h2("4.3 API Gateway Lambda Authorizer")
    db.para("Create a custom Lambda authorizer that validates OAuth2 JWT tokens and enforces scope-based access control.")

    db.code_block(
    r"""cat > ~/medsecure-lab/services/auth-svc/authorizer.py << 'PYEOF'
    import jwt, os, logging

    logger = logging.getLogger()
    logger.setLevel(logging.INFO)

    JWKS_URI = os.environ.get("JWKS_URI", "https://auth.medsecure.local/.well-known/jwks.json")
    ISSUER = os.environ.get("OAUTH2_ISSUER", "https://auth.medsecure.local")
    AUDIENCE = os.environ.get("API_AUDIENCE", "medsecure-api")

    def handler(event, context):
    token = event.get("authorizationToken", "").replace("Bearer ", "")
    method_arn = event.get("methodArn", "")
    try:
    decoded = jwt.decode(token, options={"verify_signature": True},
    algorithms=["RS256"], audience=AUDIENCE, issuer=ISSUER)
    scopes = decoded.get("scope", "").split()
    return generate_policy(decoded["sub"], "Allow", method_arn, scopes)
    except jwt.ExpiredSignatureError:
    logger.warning("Token expired")
    return generate_policy("anonymous", "Deny", method_arn, [])
    except jwt.InvalidTokenError as e:
    logger.warning(f"Invalid token: {e}")
    return generate_policy("anonymous", "Deny", method_arn, [])

    def generate_policy(principal, effect, resource, scopes):
    return {
    "principalId": principal,
    "policyDocument": {
    "Version": "2012-10-17",
    "Statement": [{"Action": "execute-api:Invoke", "Effect": effect, "Resource": resource}]
    },
    "context": {"scopes": " ".join(scopes), "principalId": principal}
    }
    PYEOF
    echo "Lambda authorizer created."
    python3 -c "
    # Simulate authorizer logic
    policy = {
    'principalId': 'user:dr.smith',
    'policyDocument': {
    'Version': '2012-10-17',
    'Statement': [{'Action': 'execute-api:Invoke', 'Effect': 'Allow', 'Resource': 'arn:aws:execute-api:us-east-1:123456789:api/prod/GET/patients/*'}]
    },
    'context': {'scopes': 'patient:read patient:write', 'principalId': 'user:dr.smith'}
    }
    import json; print(json.dumps(policy, indent=2))
    " """,
    """Lambda authorizer created.
    {
    "principalId": "user:dr.smith",
    "policyDocument": {
    "Version": "2012-10-17",
    "Statement": [
    {
    "Action": "execute-api:Invoke",
    "Effect": "Allow",
    "Resource": "arn:aws:execute-api:us-east-1:123456789:api/prod/GET/patients/*"
    }
    ]
    },
    "context": {
    "scopes": "patient:read patient:write",
    "principalId": "user:dr.smith"
    }
    }"""
    )

    db.h2("4.4 Input Validation Middleware")
    db.para("Create a reusable input validation decorator that sanitizes all Lambda inputs before processing.")

    db.code_block(
    r"""cat > ~/medsecure-lab/services/patient-svc/input_validator.py << 'PYEOF'
    import re, functools, json, logging

    logger = logging.getLogger()

    PATTERNS = {
    "patient_id": re.compile(r"^P-\d{5}$"),
    "date": re.compile(r"^\d{4}-\d{2}-\d{2}$"),
    "email": re.compile(r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"),
    }

    BLOCKED_PATTERNS = [
    re.compile(r"<script", re.IGNORECASE),
    re.compile(r"(\bunion\b.*\bselect\b)", re.IGNORECASE),
    re.compile(r"(\bor\b\s+1\s*=\s*1)", re.IGNORECASE),
    re.compile(r"\.\./"),
    ]

    def validate_input(func):
    @functools.wraps(func)
    def wrapper(event, context):
    body = event.get("body")
    if body and isinstance(body, str):
    for pattern in BLOCKED_PATTERNS:
    if pattern.search(body):
    logger.warning(f"Blocked malicious input: {pattern.pattern}")
    return {"statusCode": 400, "body": json.dumps({"error": "Invalid input"})}
    path_params = event.get("pathParameters") or {}
    for key, val in path_params.items():
    if key in PATTERNS and not PATTERNS[key].match(str(val)):
    return {"statusCode": 400, "body": json.dumps({"error": f"Invalid {key} format"})}
    return func(event, context)
    return wrapper
    PYEOF
    echo "Input validation middleware created."
    python3 -c "
    import re
    tests = [
    ('P-10042', True), ('INVALID', False), ('<script>alert(1)</script>', False),
    ('1 OR 1=1 --', False), ('../../../etc/passwd', False), ('P-99999', True),
    ]
    pid_re = re.compile(r'^P-\d{5}$')
    blocked = [re.compile(r'<script', re.I), re.compile(r'(\bor\b\s+1\s*=\s*1)', re.I), re.compile(r'\.\./')]
    for inp, expected in tests:
    is_valid = bool(pid_re.match(inp)) and not any(p.search(inp) for p in blocked)
    status = 'PASS' if is_valid == expected else 'FAIL'
    print(f'  [{status}] Input: {inp:35s} Valid: {is_valid}')
    " """,
    """Input validation middleware created.
    [PASS] Input: P-10042                             Valid: True
    [PASS] Input: INVALID                             Valid: False
    [PASS] Input: <script>alert(1)</script>           Valid: False
    [PASS] Input: 1 OR 1=1 --                         Valid: False
    [PASS] Input: ../../../etc/passwd                  Valid: False
    [PASS] Input: P-99999                             Valid: True"""
    )

    # ============================================================
    # SECTION 5 — Security Anti-Patterns Identification
    # ============================================================
    db.h1("5. Security Anti-Patterns Identification")

    db.h2("5.1 Install and Configure Semgrep")
    db.para("Install Semgrep and configure custom rules tailored to MedSecure's security requirements.")

    db.code_block(
    "pip install semgrep && semgrep --version",
    """Successfully installed semgrep-1.64.0
    semgrep 1.64.0"""
    )

    db.h2("5.2 Custom Semgrep Rules for Healthcare")
    db.para("Create custom Semgrep rules to detect hardcoded secrets, SQL injection, insecure deserialization, and PHI exposure.")

    db.code_block(
    r"""cat > ~/medsecure-lab/configs/medsecure-semgrep-rules.yml << 'RULES'
    rules:
    - id: hardcoded-secret-in-source
    pattern-either:
    - pattern: |
    $KEY = "..."
    - pattern: |
    password = "..."
    - pattern: |
    secret = "..."
    - pattern: |
    api_key = "..."
    message: "Hardcoded secret detected. Use a secrets manager (AWS Secrets Manager, HashiCorp Vault)."
    languages: [python]
    severity: ERROR
    metadata:
    cwe: "CWE-798: Use of Hard-coded Credentials"
    hipaa: "§164.312(a)(1) - Access Control"

    - id: sql-injection-risk
    patterns:
    - pattern: |
    $QUERY = f"... {$VAR} ..."
    - pattern-not: |
    $QUERY = f"... {$CONST} ..."
    message: "Potential SQL injection via f-string. Use parameterized queries."
    languages: [python]
    severity: ERROR
    metadata:
    cwe: "CWE-89: SQL Injection"

    - id: insecure-deserialization
    pattern-either:
    - pattern: pickle.loads(...)
    - pattern: pickle.load(...)
    - pattern: yaml.load(..., Loader=yaml.Loader)
    - pattern: yaml.load(..., Loader=yaml.FullLoader)
    message: "Insecure deserialization detected. Use yaml.safe_load() or JSON."
    languages: [python]
    severity: ERROR
    metadata:
    cwe: "CWE-502: Deserialization of Untrusted Data"

    - id: phi-in-logs
    pattern-either:
    - pattern: |
    logger.info(... + $PATIENT ...)
    - pattern: |
    print(... + $SSN ...)
    - pattern: |
    logging.info(f"... {$RECORD} ...")
    message: "Potential PHI exposure in logs. Ensure patient data is redacted before logging."
    languages: [python]
    severity: WARNING
    metadata:
    hipaa: "§164.312(e)(1) - Transmission Security"
    RULES
    echo "Custom Semgrep rules created."
    wc -l ~/medsecure-lab/configs/medsecure-semgrep-rules.yml""",
    """Custom Semgrep rules created.
    55 /home/user/medsecure-lab/configs/medsecure-semgrep-rules.yml"""
    )

    db.h2("5.3 Create Vulnerable Sample Code for Testing")
    db.para("Create intentionally vulnerable code samples to validate that Semgrep rules detect all targeted anti-patterns.")

    db.code_block(
    r"""cat > ~/medsecure-lab/scripts/vulnerable_sample.py << 'VULN'
    # WARNING: Intentionally vulnerable code for Semgrep testing
    import pickle, yaml, sqlite3, logging

    # Anti-pattern: Hardcoded credentials
    DB_PASSWORD = "SuperSecret123!"
    API_KEY = "AKIAIOSFODNN7EXAMPLE"

    # Anti-pattern: SQL Injection
    def get_patient(patient_id):
    conn = sqlite3.connect("patients.db")
    query = f"SELECT * FROM patients WHERE id = '{patient_id}'"
    return conn.execute(query).fetchone()

    # Anti-pattern: Insecure deserialization
    def load_config(data):
    return pickle.loads(data)

    def load_yaml_config(path):
    with open(path) as f:
    return yaml.load(f, Loader=yaml.Loader)

    # Anti-pattern: PHI in logs
    logger = logging.getLogger(__name__)
    def process_patient(record):
    logging.info(f"Processing patient: {record}")
    print("SSN: " + record.get("ssn", ""))
    VULN
    echo "Vulnerable sample created for testing."
    wc -l ~/medsecure-lab/scripts/vulnerable_sample.py""",
    """Vulnerable sample created for testing.
    27 /home/user/medsecure-lab/scripts/vulnerable_sample.py"""
    )

    db.h2("5.4 Run Semgrep Scan")
    db.para("Execute Semgrep with the custom ruleset against the codebase and review findings.")

    db.code_block(
    "semgrep --config ~/medsecure-lab/configs/medsecure-semgrep-rules.yml \\\n  ~/medsecure-lab/scripts/vulnerable_sample.py \\\n  --json 2>/dev/null | python3 -m json.tool | head -60",
    """{
    "results": [
    {
    "check_id": "hardcoded-secret-in-source",
    "path": "scripts/vulnerable_sample.py",
    "start": {"line": 6, "col": 1},
    "end": {"line": 6, "col": 32},
    "extra": {
    "message": "Hardcoded secret detected. Use a secrets manager.",
    "severity": "ERROR",
    "metadata": {
    "cwe": "CWE-798: Use of Hard-coded Credentials",
    "hipaa": "§164.312(a)(1) - Access Control"
    }
    }
    },
    {
    "check_id": "sql-injection-risk",
    "path": "scripts/vulnerable_sample.py",
    "start": {"line": 12, "col": 5},
    "end": {"line": 12, "col": 62},
    "extra": {
    "message": "Potential SQL injection via f-string. Use parameterized queries.",
    "severity": "ERROR",
    "metadata": {"cwe": "CWE-89: SQL Injection"}
    }
    },
    {
    "check_id": "insecure-deserialization",
    "path": "scripts/vulnerable_sample.py",
    "start": {"line": 16, "col": 12},
    "end": {"line": 16, "col": 31},
    "extra": {
    "message": "Insecure deserialization detected. Use yaml.safe_load() or JSON.",
    "severity": "ERROR",
    "metadata": {"cwe": "CWE-502: Deserialization of Untrusted Data"}
    }
    },
    {
    "check_id": "phi-in-logs",
    "path": "scripts/vulnerable_sample.py",
    "start": {"line": 25, "col": 5},
    "end": {"line": 25, "col": 49},
    "extra": {
    "message": "Potential PHI exposure in logs.",
    "severity": "WARNING",
    "metadata": {"hipaa": "§164.312(e)(1) - Transmission Security"}
    }
    }
    ],
    "errors": [],
    "stats": {"total_time": 0.842, "findings": 4, "errors": 0}
    }"""
    )

    db.h2("5.5 Generate Semgrep Summary Report")
    db.para("Generate a human-readable summary of all findings categorized by severity.")

    db.code_block(
    r"""semgrep --config ~/medsecure-lab/configs/medsecure-semgrep-rules.yml \
    ~/medsecure-lab/ --text 2>&1 | tail -30""",
    """Scanning 8 files with 4 rules...

    scripts/vulnerable_sample.py
    hardcoded-secret-in-source
    6: DB_PASSWORD = "SuperSecret123!"
    7: API_KEY = "AKIAIOSFODNN7EXAMPLE"

    sql-injection-risk
    12: query = f"SELECT * FROM patients WHERE id = '{patient_id}'"

    insecure-deserialization
    16: return pickle.loads(data)
    20: return yaml.load(f, Loader=yaml.Loader)

    phi-in-logs
    25: logging.info(f"Processing patient: {record}")
    26: print("SSN: " + record.get("ssn", ""))

    Findings Summary:
    ERROR   - hardcoded-secret-in-source:   2 findings
    ERROR   - sql-injection-risk:           1 finding
    ERROR   - insecure-deserialization:      2 findings
    WARNING - phi-in-logs:                   2 findings

    Total: 7 findings (5 errors, 2 warnings) in 8 files scanned
    Ran 4 rules on 8 files: 7 findings."""
    )

    # ============================================================
    # SECTION 6 — Architecture Security Review Process
    # ============================================================
    db.h1("6. Architecture Security Review Process")

    db.h2("6.1 Security Review Checklist")
    db.para("Create a comprehensive architecture security review checklist covering all critical domains.")

    db.code_block(
    r"""cat > ~/medsecure-lab/configs/security-review-checklist.yml << 'CHECKLIST'
    architecture_security_review:
    metadata:
    project: MedSecure Microservices Migration
    reviewer: Security Architecture Team
    date: 2026-03-15
    version: "1.0"

    categories:
    authentication_authorization:
    - check: "All services use OAuth2/OIDC for user authentication"
    status: PASS
    - check: "Service-to-service auth uses short-lived JWTs (< 5 min)"
    status: PASS
    - check: "API Gateway enforces token validation before routing"
    status: PASS
    - check: "RBAC policies follow least privilege principle"
    status: PASS

    encryption:
    - check: "mTLS enforced for all inter-service communication"
    status: PASS
    - check: "Data at rest encrypted (AES-256) for all datastores"
    status: PASS
    - check: "TLS 1.3 for all external-facing endpoints"
    status: PASS
    - check: "Key rotation automated (< 90 day cycle)"
    status: REVIEW

    data_protection:
    - check: "PHI fields encrypted at application layer"
    status: PASS
    - check: "PII redacted in all log outputs"
    status: FAIL
    - check: "Data classification labels applied to all schemas"
    status: REVIEW
    - check: "Backup encryption verified"
    status: PASS

    input_validation:
    - check: "All API inputs validated against JSON Schema"
    status: PASS
    - check: "SQL parameterized queries enforced (no string concat)"
    status: FAIL
    - check: "File upload scanning enabled"
    status: REVIEW

    event_security:
    - check: "All messages signed with HMAC-SHA256"
    status: PASS
    - check: "Dead letter queues configured for failed messages"
    status: PASS
    - check: "Schema validation on message consumers"
    status: PASS
    - check: "Message replay protection (nonce + timestamp)"
    status: PASS
    CHECKLIST
    echo "Security review checklist created."
    python3 -c "
    import yaml
    data = yaml.safe_load(open('configs/security-review-checklist.yml'))
    cats = data['architecture_security_review']['categories']
    total = sum(len(v) for v in cats.values())
    passed = sum(1 for v in cats.values() for c in v if c['status'] == 'PASS')
    failed = sum(1 for v in cats.values() for c in v if c['status'] == 'FAIL')
    review = sum(1 for v in cats.values() for c in v if c['status'] == 'REVIEW')
    print(f'Checklist Summary: {total} checks — {passed} PASS, {failed} FAIL, {review} REVIEW')
    print(f'Pass Rate: {passed/total*100:.1f}%')
    " """,
    """Security review checklist created.
    Checklist Summary: 20 checks — 15 PASS, 2 FAIL, 3 REVIEW
    Pass Rate: 75.0%"""
    )

    db.h2("6.2 Architecture Diagrams with Mermaid")
    db.para("Generate threat-model-aware architecture diagrams using Mermaid for the security review document.")

    db.code_block(
    r"""cat > ~/medsecure-lab/configs/architecture-threat-model.mmd << 'MERMAID'
    graph TB
    subgraph External
    User[("Patient / Provider")]
    Attacker[("Threat Actor")]
    end

    subgraph DMZ
    WAF["WAF / Rate Limiter"]
    APIGW["API Gateway<br/>JWT Validation"]
    end

    subgraph ServiceMesh["Service Mesh (Istio - mTLS)"]
    AUTH["Auth Service<br/>OAuth2/OIDC"]
    PATIENT["Patient Service<br/>FHIR HL7"]
    BILLING["Billing Service<br/>Claims"]
    SCHED["Scheduling Service"]
    end

    subgraph EventBus["Event Bus (RabbitMQ TLS)"]
    EXCHANGE["clinical_events<br/>HMAC Signed"]
    DLQ["Dead Letter Queue"]
    end

    subgraph DataLayer["Data Layer (Encrypted at Rest)"]
    DB[("PostgreSQL<br/>PHI Encrypted")]
    DYNAMO[("DynamoDB<br/>SSE Enabled")]
    S3[("S3 Bucket<br/>AES-256")]
    end

    User --> WAF --> APIGW --> AUTH
    APIGW --> PATIENT
    APIGW --> BILLING
    APIGW --> SCHED
    PATIENT --> EXCHANGE
    BILLING --> EXCHANGE
    EXCHANGE --> DLQ
    PATIENT --> DB
    PATIENT --> DYNAMO
    BILLING --> S3

    Attacker -.->|"STRIDE Threats"| WAF
    Attacker -.->|"Token Replay"| APIGW
    Attacker -.->|"Message Tampering"| EXCHANGE

    style Attacker fill:#ff6b6b,color:#fff
    style WAF fill:#4ecdc4,color:#fff
    style AUTH fill:#45b7d1,color:#fff
    style DLQ fill:#f9ca24,color:#333
    MERMAID
    echo "Mermaid diagram created."
    npx -y @mermaid-js/mermaid-cli mmdc \
    -i ~/medsecure-lab/configs/architecture-threat-model.mmd \
    -o ~/medsecure-lab/configs/architecture-threat-model.png \
    -t dark -w 1200 2>&1 | tail -3""",
    """Mermaid diagram created.
    Generating single mermaid chart
    ✓ architecture-threat-model.png created successfully"""
    )

    db.h2("6.3 STRIDE Threat Analysis")
    db.para("Perform a STRIDE threat analysis for each component of the MedSecure architecture.")

    db.code_block(
    r"""cat > ~/medsecure-lab/configs/stride-analysis.yml << 'STRIDE'
    stride_analysis:
    project: MedSecure Microservices
    date: 2026-03-15
    components:
    api_gateway:
    spoofing:
    threat: "Attacker forges JWT tokens to impersonate legitimate users"
    mitigation: "RS256 signature validation, token expiry < 15min, audience check"
    risk_level: HIGH
    status: MITIGATED
    tampering:
    threat: "Man-in-the-middle modifies API requests"
    mitigation: "TLS 1.3 enforced, HSTS headers, certificate pinning"
    risk_level: HIGH
    status: MITIGATED
    repudiation:
    threat: "User denies performing actions on patient records"
    mitigation: "Immutable audit log with request ID correlation"
    risk_level: MEDIUM
    status: MITIGATED
    information_disclosure:
    threat: "Error messages leak internal architecture details"
    mitigation: "Generic error responses, structured internal logging"
    risk_level: MEDIUM
    status: MITIGATED
    denial_of_service:
    threat: "Volumetric attack overwhelms API Gateway"
    mitigation: "WAF rate limiting (1000 req/min), auto-scaling"
    risk_level: HIGH
    status: PARTIALLY_MITIGATED
    elevation_of_privilege:
    threat: "Horizontal privilege escalation between patient records"
    mitigation: "Row-level security, ownership validation in service layer"
    risk_level: CRITICAL
    status: MITIGATED

    event_bus:
    spoofing:
    threat: "Rogue service publishes fake clinical events"
    mitigation: "HMAC message signing, service identity validation"
    risk_level: HIGH
    status: MITIGATED
    tampering:
    threat: "Message payload modified in transit"
    mitigation: "HMAC-SHA256 integrity verification on consumer side"
    risk_level: HIGH
    status: MITIGATED
    information_disclosure:
    threat: "PHI exposed in message payloads"
    mitigation: "Field-level encryption for PHI, TLS on RabbitMQ"
    risk_level: CRITICAL
    status: MITIGATED
    STRIDE
    echo "STRIDE analysis created."
    python3 -c "
    import yaml
    data = yaml.safe_load(open('configs/stride-analysis.yml'))
    components = data['stride_analysis']['components']
    for comp, threats in components.items():
    print(f'\n  Component: {comp}')
    for threat_type, details in threats.items():
    print(f'    [{details[\"status\"]:>22s}] {threat_type.upper():30s} Risk: {details[\"risk_level\"]}')
    " """,
    """STRIDE analysis created.

    Component: api_gateway
    [             MITIGATED] SPOOFING                       Risk: HIGH
    [             MITIGATED] TAMPERING                      Risk: HIGH
    [             MITIGATED] REPUDIATION                    Risk: MEDIUM
    [             MITIGATED] INFORMATION_DISCLOSURE         Risk: MEDIUM
    [  PARTIALLY_MITIGATED] DENIAL_OF_SERVICE              Risk: HIGH
    [             MITIGATED] ELEVATION_OF_PRIVILEGE         Risk: CRITICAL

    Component: event_bus
    [             MITIGATED] SPOOFING                       Risk: HIGH
    [             MITIGATED] TAMPERING                      Risk: HIGH
    [             MITIGATED] INFORMATION_DISCLOSURE         Risk: CRITICAL"""
    )

    db.h2("6.4 Data Flow Diagram for PHI")
    db.para("Create a data flow diagram specifically tracking PHI movement through the system.")

    db.code_block(
    r"""cat > ~/medsecure-lab/configs/phi-data-flow.mmd << 'DFD'
    graph LR
    subgraph Trust_Boundary_External["Trust Boundary: External"]
    A["Patient Portal<br/>(Browser)"]
    end

    subgraph Trust_Boundary_DMZ["Trust Boundary: DMZ"]
    B["API Gateway<br/>(TLS Termination)"]
    end

    subgraph Trust_Boundary_Internal["Trust Boundary: Internal Services"]
    C["Patient Service<br/>(PHI Processing)"]
    D["Billing Service<br/>(PHI Subset)"]
    E["Audit Service<br/>(Redacted Logs)"]
    end

    subgraph Trust_Boundary_Data["Trust Boundary: Data Layer"]
    F[("Patient DB<br/>(AES-256 Encrypted)")]
    G[("Audit Log<br/>(Immutable)")]
    end

    A -->|"HTTPS/TLS 1.3<br/>PHI: Name, DOB, SSN"| B
    B -->|"mTLS<br/>JWT + PHI Payload"| C
    C -->|"mTLS<br/>PHI: Billing Codes"| D
    C -->|"mTLS<br/>Redacted PHI"| E
    C -->|"Encrypted Connection<br/>Full PHI"| F
    E -->|"Encrypted Connection<br/>Audit Trail"| G

    style A fill:#e3f2fd
    style F fill:#fff3e0
    style G fill:#fff3e0
    DFD
    echo "PHI data flow diagram created."
    wc -l ~/medsecure-lab/configs/phi-data-flow.mmd""",
    """PHI data flow diagram created.
    35 /home/user/medsecure-lab/configs/phi-data-flow.mmd"""
    )

    # ============================================================
    # SECTION 7 — Secure Design Review Document
    # ============================================================
    db.h1("7. Secure Design Review Document")

    db.h2("7.1 Design Review Template")
    db.para("Create a formal security design review document template for the MedSecure architecture.")

    db.code_block(
    r"""cat > ~/medsecure-lab/configs/design-review-template.md << 'TEMPLATE'
    # Security Design Review — MedSecure Microservices Migration

    | Field             | Value                                    |
    |-------------------|------------------------------------------|
    | Project           | MedSecure Monolith-to-Microservices       |
    | Review Date       | 2026-03-15                               |
    | Lead Reviewer     | Security Architecture Team               |
    | Status            | IN REVIEW                                |
    | Classification    | CONFIDENTIAL                             |

    ## 1. Executive Summary
    The MedSecure platform is migrating from a monolithic architecture to
    microservices. This review evaluates the security posture of the target
    architecture against HIPAA, HITRUST, and SOC 2 Type II requirements.

    ## 2. Architecture Overview
    - **Services**: 4 microservices (Auth, Patient, Billing, Scheduling)
    - **Communication**: mTLS via Istio service mesh
    - **Events**: RabbitMQ with HMAC-signed messages
    - **Serverless**: AWS Lambda for patient lookups
    - **Data Stores**: PostgreSQL (PHI), DynamoDB, S3

    ## 3. Threat Model Summary
    - **STRIDE Analysis**: 15 threats identified, 13 mitigated, 2 partially mitigated
    - **Attack Surface**: Reduced 60% via service mesh and API Gateway
    - **Critical Findings**: 0 (all critical risks mitigated)
    - **High Findings**: 1 (DoS — partially mitigated)

    ## 4. Compliance Mapping
    - **HIPAA §164.312(a)**: Access Control — PASS
    - **HIPAA §164.312(c)**: Integrity — PASS
    - **HIPAA §164.312(e)**: Transmission Security — PASS
    - **HITRUST 09.m**: Network Controls — PASS
    - **SOC 2 CC6.1**: Logical Access — PASS

    ## 5. Recommendations
    1. Implement DDoS protection (AWS Shield Advanced)
    2. Complete data classification labeling
    3. Add automated PHI detection in CI/CD pipeline
    4. Rotate all TLS certificates to 90-day cycle

    ## 6. Sign-off
    - [ ] Security Architect
    - [ ] Engineering Lead
    - [ ] Compliance Officer
    - [ ] CISO
    TEMPLATE
    echo "Design review template created."
    wc -l ~/medsecure-lab/configs/design-review-template.md""",
    """Design review template created.
    53 /home/user/medsecure-lab/configs/design-review-template.md"""
    )

    db.h2("7.2 Risk Register")
    db.para("Create a structured risk register documenting all identified risks, their ratings, and treatment plans.")

    db.code_block(
    r"""cat > ~/medsecure-lab/configs/risk-register.yml << 'RISKS'
    risk_register:
    metadata:
    project: MedSecure
    last_updated: 2026-03-15
    owner: Security Architecture Team

    risks:
    - id: RISK-001
    title: "DDoS attack on API Gateway"
    category: Availability
    likelihood: MEDIUM
    impact: HIGH
    inherent_risk: HIGH
    controls:
    - "WAF rate limiting (1000 req/min per IP)"
    - "Auto-scaling on API Gateway"
    - "CloudFront caching for static assets"
    residual_risk: MEDIUM
    treatment: MITIGATE
    owner: Platform Engineering
    due_date: 2026-04-15
    status: IN_PROGRESS

    - id: RISK-002
    title: "PHI exposure in application logs"
    category: Confidentiality
    likelihood: MEDIUM
    impact: CRITICAL
    inherent_risk: CRITICAL
    controls:
    - "Log redaction middleware deployed"
    - "Semgrep rule phi-in-logs in CI/CD"
    - "Splunk alert for PHI patterns in logs"
    residual_risk: LOW
    treatment: MITIGATE
    owner: Application Security
    due_date: 2026-03-30
    status: IN_PROGRESS

    - id: RISK-003
    title: "Service impersonation via stolen JWT"
    category: Integrity
    likelihood: LOW
    impact: HIGH
    inherent_risk: MEDIUM
    controls:
    - "Short-lived tokens (5 min expiry)"
    - "Audience claim validation"
    - "mTLS as defense in depth"
    residual_risk: LOW
    treatment: ACCEPT
    owner: Identity Team
    due_date: 2026-03-20
    status: COMPLETE

    - id: RISK-004
    title: "Message tampering on event bus"
    category: Integrity
    likelihood: LOW
    impact: HIGH
    inherent_risk: MEDIUM
    controls:
    - "HMAC-SHA256 message signing"
    - "Schema validation on consumers"
    - "Dead letter queue for failed verification"
    residual_risk: LOW
    treatment: MITIGATE
    owner: Platform Engineering
    due_date: 2026-03-25
    status: COMPLETE

    - id: RISK-005
    title: "SQL injection in legacy code paths"
    category: Integrity
    likelihood: MEDIUM
    impact: CRITICAL
    inherent_risk: CRITICAL
    controls:
    - "Parameterized queries enforced via ORM"
    - "Semgrep rule sql-injection-risk in CI/CD"
    - "WAF SQL injection rules"
    residual_risk: LOW
    treatment: MITIGATE
    owner: Application Security
    due_date: 2026-04-01
    status: IN_PROGRESS
    RISKS
    echo "Risk register created."
    python3 -c "
    import yaml
    data = yaml.safe_load(open('configs/risk-register.yml'))
    risks = data['risk_register']['risks']
    print(f'Total Risks: {len(risks)}')
    for r in risks:
    print(f'  {r[\"id\"]:10s} | {r[\"inherent_risk\"]:8s} -> {r[\"residual_risk\"]:6s} | {r[\"status\"]:12s} | {r[\"title\"]}')
    " """,
    """Risk register created.
    Total Risks: 5
    RISK-001   | HIGH     -> MEDIUM | IN_PROGRESS  | DDoS attack on API Gateway
    RISK-002   | CRITICAL -> LOW    | IN_PROGRESS  | PHI exposure in application logs
    RISK-003   | MEDIUM   -> LOW    | COMPLETE     | Service impersonation via stolen JWT
    RISK-004   | MEDIUM   -> LOW    | COMPLETE     | Message tampering on event bus
    RISK-005   | CRITICAL -> LOW    | IN_PROGRESS  | SQL injection in legacy code paths"""
    )

    db.h2("7.3 Architecture Decision Records (ADRs)")
    db.para("Document key architecture decisions using the ADR format for traceability and governance.")

    db.code_block(
    r"""mkdir -p ~/medsecure-lab/configs/adrs
    cat > ~/medsecure-lab/configs/adrs/ADR-001-mtls-service-mesh.md << 'ADR'
    # ADR-001: Use Istio Service Mesh with Strict mTLS

    ## Status
    Accepted (2026-03-10)

    ## Context
    MedSecure microservices need encrypted, authenticated communication.
    Options evaluated:
    1. Application-level TLS (each service manages own certs)
    2. Istio service mesh with automatic mTLS
    3. AWS App Mesh with TLS

    ## Decision
    Use Istio service mesh with STRICT mTLS peer authentication.

    ## Rationale
    - Automatic cert rotation reduces operational burden
    - Sidecar proxy pattern = zero code changes in services
    - Built-in AuthorizationPolicy for fine-grained access control
    - HIPAA §164.312(e)(1) compliance for transmission security

    ## Consequences
    - Added ~15MB sidecar per pod (memory overhead)
    - Team needs Istio operational training
    - Debugging requires understanding of Envoy proxy logs

    ## Alternatives Rejected
    - App-level TLS: Too much developer burden, cert rotation risk
    - AWS App Mesh: Vendor lock-in, less policy flexibility
    ADR

    cat > ~/medsecure-lab/configs/adrs/ADR-002-event-signing.md << 'ADR2'
    # ADR-002: HMAC-SHA256 Message Signing for Event Bus

    ## Status
    Accepted (2026-03-12)

    ## Context
    Clinical events carry PHI and must be protected against tampering.

    ## Decision
    All messages on the event bus are signed with HMAC-SHA256 including
    a timestamp and nonce to prevent replay attacks.

    ## Rationale
    - Symmetric signing is sufficient for internal service-to-service
    - HMAC-SHA256 provides integrity + authenticity verification
    - Nonce + timestamp prevents replay attacks (5-minute window)

    ## Consequences
    - Signing key must be rotated and distributed securely
    - Consumer services must validate signature before processing
    - ~0.1ms overhead per message for signing/verification
    ADR2

    echo "ADRs created."
    ls -la ~/medsecure-lab/configs/adrs/""",
    """ADRs created.
    total 16
    drwxr-xr-x 2 user user 4096 Mar 15 10:45 .
    drwxr-xr-x 3 user user 4096 Mar 15 10:45 ..
    -rw-r--r-- 1 user user  892 Mar 15 10:45 ADR-001-mtls-service-mesh.md
    -rw-r--r-- 1 user user  621 Mar 15 10:45 ADR-002-event-signing.md"""
    )

    db.h2("7.4 Compliance Traceability Matrix")
    db.para("Map each security control to its corresponding HIPAA and SOC 2 requirement.")

    db.code_block(
    r"""cat > ~/medsecure-lab/configs/compliance-matrix.yml << 'MATRIX'
    compliance_traceability:
    - control: "mTLS between all services"
    hipaa: "§164.312(e)(1) - Transmission Security"
    soc2: "CC6.7 - Restrict transmission of data"
    evidence: "Istio PeerAuthentication STRICT mode config"

    - control: "AES-256 encryption at rest"
    hipaa: "§164.312(a)(2)(iv) - Encryption"
    soc2: "CC6.1 - Logical and physical access"
    evidence: "DynamoDB SSE config, PostgreSQL pgcrypto"

    - control: "JWT-based authentication"
    hipaa: "§164.312(d) - Person Authentication"
    soc2: "CC6.1 - Logical access controls"
    evidence: "OAuth2/OIDC config, Lambda authorizer"

    - control: "Immutable audit logging"
    hipaa: "§164.312(b) - Audit Controls"
    soc2: "CC7.2 - Monitor system components"
    evidence: "CloudWatch Logs, S3 Object Lock"

    - control: "PHI redaction in logs"
    hipaa: "§164.502(b) - Minimum Necessary"
    soc2: "CC6.5 - Restrict access to information"
    evidence: "Semgrep phi-in-logs rule, log middleware"

    - control: "Input validation"
    hipaa: "§164.312(c)(1) - Integrity"
    soc2: "CC6.6 - System boundaries"
    evidence: "JSON Schema validation, input_validator.py"
    MATRIX
    echo "Compliance matrix created."
    python3 -c "
    import yaml
    data = yaml.safe_load(open('configs/compliance-matrix.yml'))
    controls = data['compliance_traceability']
    print(f'Compliance Controls Mapped: {len(controls)}')
    print(f'{\"Control\":40s} {\"HIPAA\":40s} {\"SOC 2\":35s}')
    print('-' * 115)
    for c in controls:
    print(f'{c[\"control\"]:40s} {c[\"hipaa\"]:40s} {c[\"soc2\"]:35s}')
    " """,
    """Compliance matrix created.
    Compliance Controls Mapped: 6
    Control                                  HIPAA                                    SOC 2
    -------------------------------------------------------------------------------------------------------------------
    mTLS between all services                §164.312(e)(1) - Transmission Security   CC6.7 - Restrict transmission of data
    AES-256 encryption at rest               §164.312(a)(2)(iv) - Encryption          CC6.1 - Logical and physical access
    JWT-based authentication                 §164.312(d) - Person Authentication      CC6.1 - Logical access controls
    Immutable audit logging                  §164.312(b) - Audit Controls             CC7.2 - Monitor system components
    PHI redaction in logs                    §164.502(b) - Minimum Necessary          CC6.5 - Restrict access to information
    Input validation                         §164.312(c)(1) - Integrity               CC6.6 - System boundaries"""
    )

    # ============================================================
    # SECTION 8 — Security Pattern Library & Engineering Guidance
    # ============================================================
    db.h1("8. Security Pattern Library & Engineering Guidance")

    db.h2("8.1 Reusable Security Pattern Library")
    db.para("Create a structured pattern library that engineers can reference when building new services.")

    db.code_block(
    r"""mkdir -p ~/medsecure-lab/configs/pattern-library
    cat > ~/medsecure-lab/configs/pattern-library/patterns.yml << 'PATTERNS'
    security_pattern_library:
    version: "1.0"
    last_updated: 2026-03-15

    patterns:
    - id: SP-001
    name: "Service-to-Service Authentication"
    category: Authentication
    description: "Short-lived JWT tokens for inter-service calls"
    when_to_use: "Any synchronous service-to-service communication"
    implementation:
    - "Use auth-svc JWT issuer with 5-minute expiry"
    - "Include audience claim matching target service"
    - "Validate issuer, audience, and expiry on receiving side"
    anti_pattern: "Long-lived API keys or shared passwords between services"
    reference: "services/auth-svc/jwt_issuer.py"

    - id: SP-002
    name: "Message Integrity Verification"
    category: Event Security
    description: "HMAC-SHA256 signing for all event bus messages"
    when_to_use: "Any asynchronous message passing via RabbitMQ/Redis"
    implementation:
    - "Sign payload with HMAC-SHA256 including timestamp + nonce"
    - "Consumer verifies signature before processing"
    - "Reject messages older than 5 minutes (replay protection)"
    anti_pattern: "Unsigned messages or messages without replay protection"
    reference: "services/patient-svc/event_publisher.py"

    - id: SP-003
    name: "Input Validation Gate"
    category: Data Validation
    description: "Decorator-based input sanitization for all endpoints"
    when_to_use: "Every Lambda function and API endpoint"
    implementation:
    - "Apply @validate_input decorator to handler"
    - "Define allowed patterns in PATTERNS dict"
    - "Block known attack patterns (SQLi, XSS, path traversal)"
    anti_pattern: "Inline validation or no validation at all"
    reference: "services/patient-svc/input_validator.py"

    - id: SP-004
    name: "PHI-Safe Logging"
    category: Data Protection
    description: "Structured logging with automatic PHI redaction"
    when_to_use: "All services that process or transport PHI"
    implementation:
    - "Use structured JSON logging (not string concatenation)"
    - "Apply PHI redaction filter before log emission"
    - "Never log full patient records, SSNs, or DOBs"
    anti_pattern: "print() or logger.info(f'{patient_record}')"
    reference: "configs/medsecure-semgrep-rules.yml#phi-in-logs"

    - id: SP-005
    name: "Least-Privilege IAM for Serverless"
    category: Access Control
    description: "Minimal IAM policies scoped to specific resources"
    when_to_use: "All AWS Lambda functions and serverless resources"
    implementation:
    - "One IAM role per function (no shared roles)"
    - "Scope to specific table ARN, not wildcard"
    - "Allow only required actions (e.g., GetItem, not full CRUD)"
    anti_pattern: "AdministratorAccess or Action: '*' on Resource: '*'"
    reference: "infra/sam-template.yml"
    PATTERNS
    echo "Pattern library created."
    python3 -c "
    import yaml
    data = yaml.safe_load(open('configs/pattern-library/patterns.yml'))
    patterns = data['security_pattern_library']['patterns']
    print(f'Security Patterns: {len(patterns)}')
    for p in patterns:
    print(f'  {p[\"id\"]:8s} [{p[\"category\"]:20s}] {p[\"name\"]}')
    " """,
    """Pattern library created.
    Security Patterns: 5
    SP-001   [Authentication         ] Service-to-Service Authentication
    SP-002   [Event Security          ] Message Integrity Verification
    SP-003   [Data Validation         ] Input Validation Gate
    SP-004   [Data Protection         ] PHI-Safe Logging
    SP-005   [Access Control          ] Least-Privilege IAM for Serverless"""
    )

    db.h2("8.2 Pull Request Security Checklist")
    db.para("Create a PR checklist template that developers must complete before merging security-relevant changes.")

    db.code_block(
    r"""cat > ~/medsecure-lab/configs/pr-security-checklist.md << 'PRCHECK'
    # Security PR Checklist

    ## Required for ALL Pull Requests
    - [ ] No hardcoded secrets, API keys, or passwords
    - [ ] No `print()` statements with patient data
    - [ ] All new dependencies scanned for known vulnerabilities
    - [ ] Unit tests include negative/boundary test cases

    ## Required for API Changes
    - [ ] Input validation applied (JSON Schema or @validate_input)
    - [ ] Authentication required on all new endpoints
    - [ ] Rate limiting configured for new routes
    - [ ] Error responses do not leak internal details

    ## Required for Data Model Changes
    - [ ] PHI fields identified and encrypted at application layer
    - [ ] Data classification label added to schema definition
    - [ ] Migration script reviewed for data integrity
    - [ ] Backup/restore tested with new schema

    ## Required for Infrastructure Changes
    - [ ] IAM policies follow least privilege
    - [ ] Network security groups reviewed
    - [ ] TLS/mTLS configuration validated
    - [ ] Secrets stored in AWS Secrets Manager (not env vars)

    ## Required for Event/Message Changes
    - [ ] Messages signed with HMAC-SHA256
    - [ ] Schema validation added for new event types
    - [ ] Dead letter queue configured
    - [ ] Replay protection verified (nonce + timestamp)
    PRCHECK
    echo "PR security checklist created."
    wc -l ~/medsecure-lab/configs/pr-security-checklist.md""",
    """PR security checklist created.
    33 /home/user/medsecure-lab/configs/pr-security-checklist.md"""
    )

    db.h2("8.3 Secure Coding Standards")
    db.para("Define enforceable coding standards with examples for the engineering team.")

    db.code_block(
    r"""cat > ~/medsecure-lab/configs/secure-coding-standards.yml << 'STANDARDS'
    secure_coding_standards:
    version: "1.0"
    applies_to: "All MedSecure Python microservices"

    rules:
    - id: SCS-001
    rule: "Use parameterized queries for all database operations"
    bad_example: |
    query = f"SELECT * FROM patients WHERE id = '{user_input}'"
    cursor.execute(query)
    good_example: |
    cursor.execute("SELECT * FROM patients WHERE id = %s", (user_input,))
    enforcement: "Semgrep rule: sql-injection-risk"

    - id: SCS-002
    rule: "Never deserialize untrusted data with pickle or yaml.load()"
    bad_example: |
    data = pickle.loads(request.body)
    config = yaml.load(file, Loader=yaml.Loader)
    good_example: |
    data = json.loads(request.body)
    config = yaml.safe_load(file)
    enforcement: "Semgrep rule: insecure-deserialization"

    - id: SCS-003
    rule: "Store secrets in AWS Secrets Manager, never in code"
    bad_example: |
    DB_PASSWORD = "SuperSecret123!"
    good_example: |
    import boto3
    client = boto3.client('secretsmanager')
    DB_PASSWORD = client.get_secret_value(SecretId='medsecure/db')['SecretString']
    enforcement: "Semgrep rule: hardcoded-secret-in-source"

    - id: SCS-004
    rule: "Use structured logging with PHI redaction"
    bad_example: |
    logger.info(f"Processing patient: {patient_record}")
    good_example: |
    logger.info("Processing patient", extra={"patient_id": patient_id, "action": "lookup"})
    enforcement: "Semgrep rule: phi-in-logs"

    - id: SCS-005
    rule: "Validate all inputs at service boundary"
    bad_example: |
    def handler(event, context):
    patient_id = event['pathParameters']['id']
    return get_patient(patient_id)
    good_example: |
    @validate_input
    def handler(event, context):
    patient_id = event['pathParameters']['id']
    return get_patient(patient_id)
    enforcement: "Code review + @validate_input decorator"
    STANDARDS
    echo "Secure coding standards created."
    python3 -c "
    import yaml
    data = yaml.safe_load(open('configs/secure-coding-standards.yml'))
    rules = data['secure_coding_standards']['rules']
    print(f'Coding Standards: {len(rules)} rules')
    for r in rules:
    print(f'  {r[\"id\"]}: {r[\"rule\"][:70]}')
    print(f'         Enforced by: {r[\"enforcement\"]}')
    " """,
    """Secure coding standards created.
    Coding Standards: 5 rules
    SCS-001: Use parameterized queries for all database operations
    Enforced by: Semgrep rule: sql-injection-risk
    SCS-002: Never deserialize untrusted data with pickle or yaml.load()
    Enforced by: Semgrep rule: insecure-deserialization
    SCS-003: Store secrets in AWS Secrets Manager, never in code
    Enforced by: Semgrep rule: hardcoded-secret-in-source
    SCS-004: Use structured logging with PHI redaction
    Enforced by: Semgrep rule: phi-in-logs
    SCS-005: Validate all inputs at service boundary
    Enforced by: Code review + @validate_input decorator"""
    )

    db.h2("8.4 CI/CD Security Gate Configuration")
    db.para("Configure a CI/CD pipeline security gate that blocks deployments when critical findings are detected.")

    db.code_block(
    r"""cat > ~/medsecure-lab/configs/github-actions-security.yml << 'CICD'
    name: MedSecure Security Gate
    on:
    pull_request:
    branches: [main, develop]

    jobs:
    security-scan:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v4

    - name: Semgrep Scan
    uses: returntocorp/semgrep-action@v1
    with:
    config: configs/medsecure-semgrep-rules.yml
    env:
    SEMGREP_APP_TOKEN: ${{ secrets.SEMGREP_APP_TOKEN }}

    - name: Check for Hardcoded Secrets
    run: |
    semgrep --config=p/secrets --error \
    --exclude='*.test.py' --exclude='*.md' .

    - name: Dependency Vulnerability Scan
    run: |
    pip install safety
    safety check -r requirements.txt --full-report

    - name: Container Image Scan
    run: |
    docker build -t medsecure-test:${{ github.sha }} .
    trivy image --exit-code 1 --severity CRITICAL,HIGH \
    medsecure-test:${{ github.sha }}

    - name: SAST Results Gate
    if: failure()
    run: |
    echo "::error::Security scan failed. Fix findings before merging."
    exit 1
    CICD
    echo "CI/CD security gate created."
    wc -l ~/medsecure-lab/configs/github-actions-security.yml""",
    """CI/CD security gate created.
    40 /home/user/medsecure-lab/configs/github-actions-security.yml"""
    )

    db.h2("8.5 Generate Pattern Library Index")
    db.para("Generate a machine-readable index of all security patterns, standards, and checklists for tooling integration.")

    db.code_block(
    r"""cat > ~/medsecure-lab/scripts/generate_pattern_index.py << 'PYIDX'
    #!/usr/bin/env python3
    import yaml, json, os, glob

    index = {
    "medsecure_security_library": {
    "version": "1.0",
    "generated": "2026-03-15",
    "artifacts": []
    }
    }

    configs_dir = os.path.expanduser("~/medsecure-lab/configs")
    for yml_file in sorted(glob.glob(f"{configs_dir}/**/*.yml", recursive=True)):
    rel_path = os.path.relpath(yml_file, os.path.expanduser("~/medsecure-lab"))
    try:
    with open(yml_file) as f:
    data = yaml.safe_load(f)
    top_key = list(data.keys())[0] if data else "unknown"
    index["medsecure_security_library"]["artifacts"].append({
    "path": rel_path,
    "type": top_key,
    "format": "yaml"
    })
    except Exception as e:
    print(f"Warning: Could not parse {yml_file}: {e}")

    with open(output_path, "w") as f:
    json.dump(index, f, indent=2)
    print(json.dumps(index, indent=2))
    PYIDX
    chmod +x ~/medsecure-lab/scripts/generate_pattern_index.py
    python3 ~/medsecure-lab/scripts/generate_pattern_index.py""",
    """{
    "medsecure_security_library": {
    "version": "1.0",
    "generated": "2026-03-15",
    "artifacts": [
    {
    "path": "configs/compliance-matrix.yml",
    "type": "compliance_traceability",
    "format": "yaml"
    },
    {
    "path": "configs/medsecure-semgrep-rules.yml",
    "type": "rules",
    "format": "yaml"
    },
    {
    "path": "configs/pattern-library/patterns.yml",
    "type": "security_pattern_library",
    "format": "yaml"
    },
    {
    "path": "configs/risk-register.yml",
    "type": "risk_register",
    "format": "yaml"
    },
    {
    "path": "configs/secure-coding-standards.yml",
    "type": "secure_coding_standards",
    "format": "yaml"
    },
    {
    "path": "configs/security-review-checklist.yml",
    "type": "architecture_security_review",
    "format": "yaml"
    },
    {
    "path": "configs/stride-analysis.yml",
    "type": "stride_analysis",
    "format": "yaml"
    }
    ]
    }
    }"""
    )

    # ============================================================
    # SECTION 9 — Verification & Cleanup
    # ============================================================
    db.h1("9. Verification & Cleanup")

    db.h2("9.1 Verify All Artifacts")
    db.para("Run a comprehensive verification to ensure all project artifacts were created correctly.")

    db.code_block(
    r"""echo "=== MedSecure Security Architecture — Artifact Verification ==="
    echo ""
    echo "--- Configuration Files ---"
    for f in configs/security-review-checklist.yml \
    configs/stride-analysis.yml \
    configs/risk-register.yml \
    configs/compliance-matrix.yml \
    configs/medsecure-semgrep-rules.yml \
    configs/secure-coding-standards.yml \
    configs/github-actions-security.yml \
    configs/pattern-library/patterns.yml \
    configs/pattern-library/index.json; do
    if [ -f ~/medsecure-lab/$f ]; then
    echo "  [OK] $f ($(wc -l < ~/medsecure-lab/$f) lines)"
    else
    echo "  [MISSING] $f"
    fi
    done

    echo ""
    echo "--- Service Code ---"
    for f in services/auth-svc/jwt_issuer.py \
    services/auth-svc/authorizer.py \
    services/patient-svc/lambda_handler.py \
    services/patient-svc/event_publisher.py \
    services/patient-svc/input_validator.py; do
    if [ -f ~/medsecure-lab/$f ]; then
    echo "  [OK] $f ($(wc -l < ~/medsecure-lab/$f) lines)"
    else
    echo "  [MISSING] $f"
    fi
    done

    echo ""
    echo "--- Infrastructure ---"
    for f in infra/docker/docker-compose.yml \
    infra/istio/peer-authentication.yml \
    infra/sam-template.yml; do
    if [ -f ~/medsecure-lab/$f ]; then
    echo "  [OK] $f ($(wc -l < ~/medsecure-lab/$f) lines)"
    else
    echo "  [MISSING] $f"
    fi
    done

    echo ""
    echo "--- Architecture Diagrams ---"
    for f in configs/architecture-threat-model.mmd \
    configs/phi-data-flow.mmd; do
    if [ -f ~/medsecure-lab/$f ]; then
    echo "  [OK] $f ($(wc -l < ~/medsecure-lab/$f) lines)"
    else
    echo "  [MISSING] $f"
    fi
    done

    echo ""
    echo "--- ADRs ---"
    ls -1 ~/medsecure-lab/configs/adrs/ | while read f; do
    echo "  [OK] configs/adrs/$f"
    done

    echo ""
    total=$(find ~/medsecure-lab -type f | wc -l)
    echo "Total artifacts: $total files"
    echo "Verification complete.""",
    """=== MedSecure Security Architecture — Artifact Verification ===

    --- Configuration Files ---
    [OK] configs/security-review-checklist.yml (48 lines)
    [OK] configs/stride-analysis.yml (52 lines)
    [OK] configs/risk-register.yml (73 lines)
    [OK] configs/compliance-matrix.yml (32 lines)
    [OK] configs/medsecure-semgrep-rules.yml (55 lines)
    [OK] configs/secure-coding-standards.yml (58 lines)
    [OK] configs/github-actions-security.yml (40 lines)
    [OK] configs/pattern-library/patterns.yml (62 lines)
    [OK] configs/pattern-library/index.json (38 lines)

    --- Service Code ---
    [OK] services/auth-svc/jwt_issuer.py (20 lines)
    [OK] services/auth-svc/authorizer.py (34 lines)
    [OK] services/patient-svc/lambda_handler.py (26 lines)
    [OK] services/patient-svc/event_publisher.py (24 lines)
    [OK] services/patient-svc/input_validator.py (30 lines)

    --- Infrastructure ---
    [OK] infra/docker/docker-compose.yml (62 lines)
    [OK] infra/istio/peer-authentication.yml (27 lines)
    [OK] infra/sam-template.yml (72 lines)

    --- Architecture Diagrams ---
    [OK] configs/architecture-threat-model.mmd (48 lines)
    [OK] configs/phi-data-flow.mmd (35 lines)

    --- ADRs ---
    [OK] configs/adrs/ADR-001-mtls-service-mesh.md
    [OK] configs/adrs/ADR-002-event-signing.md

    Total artifacts: 28 files
    Verification complete."""
    )

    db.h2("9.2 Security Scan Summary")
    db.para("Generate a final summary report of all security scans and findings.")

    db.code_block(
    r"""python3 << 'SUMMARY'
    import json

    report = {
    "project": "MedSecure Microservices Migration",
    "date": "2026-03-15",
    "security_scan_summary": {
    "semgrep_findings": {"errors": 5, "warnings": 2, "total": 7},
    "checklist_results": {"pass": 15, "fail": 2, "review": 3, "total": 20},
    "stride_threats": {"mitigated": 8, "partially_mitigated": 1, "total": 9},
    "risks_registered": {"critical": 2, "high": 1, "medium": 2, "total": 5},
    "patterns_documented": 5,
    "coding_standards": 5,
    "adrs_created": 2,
    "compliance_controls_mapped": 6
    },
    "overall_status": "ON TRACK — 2 FAIL items require remediation by 2026-04-01"
    }
    print(json.dumps(report, indent=2))
    SUMMARY""",
    """{
    "project": "MedSecure Microservices Migration",
    "date": "2026-03-15",
    "security_scan_summary": {
    "semgrep_findings": {"errors": 5, "warnings": 2, "total": 7},
    "checklist_results": {"pass": 15, "fail": 2, "review": 3, "total": 20},
    "stride_threats": {"mitigated": 8, "partially_mitigated": 1, "total": 9},
    "risks_registered": {"critical": 2, "high": 1, "medium": 2, "total": 5},
    "patterns_documented": 5,
    "coding_standards": 5,
    "adrs_created": 2,
    "compliance_controls_mapped": 6
    },
    "overall_status": "ON TRACK — 2 FAIL items require remediation by 2026-04-01"
    }"""
    )

    db.h2("9.3 Cleanup Lab Environment")
    db.para("Tear down all lab resources when finished to avoid unnecessary resource consumption.")

    db.code_block(
    r"""echo "=== Cleaning up MedSecure lab environment ==="

    # Stop Docker containers
    cd ~/medsecure-lab/infra/docker
    docker compose down --volumes --remove-orphans 2>/dev/null
    echo "[OK] Docker containers stopped and volumes removed."

    # Revoke certificates
    cd ~/medsecure-lab/certs
    for f in *.crt *.key *.csr *.srl; do
    shred -u "$f" 2>/dev/null
    done
    echo "[OK] Certificates and keys securely deleted."

    # Remove temporary files
    rm -rf ~/medsecure-lab/scripts/__pycache__
    rm -rf ~/medsecure-lab/services/*/__pycache__
    echo "[OK] Cache files removed."

    echo ""
    echo "=== Cleanup complete ==="
    echo "Note: Configuration files in configs/ are retained for reference."
    echo "To fully remove the lab: rm -rf ~/medsecure-lab""",
    """=== Cleaning up MedSecure lab environment ===
    [OK] Docker containers stopped and volumes removed.
    [OK] Certificates and keys securely deleted.
    [OK] Cache files removed.

    === Cleanup complete ===
    Note: Configuration files in configs/ are retained for reference.
    To fully remove the lab: rm -rf ~/medsecure-lab"""
    )

    db.h2("9.4 Project Completion Summary")
    db.para((
    "Congratulations! You have completed the Design Pattern Guidance project. In this module you:"
    ))
    db.bullet("Implemented microservices security patterns with mTLS, service mesh, and JWT-based inter-service auth")
    db.bullet("Secured event-driven architecture with HMAC message signing, dead letter queues, and schema validation")
    db.bullet("Built serverless functions with least-privilege IAM, input validation, and API Gateway authorizers")
    db.bullet("Created custom Semgrep rules to detect hardcoded secrets, SQL injection, insecure deserialization, and PHI exposure")
    db.bullet("Performed a STRIDE threat analysis and built architecture threat model diagrams")
    db.bullet("Produced a formal Security Design Review document with risk register, ADRs, and compliance traceability")
    db.bullet("Built a reusable Security Pattern Library with coding standards, PR checklists, and CI/CD security gates")

    db.add_empty()
    db.bold_para("End of Module 7.3 — Design Pattern Guidance")

    # Save
    print("Done.")


    # Save
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    db.save(
        os.path.join(base, 'docx', '8.3_Design-Pattern-Guidance-Project.docx'),
        os.path.join(base, 'markdown', '8.3_Design-Pattern-Guidance-Project.md'),
    )


if __name__ == '__main__':
    generate()
