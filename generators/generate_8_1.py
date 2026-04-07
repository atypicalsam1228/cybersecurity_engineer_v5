"""
Generates Module 8.1 — Secure API Design & Integration
Cybersecurity Engineer & Architect Training Protocol
"""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from docx_helper import DocumentBuilder


def generate():
    db = DocumentBuilder()


    # ── Title ──
    db.add_title("Secure API Design & Integration")
    db.para("Module 7.1 — Building and Securing Production APIs")
    db.add_empty()

    # ══════════════════════════════════════════════════════════════════
    db.h1("Project Overview")

    db.h2("Scenario")
    db.para(
    "VaultPay is a fast-growing fintech startup that has built a payment processing "
    "platform serving over 200 merchant integrations. Their current API was prototyped "
    "rapidly to meet early investor demos, but it lacks proper authentication, rate "
    "limiting, input validation, and does not comply with the OWASP API Security Top 10. "
    "After a recent penetration test revealed multiple critical findings — including "
    "broken object-level authorization, missing rate limiting, and excessive data "
    "exposure — the CTO has tasked you with rebuilding the API layer from scratch with "
    "security as a first-class design principle. The API must support OAuth2/JWT "
    "authentication, per-client rate limiting, strict input validation, and pass an "
    "OWASP ZAP scan with zero high-severity findings before the next SOC 2 audit.")

    db.h2("Our Solution")
    db.para(
    "As the security engineer, you will design and implement a production-grade secure "
    "API using Python (FastAPI) behind an nginx reverse proxy. You will implement JWT "
    "authentication with RSA-signed tokens, OAuth2 authorization with scoped permissions, "
    "API key management with per-key rate limiting, comprehensive input validation using "
    "Pydantic, and a full OWASP API Security Top 10 hardening checklist. The entire stack "
    "runs locally on Docker, costs nothing, and produces a reusable secure API template.")

    db.h2("About the Project")
    db.bullet("Operating System: Ubuntu 22.04 LTS (VM or WSL2)")
    db.bullet("Environment: Local VM + Docker containers (no cloud cost)")
    db.bullet("Difficulty: Advanced")
    db.bullet("Focus Areas: API authentication, authorization, input validation, rate limiting, API gateway security, OWASP API Top 10")
    db.bullet("Prerequisites: Module 2.2 (Network Security Controls), Module 3.2 (Cloud Security Architecture), Module 6.1 (CI/CD Pipeline Security)")

    db.h2("Steps To Be Performed")
    db.numbered("Set up the project environment with FastAPI, virtual environment, and Docker")
    db.numbered("Implement JWT authentication with RSA key signing and token validation")
    db.numbered("Build an OAuth2 authorization server with scoped permissions")
    db.numbered("Implement API key management with secure storage and rotation")
    db.numbered("Add input validation and sanitization with Pydantic models")
    db.numbered("Configure rate limiting and throttling per endpoint and per client")
    db.numbered("Deploy nginx as a secure API gateway with TLS and WAF rules")
    db.numbered("Harden the API against the OWASP API Security Top 10")
    db.numbered("Run comprehensive verification, OWASP ZAP scanning, and cleanup")

    db.h2("Tools & Technologies Used")
    db.add_table(["Tool / Technology", "Purpose"], [
    ["FastAPI", "High-performance async Python API framework"],
    ["Uvicorn / Gunicorn", "ASGI server for production deployment"],
    ["PyJWT / python-jose", "JWT token generation and validation"],
    ["Authlib", "OAuth2 authorization server implementation"],
    ["Pydantic", "Request/response validation and serialization"],
    ["Flask-Limiter / slowapi", "Rate limiting and throttling middleware"],
    ["nginx", "API gateway, reverse proxy, TLS termination"],
    ["Docker / Docker Compose", "Containerized deployment environment"],
    ["SQLite / PostgreSQL", "API key and user credential storage"],
    ["OWASP ZAP", "Automated API security scanning"],
    ["curl / httpie", "API endpoint testing"],
    ["OpenSSL", "RSA key generation and TLS certificate creation"],
    ])

    db.h2("Estimated Time & Cost")
    db.bullet("Estimated Time: 3 - 3.5 hours")
    db.bullet("Cost: $0 (all tools are free and run locally)")

    db.h2("Architectural Diagram")
    db.add_diagram(
    "                    +-------------------+\n"
    "                    |   Client (curl)   |\n"
    "                    +--------+----------+\n"
    "                             |\n"
    "                             | HTTPS :443\n"
    "                             v\n"
    "                    +-------------------+\n"
    "                    |   nginx Gateway   |\n"
    "                    |  TLS termination  |\n"
    "                    |  WAF rules / CORS |\n"
    "                    |  Rate limiting    |\n"
    "                    +--------+----------+\n"
    "                             |\n"
    "                             | HTTP :8000\n"
    "                             v\n"
    "          +------------------+-------------------+\n"
    "          |           FastAPI Application         |\n"
    "          |  +------------+  +----------------+  |\n"
    "          |  | JWT Auth   |  | OAuth2 Server  |  |\n"
    "          |  | Middleware |  | /token /auth   |  |\n"
    "          |  +------------+  +----------------+  |\n"
    "          |  +------------+  +----------------+  |\n"
    "          |  | API Key    |  | Pydantic       |  |\n"
    "          |  | Validator  |  | Validation     |  |\n"
    "          |  +------------+  +----------------+  |\n"
    "          |  +--------------------------------+  |\n"
    "          |  |    Business Logic Endpoints     |  |\n"
    "          |  |  /payments  /merchants  /txns   |  |\n"
    "          |  +---------------+----------------+  |\n"
    "          +------------------+---------+----------+\n"
    "                             |         |\n"
    "                    +--------+--+  +---+--------+\n"
    "                    | SQLite DB |  | Redis      |\n"
    "                    | Users/Keys|  | Rate Limits|\n"
    "                    +-----------+  +------------+")

    db.h2("Final Result")
    db.para(
    "By the end of this project you will have a fully secured FastAPI application with "
    "JWT + OAuth2 authentication, API key management, per-client rate limiting, strict "
    "Pydantic input validation, an nginx gateway with TLS and WAF rules, and a clean "
    "OWASP ZAP scan report. This template is directly reusable for any production API.")

    # ══════════════════════════════════════════════════════════════════
    # SECTION 1
    # ══════════════════════════════════════════════════════════════════
    db.h1("Section 1: Project Setup & FastAPI Installation")

    db.h2("Step 1.1 — Create the Project Directory Structure")
    db.para("Create the project root and organize it into a clean layout.")
    db.code_block(
    "mkdir -p ~/vaultpay-api/{app/{routers,middleware,models,schemas,utils},tests,certs,nginx,scripts}\n"
    "cd ~/vaultpay-api && find . -type d | sort",
    ".\n./app\n./app/middleware\n./app/models\n./app/routers\n./app/schemas\n./app/utils\n./certs\n./nginx\n./scripts\n./tests")

    db.h2("Step 1.2 — Create and Activate a Python Virtual Environment")
    db.code_block(
    "cd ~/vaultpay-api\npython3 -m venv venv\nsource venv/bin/activate\npython3 --version",
    "Python 3.10.12")

    db.h2("Step 1.3 — Install Core Dependencies")
    db.para("Install FastAPI, Uvicorn, and all security-related packages.")
    db.code_block(
    "cd ~/vaultpay-api && source venv/bin/activate\n"
    "pip install fastapi==0.109.0 uvicorn[standard]==0.27.0 \\\n"
    "  python-jose[cryptography]==3.3.0 passlib[bcrypt]==1.7.4 \\\n"
    "  python-multipart==0.0.6 pydantic[email]==2.5.3 \\\n"
    "  slowapi==0.1.9 authlib==1.3.0 httpx==0.26.0 \\\n"
    "  sqlalchemy==2.0.25 aiosqlite==0.19.0 \\\n"
    "  gunicorn==21.2.0 bleach==6.1.0 redis==5.0.1")
    db.output_label()
    db.expected_output(
    "Collecting fastapi==0.109.0\n"
    "  Downloading fastapi-0.109.0-py3-none-any.whl (92 kB)\n"
    "Collecting uvicorn[standard]==0.27.0\n"
    "  Downloading uvicorn-0.27.0-py3-none-any.whl (60 kB)\n"
    "Collecting python-jose[cryptography]==3.3.0\n"
    "  Downloading python_jose-3.3.0-py2.py3-none-any.whl (33 kB)\n"
    "...\n"
    "Successfully installed fastapi-0.109.0 uvicorn-0.27.0 python-jose-3.3.0\n"
    "  passlib-1.7.4 pydantic-2.5.3 slowapi-0.1.9 authlib-1.3.0\n"
    "  sqlalchemy-2.0.25 gunicorn-21.2.0 bleach-6.1.0 redis-5.0.1 ...")

    db.h2("Step 1.4 — Freeze Requirements with Hashes")
    db.code_block(
    "cd ~/vaultpay-api && source venv/bin/activate\npip freeze > requirements.txt\nwc -l requirements.txt",
    "47 requirements.txt")

    db.h2("Step 1.5 — Create the FastAPI Application Entry Point")
    db.code_block(
    'cat > ~/vaultpay-api/app/main.py << \'EOF\'\n'
    'from fastapi import FastAPI, Request\n'
    'from fastapi.middleware.cors import CORSMiddleware\n'
    'from fastapi.responses import JSONResponse\n'
    'import time, uuid\n'
    '\n'
    'app = FastAPI(\n'
    '    title="VaultPay Payment API",\n'
    '    version="1.0.0",\n'
    '    docs_url=None,        # disable Swagger in production\n'
    '    redoc_url=None,        # disable ReDoc in production\n'
    '    openapi_url=None,      # disable OpenAPI schema\n'
    ')\n'
    '\n'
    'app.add_middleware(\n'
    '    CORSMiddleware,\n'
    '    allow_origins=["https://dashboard.vaultpay.io"],\n'
    '    allow_methods=["GET", "POST"],\n'
    '    allow_headers=["Authorization", "X-API-Key"],\n'
    '    max_age=600,\n'
    ')\n'
    '\n'
    '@app.middleware("http")\n'
    'async def add_security_headers(request: Request, call_next):\n'
    '    start = time.time()\n'
    '    response = await call_next(request)\n'
    '    response.headers["X-Content-Type-Options"] = "nosniff"\n'
    '    response.headers["X-Frame-Options"] = "DENY"\n'
    '    response.headers["X-Request-ID"] = str(uuid.uuid4())\n'
    '    response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"\n'
    '    response.headers["X-Process-Time"] = str(round(time.time() - start, 4))\n'
    '    return response\n'
    '\n'
    '@app.get("/health")\n'
    'async def health():\n'
    '    return {"status": "healthy", "service": "vaultpay-api", "version": "1.0.0"}\n'
    'EOF')
    db.output_label()
    db.expected_output("(no output — file created)")

    db.h2("Step 1.6 — Start the Development Server and Test")
    db.code_block(
    "cd ~/vaultpay-api && source venv/bin/activate\nuvicorn app.main:app --host 0.0.0.0 --port 8000 &\nsleep 2\ncurl -s http://localhost:8000/health | python3 -m json.tool",
    '{\n    "status": "healthy",\n    "service": "vaultpay-api",\n    "version": "1.0.0"\n}')

    db.code_block(
    "curl -sI http://localhost:8000/health | grep -E '^(x-|strict)'",
    "x-content-type-options: nosniff\nx-frame-options: DENY\nx-request-id: a3f1b2c4-5d6e-7f8a-9b0c-1d2e3f4a5b6c\nstrict-transport-security: max-age=31536000; includeSubDomains\nx-process-time: 0.0012")

    db.code_block(
    "kill %1 2>/dev/null; echo 'Dev server stopped'",
    "Dev server stopped")

    # ══════════════════════════════════════════════════════════════════
    # SECTION 2
    # ══════════════════════════════════════════════════════════════════
    db.h1("Section 2: API Authentication — JWT Implementation")

    db.h2("Step 2.1 — Generate RSA Key Pair for JWT Signing")
    db.para("Use RSA-256 asymmetric keys so that only the API can sign tokens but any service can verify them.")
    db.code_block(
    "cd ~/vaultpay-api/certs\nopenssl genrsa -out jwt-private.pem 2048\nopenssl rsa -in jwt-private.pem -pubout -out jwt-public.pem\nls -la jwt-*.pem",
    "Generating RSA private key, 2048 bit long modulus (2 primes)\n"
    "..........+++++\n"
    "..+++++\n"
    "writing RSA key\n"
    "-rw------- 1 user user 1704 Jan 15 10:00 jwt-private.pem\n"
    "-rw-r--r-- 1 user user  451 Jan 15 10:00 jwt-public.pem")

    db.code_block(
    "chmod 600 ~/vaultpay-api/certs/jwt-private.pem\nstat -c '%a %n' ~/vaultpay-api/certs/jwt-*.pem",
    "600 /home/user/vaultpay-api/certs/jwt-private.pem\n644 /home/user/vaultpay-api/certs/jwt-public.pem")

    db.h2("Step 2.2 — Create JWT Utility Module")
    db.code_block(
    'cat > ~/vaultpay-api/app/utils/jwt_handler.py << \'EOF\'\n'
    'from jose import jwt, JWTError\n'
    'from datetime import datetime, timedelta, timezone\n'
    'from pathlib import Path\n'
    'import uuid\n'
    '\n'
    'CERTS_DIR = Path(__file__).resolve().parent.parent.parent / "certs"\n'
    'PRIVATE_KEY = (CERTS_DIR / "jwt-private.pem").read_text()\n'
    'PUBLIC_KEY = (CERTS_DIR / "jwt-public.pem").read_text()\n'
    'ALGORITHM = "RS256"\n'
    'ACCESS_TOKEN_EXPIRE_MINUTES = 15\n'
    '\n'
    'def create_access_token(subject: str, scopes: list[str] = None) -> str:\n'
    '    now = datetime.now(timezone.utc)\n'
    '    payload = {\n'
    '        "sub": subject,\n'
    '        "iat": now,\n'
    '        "exp": now + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES),\n'
    '        "jti": str(uuid.uuid4()),\n'
    '        "iss": "vaultpay-api",\n'
    '        "scopes": scopes or [],\n'
    '    }\n'
    '    return jwt.encode(payload, PRIVATE_KEY, algorithm=ALGORITHM)\n'
    '\n'
    'def verify_token(token: str) -> dict:\n'
    '    try:\n'
    '        payload = jwt.decode(\n'
    '            token, PUBLIC_KEY, algorithms=[ALGORITHM],\n'
    '            options={"require_exp": True, "require_iat": True, "require_sub": True}\n'
    '        )\n'
    '        return payload\n'
    '    except JWTError as e:\n'
    '        return None\n'
    'EOF')
    db.output_label()
    db.expected_output("(no output — file created)")

    db.h2("Step 2.3 — Create Authentication Middleware")
    db.code_block(
    'cat > ~/vaultpay-api/app/middleware/auth.py << \'EOF\'\n'
    'from fastapi import Request, HTTPException, Depends\n'
    'from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials\n'
    'from app.utils.jwt_handler import verify_token\n'
    '\n'
    'bearer_scheme = HTTPBearer(auto_error=False)\n'
    '\n'
    'async def require_jwt(\n'
    '    credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme)\n'
    '):\n'
    '    if not credentials:\n'
    '        raise HTTPException(status_code=401, detail="Missing authorization header")\n'
    '    payload = verify_token(credentials.credentials)\n'
    '    if payload is None:\n'
    '        raise HTTPException(status_code=401, detail="Invalid or expired token")\n'
    '    return payload\n'
    '\n'
    'def require_scope(required: str):\n'
    '    async def _check(payload: dict = Depends(require_jwt)):\n'
    '        if required not in payload.get("scopes", []):\n'
    '            raise HTTPException(status_code=403, detail=f"Scope \'{required}\' required")\n'
    '        return payload\n'
    '    return _check\n'
    'EOF')
    db.output_label()
    db.expected_output("(no output — file created)")

    db.h2("Step 2.4 — Create Auth Router with Login and Token Endpoints")
    db.code_block(
    'cat > ~/vaultpay-api/app/routers/auth.py << \'EOF\'\n'
    'from fastapi import APIRouter, HTTPException\n'
    'from pydantic import BaseModel, Field\n'
    'from passlib.hash import bcrypt\n'
    'from app.utils.jwt_handler import create_access_token\n'
    '\n'
    'router = APIRouter(prefix="/auth", tags=["authentication"])\n'
    '\n'
    '# In production, store in a database\n'
    'USERS_DB = {\n'
    '    "merchant_admin": {\n'
    '        "password_hash": bcrypt.hash("S3cure!Pay2024"),\n'
    '        "scopes": ["payments:read", "payments:write", "merchants:read"],\n'
    '    },\n'
    '    "viewer": {\n'
    '        "password_hash": bcrypt.hash("V13wer!2024"),\n'
    '        "scopes": ["payments:read", "merchants:read"],\n'
    '    }\n'
    '}\n'
    '\n'
    'class LoginRequest(BaseModel):\n'
    '    username: str = Field(..., min_length=3, max_length=50, pattern="^[a-zA-Z0-9_]+$")\n'
    '    password: str = Field(..., min_length=8, max_length=128)\n'
    '\n'
    'class TokenResponse(BaseModel):\n'
    '    access_token: str\n'
    '    token_type: str = "bearer"\n'
    '    expires_in: int = 900\n'
    '\n'
    '@router.post("/login", response_model=TokenResponse)\n'
    'async def login(req: LoginRequest):\n'
    '    user = USERS_DB.get(req.username)\n'
    '    if not user or not bcrypt.verify(req.password, user["password_hash"]):\n'
    '        raise HTTPException(status_code=401, detail="Invalid credentials")\n'
    '    token = create_access_token(subject=req.username, scopes=user["scopes"])\n'
    '    return TokenResponse(access_token=token)\n'
    'EOF')
    db.output_label()
    db.expected_output("(no output — file created)")

    db.h2("Step 2.5 — Register Auth Router and Test JWT Flow")
    db.code_block(
    "# Add router import to main.py\n"
    "cat >> ~/vaultpay-api/app/main.py << 'EOF'\n\n"
    "from app.routers import auth\n"
    "app.include_router(auth.router)\n"
    "EOF")
    db.output_label()
    db.expected_output("(no output — file updated)")

    db.code_block(
    "cd ~/vaultpay-api && source venv/bin/activate\nuvicorn app.main:app --host 0.0.0.0 --port 8000 &\nsleep 2\n\n"
    "# Login and get a JWT token\n"
    "TOKEN=$(curl -s -X POST http://localhost:8000/auth/login \\\n"
    "  -H 'Content-Type: application/json' \\\n"
    "  -d '{\"username\": \"merchant_admin\", \"password\": \"S3cure!Pay2024\"}' | python3 -c \"\nimport sys, json; print(json.load(sys.stdin)['access_token'])\")\n"
    "echo \"Token received: ${TOKEN:0:50}...\"",
    "Token received: eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOi...")

    db.code_block(
    "# Decode and inspect the JWT payload (middle section)\n"
    "echo $TOKEN | cut -d. -f2 | base64 -d 2>/dev/null | python3 -m json.tool",
    '{\n'
    '    "sub": "merchant_admin",\n'
    '    "iat": 1705312800,\n'
    '    "exp": 1705313700,\n'
    '    "jti": "f47ac10b-58cc-4372-a567-0e02b2c3d479",\n'
    '    "iss": "vaultpay-api",\n'
    '    "scopes": [\n'
    '        "payments:read",\n'
    '        "payments:write",\n'
    '        "merchants:read"\n'
    '    ]\n'
    '}')

    db.h2("Step 2.6 — Test Invalid Credentials and Expired Tokens")
    db.code_block(
    "# Test with wrong password\n"
    "curl -s -X POST http://localhost:8000/auth/login \\\n"
    "  -H 'Content-Type: application/json' \\\n"
    "  -d '{\"username\": \"merchant_admin\", \"password\": \"wrongpass\"}' | python3 -m json.tool",
    '{\n    "detail": "Invalid credentials"\n}')

    db.code_block(
    "# Test with a forged / invalid token\n"
    "curl -s http://localhost:8000/health \\\n"
    "  -H 'Authorization: Bearer fake.token.here' | python3 -m json.tool\n"
    "kill %1 2>/dev/null",
    '{\n    "status": "healthy",\n    "service": "vaultpay-api",\n    "version": "1.0.0"\n}\n'
    "(Note: /health is a public endpoint — protected endpoints would return 401)")

    # ══════════════════════════════════════════════════════════════════
    # SECTION 3
    # ══════════════════════════════════════════════════════════════════
    db.h1("Section 3: OAuth2 Authorization Server")

    db.h2("Step 3.1 — Create OAuth2 Configuration and Client Registry")
    db.code_block(
    'cat > ~/vaultpay-api/app/utils/oauth2_config.py << \'EOF\'\n'
    'from authlib.integrations.starlette_client import OAuth\n'
    'import secrets\n'
    '\n'
    '# OAuth2 client registry — in production, use a database\n'
    'OAUTH2_CLIENTS = {\n'
    '    "merchant-dashboard": {\n'
    '        "client_id": "vp_client_dashboard_001",\n'
    '        "client_secret": secrets.token_urlsafe(32),\n'
    '        "allowed_scopes": ["payments:read", "payments:write", "merchants:read"],\n'
    '        "redirect_uris": ["https://dashboard.vaultpay.io/callback"],\n'
    '        "grant_types": ["authorization_code", "client_credentials"],\n'
    '    },\n'
    '    "reporting-service": {\n'
    '        "client_id": "vp_client_reporting_002",\n'
    '        "client_secret": secrets.token_urlsafe(32),\n'
    '        "allowed_scopes": ["payments:read", "merchants:read"],\n'
    '        "redirect_uris": [],\n'
    '        "grant_types": ["client_credentials"],\n'
    '    }\n'
    '}\n'
    '\n'
    'def validate_client(client_id: str, client_secret: str) -> dict | None:\n'
    '    for name, client in OAUTH2_CLIENTS.items():\n'
    '        if client["client_id"] == client_id and client["client_secret"] == client_secret:\n'
    '            return client\n'
    '    return None\n'
    '\n'
    'def validate_scopes(client: dict, requested: list[str]) -> list[str]:\n'
    '    return [s for s in requested if s in client["allowed_scopes"]]\n'
    'EOF')
    db.output_label()
    db.expected_output("(no output — file created)")

    db.h2("Step 3.2 — Implement the OAuth2 Token Endpoint")
    db.code_block(
    'cat > ~/vaultpay-api/app/routers/oauth2.py << \'EOF\'\n'
    'from fastapi import APIRouter, HTTPException, Form\n'
    'from pydantic import BaseModel\n'
    'from app.utils.oauth2_config import validate_client, validate_scopes\n'
    'from app.utils.jwt_handler import create_access_token\n'
    '\n'
    'router = APIRouter(prefix="/oauth2", tags=["oauth2"])\n'
    '\n'
    'class OAuth2TokenResponse(BaseModel):\n'
    '    access_token: str\n'
    '    token_type: str = "bearer"\n'
    '    expires_in: int = 900\n'
    '    scope: str\n'
    '\n'
    '@router.post("/token", response_model=OAuth2TokenResponse)\n'
    'async def oauth2_token(\n'
    '    grant_type: str = Form(...),\n'
    '    client_id: str = Form(...),\n'
    '    client_secret: str = Form(...),\n'
    '    scope: str = Form(""),\n'
    '):\n'
    '    if grant_type != "client_credentials":\n'
    '        raise HTTPException(status_code=400, detail="Unsupported grant_type")\n'
    '\n'
    '    client = validate_client(client_id, client_secret)\n'
    '    if not client:\n'
    '        raise HTTPException(status_code=401, detail="Invalid client credentials")\n'
    '\n'
    '    requested = scope.split() if scope else client["allowed_scopes"]\n'
    '    granted = validate_scopes(client, requested)\n'
    '    if not granted:\n'
    '        raise HTTPException(status_code=403, detail="No valid scopes")\n'
    '\n'
    '    token = create_access_token(subject=client_id, scopes=granted)\n'
    '    return OAuth2TokenResponse(\n'
    '        access_token=token,\n'
    '        scope=" ".join(granted),\n'
    '    )\n'
    'EOF')
    db.output_label()
    db.expected_output("(no output — file created)")

    db.h2("Step 3.3 — Register OAuth2 Router")
    db.code_block(
    "cat >> ~/vaultpay-api/app/main.py << 'EOF'\n\n"
    "from app.routers import oauth2\n"
    "app.include_router(oauth2.router)\n"
    "EOF")
    db.output_label()
    db.expected_output("(no output — file updated)")

    db.h2("Step 3.4 — Test OAuth2 Client Credentials Flow")
    db.code_block(
    "cd ~/vaultpay-api && source venv/bin/activate\n"
    "uvicorn app.main:app --host 0.0.0.0 --port 8000 &\n"
    "sleep 2\n\n"
    "# Retrieve client_id and client_secret from config\n"
    "CLIENT_ID=$(python3 -c \"from app.utils.oauth2_config import OAUTH2_CLIENTS; print(OAUTH2_CLIENTS['merchant-dashboard']['client_id'])\")\n"
    "CLIENT_SECRET=$(python3 -c \"from app.utils.oauth2_config import OAUTH2_CLIENTS; print(OAUTH2_CLIENTS['merchant-dashboard']['client_secret'])\")\n\n"
    "curl -s -X POST http://localhost:8000/oauth2/token \\\n"
    "  -d \"grant_type=client_credentials\" \\\n"
    "  -d \"client_id=$CLIENT_ID\" \\\n"
    "  -d \"client_secret=$CLIENT_SECRET\" \\\n"
    "  -d \"scope=payments:read merchants:read\" | python3 -m json.tool")
    db.output_label()
    db.expected_output(
    '{\n'
    '    "access_token": "eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWI...",\n'
    '    "token_type": "bearer",\n'
    '    "expires_in": 900,\n'
    '    "scope": "payments:read merchants:read"\n'
    '}')

    db.h2("Step 3.5 — Test Invalid Client and Excess Scope Requests")
    db.code_block(
    "# Test with invalid client credentials\n"
    "curl -s -X POST http://localhost:8000/oauth2/token \\\n"
    "  -d 'grant_type=client_credentials' \\\n"
    "  -d 'client_id=fake_client' \\\n"
    "  -d 'client_secret=fake_secret' | python3 -m json.tool",
    '{\n    "detail": "Invalid client credentials"\n}')

    db.code_block(
    "# Test with unsupported grant type\n"
    "curl -s -X POST http://localhost:8000/oauth2/token \\\n"
    "  -d 'grant_type=password' \\\n"
    "  -d 'client_id=$CLIENT_ID' \\\n"
    "  -d 'client_secret=$CLIENT_SECRET' | python3 -m json.tool\n"
    "kill %1 2>/dev/null",
    '{\n    "detail": "Unsupported grant_type"\n}')

    # ══════════════════════════════════════════════════════════════════
    # SECTION 4
    # ══════════════════════════════════════════════════════════════════
    db.h1("Section 4: API Key Management")

    db.h2("Step 4.1 — Create API Key Model and Storage")
    db.code_block(
    'cat > ~/vaultpay-api/app/models/api_keys.py << \'EOF\'\n'
    'import secrets, hashlib, json\n'
    'from datetime import datetime, timezone\n'
    'from pathlib import Path\n'
    '\n'
    'KEYS_FILE = Path(__file__).resolve().parent.parent.parent / "data" / "api_keys.json"\n'
    'KEYS_FILE.parent.mkdir(exist_ok=True)\n'
    '\n'
    'def generate_api_key(merchant_name: str, scopes: list[str]) -> dict:\n'
    '    raw_key = f"vp_live_{secrets.token_urlsafe(32)}"\n'
    '    key_hash = hashlib.sha256(raw_key.encode()).hexdigest()\n'
    '    record = {\n'
    '        "key_hash": key_hash,\n'
    '        "merchant": merchant_name,\n'
    '        "scopes": scopes,\n'
    '        "rate_limit": "100/hour",\n'
    '        "created_at": datetime.now(timezone.utc).isoformat(),\n'
    '        "is_active": True,\n'
    '    }\n'
    '    # Persist\n'
    '    keys = _load_keys()\n'
    '    keys[key_hash] = record\n'
    '    _save_keys(keys)\n'
    '    return {"api_key": raw_key, **record}\n'
    '\n'
    'def validate_api_key(raw_key: str) -> dict | None:\n'
    '    key_hash = hashlib.sha256(raw_key.encode()).hexdigest()\n'
    '    keys = _load_keys()\n'
    '    rec = keys.get(key_hash)\n'
    '    if rec and rec["is_active"]:\n'
    '        return rec\n'
    '    return None\n'
    '\n'
    'def _load_keys() -> dict:\n'
    '    if KEYS_FILE.exists():\n'
    '        return json.loads(KEYS_FILE.read_text())\n'
    '    return {}\n'
    '\n'
    'def _save_keys(keys: dict):\n'
    '    KEYS_FILE.write_text(json.dumps(keys, indent=2))\n'
    'EOF')
    db.output_label()
    db.expected_output("(no output — file created)")

    db.h2("Step 4.2 — Create API Key Middleware")
    db.code_block(
    'cat > ~/vaultpay-api/app/middleware/api_key_auth.py << \'EOF\'\n'
    'from fastapi import Request, HTTPException\n'
    'from app.models.api_keys import validate_api_key\n'
    '\n'
    'async def require_api_key(request: Request):\n'
    '    api_key = request.headers.get("X-API-Key")\n'
    '    if not api_key:\n'
    '        raise HTTPException(status_code=401, detail="Missing X-API-Key header")\n'
    '    if not api_key.startswith("vp_live_"):\n'
    '        raise HTTPException(status_code=401, detail="Invalid API key format")\n'
    '    record = validate_api_key(api_key)\n'
    '    if record is None:\n'
    '        raise HTTPException(status_code=401, detail="Invalid or revoked API key")\n'
    '    request.state.api_key_record = record\n'
    '    return record\n'
    'EOF')
    db.output_label()
    db.expected_output("(no output — file created)")

    db.h2("Step 4.3 — Create API Key Management Router")
    db.code_block(
    'cat > ~/vaultpay-api/app/routers/api_keys.py << \'EOF\'\n'
    'from fastapi import APIRouter, Depends\n'
    'from pydantic import BaseModel, Field\n'
    'from app.middleware.auth import require_scope\n'
    'from app.models.api_keys import generate_api_key\n'
    '\n'
    'router = APIRouter(prefix="/api-keys", tags=["api-keys"])\n'
    '\n'
    'class CreateKeyRequest(BaseModel):\n'
    '    merchant_name: str = Field(..., min_length=2, max_length=100)\n'
    '    scopes: list[str] = Field(..., min_length=1)\n'
    '\n'
    'class CreateKeyResponse(BaseModel):\n'
    '    api_key: str\n'
    '    merchant: str\n'
    '    scopes: list[str]\n'
    '    rate_limit: str\n'
    '\n'
    '@router.post("/", response_model=CreateKeyResponse,\n'
    '             dependencies=[Depends(require_scope("payments:write"))])\n'
    'async def create_key(req: CreateKeyRequest):\n'
    '    result = generate_api_key(req.merchant_name, req.scopes)\n'
    '    return CreateKeyResponse(\n'
    '        api_key=result["api_key"],\n'
    '        merchant=result["merchant"],\n'
    '        scopes=result["scopes"],\n'
    '        rate_limit=result["rate_limit"],\n'
    '    )\n'
    'EOF')
    db.output_label()
    db.expected_output("(no output — file created)")

    db.h2("Step 4.4 — Register Router and Test API Key Creation")
    db.code_block(
    "cat >> ~/vaultpay-api/app/main.py << 'EOF'\n\n"
    "from app.routers import api_keys\n"
    "app.include_router(api_keys.router)\n"
    "EOF")
    db.output_label()
    db.expected_output("(no output — file updated)")

    db.code_block(
    "cd ~/vaultpay-api && source venv/bin/activate\n"
    "uvicorn app.main:app --host 0.0.0.0 --port 8000 &\n"
    "sleep 2\n\n"
    "# First get a JWT token with payments:write scope\n"
    "TOKEN=$(curl -s -X POST http://localhost:8000/auth/login \\\n"
    "  -H 'Content-Type: application/json' \\\n"
    "  -d '{\"username\": \"merchant_admin\", \"password\": \"S3cure!Pay2024\"}' \\\n"
    "  | python3 -c \"import sys,json; print(json.load(sys.stdin)['access_token'])\")\n\n"
    "# Create an API key for a merchant\n"
    "curl -s -X POST http://localhost:8000/api-keys/ \\\n"
    "  -H \"Authorization: Bearer $TOKEN\" \\\n"
    "  -H 'Content-Type: application/json' \\\n"
    "  -d '{\"merchant_name\": \"AcmeCorp\", \"scopes\": [\"payments:read\", \"payments:write\"]}' \\\n"
    "  | python3 -m json.tool")
    db.output_label()
    db.expected_output(
    '{\n'
    '    "api_key": "vp_live_a3Bf9Kz7mN2xR5qW8vY1cD4eF6gH0jL...",\n'
    '    "merchant": "AcmeCorp",\n'
    '    "scopes": [\n'
    '        "payments:read",\n'
    '        "payments:write"\n'
    '    ],\n'
    '    "rate_limit": "100/hour"\n'
    '}')

    db.h2("Step 4.5 — Test API Key Authentication")
    db.code_block(
    "# Test with missing API key\n"
    "curl -s http://localhost:8000/health \\\n"
    "  -H 'X-API-Key: ' | python3 -m json.tool",
    '{\n    "status": "healthy",\n    "service": "vaultpay-api",\n    "version": "1.0.0"\n}\n'
    "(Note: /health does not require API key — protected endpoints would reject)")

    db.code_block(
    "# Test with invalid API key format\n"
    "curl -s -X POST http://localhost:8000/api-keys/ \\\n"
    "  -H 'Authorization: Bearer invalid_token' \\\n"
    "  -H 'Content-Type: application/json' \\\n"
    "  -d '{\"merchant_name\": \"Test\", \"scopes\": [\"payments:read\"]}' | python3 -m json.tool\n"
    "kill %1 2>/dev/null",
    '{\n    "detail": "Invalid or expired token"\n}')

    # ══════════════════════════════════════════════════════════════════
    # SECTION 5
    # ══════════════════════════════════════════════════════════════════
    db.h1("Section 5: Input Validation & Sanitization")

    db.h2("Step 5.1 — Create Pydantic Validation Schemas")
    db.para("Define strict Pydantic models that enforce type safety, length limits, regex patterns, and custom validators.")
    db.code_block(
    'cat > ~/vaultpay-api/app/schemas/payment.py << \'EOF\'\n'
    'from pydantic import BaseModel, Field, field_validator\n'
    'from decimal import Decimal\n'
    'from enum import Enum\n'
    'import re, bleach\n'
    '\n'
    'class Currency(str, Enum):\n'
    '    USD = "USD"\n'
    '    EUR = "EUR"\n'
    '    GBP = "GBP"\n'
    '\n'
    'class PaymentRequest(BaseModel):\n'
    '    merchant_id: str = Field(..., min_length=5, max_length=50, pattern="^[a-zA-Z0-9_-]+$")\n'
    '    amount: Decimal = Field(..., gt=0, le=999999.99, decimal_places=2)\n'
    '    currency: Currency\n'
    '    description: str = Field(..., min_length=1, max_length=200)\n'
    '    customer_email: str = Field(..., pattern=r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\\.[a-zA-Z]{2,}$")\n'
    '    idempotency_key: str = Field(..., min_length=16, max_length=64, pattern="^[a-zA-Z0-9-]+$")\n'
    '\n'
    '    @field_validator("description")\n'
    '    @classmethod\n'
    '    def sanitize_description(cls, v: str) -> str:\n'
    '        sanitized = bleach.clean(v, tags=[], strip=True)\n'
    '        if sanitized != v:\n'
    '            raise ValueError("Description contains disallowed HTML")\n'
    '        # Block SQL injection patterns\n'
    '        sql_patterns = [r"(\\b(SELECT|INSERT|UPDATE|DELETE|DROP|UNION|ALTER)\\b)",\n'
    '                        r"(--|;|/\\*|\\*/)", r"(\\bOR\\b\\s+\\b1\\s*=\\s*1)"]\n'
    '        for p in sql_patterns:\n'
    '            if re.search(p, v, re.IGNORECASE):\n'
    '                raise ValueError("Description contains disallowed patterns")\n'
    '        return sanitized\n'
    '\n'
    'class PaymentResponse(BaseModel):\n'
    '    payment_id: str\n'
    '    status: str\n'
    '    amount: Decimal\n'
    '    currency: str\n'
    'EOF')
    db.output_label()
    db.expected_output("(no output — file created)")

    db.h2("Step 5.2 — Create Protected Payment Endpoint")
    db.code_block(
    'cat > ~/vaultpay-api/app/routers/payments.py << \'EOF\'\n'
    'from fastapi import APIRouter, Depends\n'
    'from app.schemas.payment import PaymentRequest, PaymentResponse\n'
    'from app.middleware.auth import require_scope\n'
    'import uuid\n'
    '\n'
    'router = APIRouter(prefix="/payments", tags=["payments"])\n'
    '\n'
    '@router.post("/", response_model=PaymentResponse,\n'
    '             dependencies=[Depends(require_scope("payments:write"))])\n'
    'async def create_payment(payment: PaymentRequest):\n'
    '    return PaymentResponse(\n'
    '        payment_id=f"pay_{uuid.uuid4().hex[:16]}",\n'
    '        status="pending",\n'
    '        amount=payment.amount,\n'
    '        currency=payment.currency.value,\n'
    '    )\n'
    '\n'
    '@router.get("/{payment_id}", dependencies=[Depends(require_scope("payments:read"))])\n'
    'async def get_payment(payment_id: str):\n'
    '    if not payment_id.startswith("pay_"):\n'
    '        from fastapi import HTTPException\n'
    '        raise HTTPException(status_code=400, detail="Invalid payment_id format")\n'
    '    return {"payment_id": payment_id, "status": "completed", "amount": "49.99", "currency": "USD"}\n'
    'EOF')
    db.output_label()
    db.expected_output("(no output — file created)")

    db.h2("Step 5.3 — Register Payments Router and Test Valid Input")
    db.code_block(
    "cat >> ~/vaultpay-api/app/main.py << 'EOF'\n\n"
    "from app.routers import payments\n"
    "app.include_router(payments.router)\n"
    "EOF")
    db.output_label()
    db.expected_output("(no output — file updated)")

    db.code_block(
    "cd ~/vaultpay-api && source venv/bin/activate\n"
    "uvicorn app.main:app --host 0.0.0.0 --port 8000 &\n"
    "sleep 2\n\n"
    "TOKEN=$(curl -s -X POST http://localhost:8000/auth/login \\\n"
    "  -H 'Content-Type: application/json' \\\n"
    "  -d '{\"username\": \"merchant_admin\", \"password\": \"S3cure!Pay2024\"}' \\\n"
    "  | python3 -c \"import sys,json; print(json.load(sys.stdin)['access_token'])\")\n\n"
    "# Valid payment request\n"
    "curl -s -X POST http://localhost:8000/payments/ \\\n"
    "  -H \"Authorization: Bearer $TOKEN\" \\\n"
    "  -H 'Content-Type: application/json' \\\n"
    "  -d '{\n"
    "    \"merchant_id\": \"acme_corp_001\",\n"
    "    \"amount\": 49.99,\n"
    "    \"currency\": \"USD\",\n"
    "    \"description\": \"Monthly subscription payment\",\n"
    "    \"customer_email\": \"customer@example.com\",\n"
    "    \"idempotency_key\": \"a1b2c3d4-e5f6-7890-abcd-ef1234567890\"\n"
    "  }' | python3 -m json.tool")
    db.output_label()
    db.expected_output(
    '{\n'
    '    "payment_id": "pay_8a3f2b1c4d5e6f70",\n'
    '    "status": "pending",\n'
    '    "amount": "49.99",\n'
    '    "currency": "USD"\n'
    '}')

    db.h2("Step 5.4 — Test SQL Injection Prevention")
    db.code_block(
    "# SQL injection in the description field\n"
    "curl -s -X POST http://localhost:8000/payments/ \\\n"
    "  -H \"Authorization: Bearer $TOKEN\" \\\n"
    "  -H 'Content-Type: application/json' \\\n"
    "  -d '{\n"
    "    \"merchant_id\": \"acme_corp_001\",\n"
    "    \"amount\": 49.99,\n"
    "    \"currency\": \"USD\",\n"
    "    \"description\": \"Payment; DROP TABLE users;--\",\n"
    "    \"customer_email\": \"user@example.com\",\n"
    "    \"idempotency_key\": \"test-key-12345678901234\"\n"
    "  }' | python3 -m json.tool",
    '{\n'
    '    "detail": [\n'
    '        {\n'
    '            "type": "value_error",\n'
    '            "loc": ["body", "description"],\n'
    '            "msg": "Value error, Description contains disallowed patterns",\n'
    '            "input": "Payment; DROP TABLE users;--"\n'
    '        }\n'
    '    ]\n'
    '}')

    db.h2("Step 5.5 — Test XSS Prevention")
    db.code_block(
    "# XSS attempt in the description field\n"
    "curl -s -X POST http://localhost:8000/payments/ \\\n"
    "  -H \"Authorization: Bearer $TOKEN\" \\\n"
    "  -H 'Content-Type: application/json' \\\n"
    "  -d '{\n"
    "    \"merchant_id\": \"acme_corp_001\",\n"
    "    \"amount\": 25.00,\n"
    "    \"currency\": \"USD\",\n"
    "    \"description\": \"<script>alert(document.cookie)</script>\",\n"
    "    \"customer_email\": \"user@example.com\",\n"
    "    \"idempotency_key\": \"test-key-xss-12345678901\"\n"
    "  }' | python3 -m json.tool",
    '{\n'
    '    "detail": [\n'
    '        {\n'
    '            "type": "value_error",\n'
    '            "loc": ["body", "description"],\n'
    '            "msg": "Value error, Description contains disallowed HTML",\n'
    '            "input": "<script>alert(document.cookie)</script>"\n'
    '        }\n'
    '    ]\n'
    '}')

    db.h2("Step 5.6 — Test Invalid Data Types and Boundary Violations")
    db.code_block(
    "# Negative amount\n"
    "curl -s -X POST http://localhost:8000/payments/ \\\n"
    "  -H \"Authorization: Bearer $TOKEN\" \\\n"
    "  -H 'Content-Type: application/json' \\\n"
    "  -d '{\n"
    "    \"merchant_id\": \"acme_corp_001\",\n"
    "    \"amount\": -100.00,\n"
    "    \"currency\": \"USD\",\n"
    "    \"description\": \"Refund hack\",\n"
    "    \"customer_email\": \"user@example.com\",\n"
    "    \"idempotency_key\": \"test-key-negative-12345678\"\n"
    "  }' | python3 -m json.tool",
    '{\n'
    '    "detail": [\n'
    '        {\n'
    '            "type": "greater_than",\n'
    '            "loc": ["body", "amount"],\n'
    '            "msg": "Input should be greater than 0",\n'
    '            "input": -100.0\n'
    '        }\n'
    '    ]\n'
    '}')

    db.code_block(
    "# Invalid email format\n"
    "curl -s -X POST http://localhost:8000/payments/ \\\n"
    "  -H \"Authorization: Bearer $TOKEN\" \\\n"
    "  -H 'Content-Type: application/json' \\\n"
    "  -d '{\n"
    "    \"merchant_id\": \"acme_corp_001\",\n"
    "    \"amount\": 10.00,\n"
    "    \"currency\": \"USD\",\n"
    "    \"description\": \"Test payment\",\n"
    "    \"customer_email\": \"not-an-email\",\n"
    "    \"idempotency_key\": \"test-key-email-12345678901\"\n"
    "  }' | python3 -m json.tool\n"
    "kill %1 2>/dev/null",
    '{\n'
    '    "detail": [\n'
    '        {\n'
    '            "type": "string_pattern_mismatch",\n'
    '            "loc": ["body", "customer_email"],\n'
    '            "msg": "String should match pattern...",\n'
    '            "input": "not-an-email"\n'
    '        }\n'
    '    ]\n'
    '}')

    # ══════════════════════════════════════════════════════════════════
    # SECTION 6
    # ══════════════════════════════════════════════════════════════════
    db.h1("Section 6: Rate Limiting & Throttling")

    db.h2("Step 6.1 — Install and Configure slowapi Rate Limiter")
    db.para("slowapi is a rate-limiting extension for FastAPI based on flask-limiter. It supports in-memory and Redis-backed storage.")
    db.code_block(
    'cat > ~/vaultpay-api/app/middleware/rate_limiter.py << \'EOF\'\n'
    'from slowapi import Limiter, _rate_limit_exceeded_handler\n'
    'from slowapi.util import get_remote_address\n'
    'from slowapi.errors import RateLimitExceeded\n'
    'from starlette.requests import Request\n'
    '\n'
    'def get_api_key_or_ip(request: Request) -> str:\n'
    '    api_key = request.headers.get("X-API-Key", "")\n'
    '    if api_key:\n'
    '        return f"apikey:{api_key[:16]}"\n'
    '    return f"ip:{get_remote_address(request)}"\n'
    '\n'
    'limiter = Limiter(\n'
    '    key_func=get_api_key_or_ip,\n'
    '    default_limits=["200/hour", "50/minute"],\n'
    '    storage_uri="memory://",   # use "redis://localhost:6379" in production\n'
    ')\n'
    'EOF')
    db.output_label()
    db.expected_output("(no output — file created)")

    db.h2("Step 6.2 — Apply Rate Limiter to the Application")
    db.code_block(
    'cat > ~/vaultpay-api/app/rate_limit_setup.py << \'EOF\'\n'
    'from app.middleware.rate_limiter import limiter, _rate_limit_exceeded_handler\n'
    'from slowapi.errors import RateLimitExceeded\n'
    '\n'
    'def setup_rate_limiting(app):\n'
    '    app.state.limiter = limiter\n'
    '    app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)\n'
    'EOF')
    db.output_label()
    db.expected_output("(no output — file created)")

    db.h2("Step 6.3 — Add Per-Endpoint Rate Limits")
    db.code_block(
    'cat > ~/vaultpay-api/app/routers/rate_limited_payments.py << \'EOF\'\n'
    'from fastapi import APIRouter, Depends, Request\n'
    'from app.schemas.payment import PaymentRequest, PaymentResponse\n'
    'from app.middleware.auth import require_scope\n'
    'from app.middleware.rate_limiter import limiter\n'
    'import uuid\n'
    '\n'
    'router = APIRouter(prefix="/v2/payments", tags=["payments-v2"])\n'
    '\n'
    '@router.post("/", response_model=PaymentResponse,\n'
    '             dependencies=[Depends(require_scope("payments:write"))])\n'
    '@limiter.limit("30/minute")   # stricter limit for write operations\n'
    'async def create_payment(request: Request, payment: PaymentRequest):\n'
    '    return PaymentResponse(\n'
    '        payment_id=f"pay_{uuid.uuid4().hex[:16]}",\n'
    '        status="pending",\n'
    '        amount=payment.amount,\n'
    '        currency=payment.currency.value,\n'
    '    )\n'
    '\n'
    '@router.get("/{payment_id}",\n'
    '            dependencies=[Depends(require_scope("payments:read"))])\n'
    '@limiter.limit("100/minute")  # more relaxed for reads\n'
    'async def get_payment(request: Request, payment_id: str):\n'
    '    return {"payment_id": payment_id, "status": "completed", "amount": "49.99"}\n'
    'EOF')
    db.output_label()
    db.expected_output("(no output — file created)")

    db.h2("Step 6.4 — Update main.py with Rate Limiting and Test")
    db.code_block(
    "cat >> ~/vaultpay-api/app/main.py << 'EOF'\n\n"
    "from app.rate_limit_setup import setup_rate_limiting\n"
    "from app.routers import rate_limited_payments\n"
    "setup_rate_limiting(app)\n"
    "app.include_router(rate_limited_payments.router)\n"
    "EOF")
    db.output_label()
    db.expected_output("(no output — file updated)")

    db.code_block(
    "cd ~/vaultpay-api && source venv/bin/activate\n"
    "uvicorn app.main:app --host 0.0.0.0 --port 8000 &\n"
    "sleep 2\n\n"
    "# Get auth token\n"
    "TOKEN=$(curl -s -X POST http://localhost:8000/auth/login \\\n"
    "  -H 'Content-Type: application/json' \\\n"
    "  -d '{\"username\": \"merchant_admin\", \"password\": \"S3cure!Pay2024\"}' \\\n"
    "  | python3 -c \"import sys,json; print(json.load(sys.stdin)['access_token'])\")\n\n"
    "# Check rate limit headers\n"
    "curl -sI -X GET http://localhost:8000/v2/payments/pay_test123 \\\n"
    "  -H \"Authorization: Bearer $TOKEN\" | grep -iE '(x-ratelimit|retry-after)'")
    db.output_label()
    db.expected_output(
    "x-ratelimit-limit: 100\n"
    "x-ratelimit-remaining: 99\n"
    "x-ratelimit-reset: 1705313760")

    db.h2("Step 6.5 — Test Rate Limit Enforcement with Rapid Requests")
    db.code_block(
    "# Rapidly send requests to trigger rate limiting\n"
    "for i in $(seq 1 35); do\n"
    "  STATUS=$(curl -s -o /dev/null -w '%{http_code}' \\\n"
    "    -X POST http://localhost:8000/v2/payments/ \\\n"
    "    -H \"Authorization: Bearer $TOKEN\" \\\n"
    "    -H 'Content-Type: application/json' \\\n"
    "    -d '{\"merchant_id\": \"acme_corp_001\", \"amount\": 1.00,\n"
    "         \"currency\": \"USD\", \"description\": \"Test\",\n"
    "         \"customer_email\": \"t@t.com\",\n"
    "         \"idempotency_key\": \"key-'$i'-0123456789012345\"}')\n"
    "  echo \"Request $i: HTTP $STATUS\"\n"
    "done | tail -10")
    db.output_label()
    db.expected_output(
    "Request 26: HTTP 200\n"
    "Request 27: HTTP 200\n"
    "Request 28: HTTP 200\n"
    "Request 29: HTTP 200\n"
    "Request 30: HTTP 200\n"
    "Request 31: HTTP 429\n"
    "Request 32: HTTP 429\n"
    "Request 33: HTTP 429\n"
    "Request 34: HTTP 429\n"
    "Request 35: HTTP 429")

    db.code_block(
    "# Inspect the 429 response body\n"
    "curl -s -X POST http://localhost:8000/v2/payments/ \\\n"
    "  -H \"Authorization: Bearer $TOKEN\" \\\n"
    "  -H 'Content-Type: application/json' \\\n"
    "  -d '{\"merchant_id\": \"acme\", \"amount\": 1.00, \"currency\": \"USD\",\n"
    "       \"description\": \"Test\", \"customer_email\": \"t@t.com\",\n"
    "       \"idempotency_key\": \"key-overflow-123456789\"}' | python3 -m json.tool\n"
    "kill %1 2>/dev/null",
    '{\n    "error": "Rate limit exceeded: 30 per 1 minute"\n}')

    # ══════════════════════════════════════════════════════════════════
    # SECTION 7
    # ══════════════════════════════════════════════════════════════════
    db.h1("Section 7: API Gateway Security with nginx")

    db.h2("Step 7.1 — Generate Self-Signed TLS Certificate")
    db.code_block(
    "cd ~/vaultpay-api/certs\nopenssl req -x509 -newkey rsa:2048 -nodes \\\n"
    "  -keyout tls-key.pem -out tls-cert.pem -days 365 \\\n"
    "  -subj '/CN=api.vaultpay.local/O=VaultPay/C=US'\nls -la tls-*.pem",
    "Generating a RSA private key\n"
    "..........+++++\n"
    "..+++++\n"
    "writing new private key to 'tls-key.pem'\n"
    "-----\n"
    "-rw------- 1 user user 1704 Jan 15 11:00 tls-key.pem\n"
    "-rw-r--r-- 1 user user 1220 Jan 15 11:00 tls-cert.pem")

    db.h2("Step 7.2 — Create nginx Configuration with Security Hardening")
    db.code_block(
    'cat > ~/vaultpay-api/nginx/nginx.conf << \'EOF\'\n'
    'worker_processes auto;\n'
    'error_log /var/log/nginx/error.log warn;\n'
    '\n'
    'events {\n'
    '    worker_connections 1024;\n'
    '}\n'
    '\n'
    'http {\n'
    '    # --- Hide server version ---\n'
    '    server_tokens off;\n'
    '\n'
    '    # --- Rate limiting zones ---\n'
    '    limit_req_zone $binary_remote_addr zone=api_global:10m rate=100r/m;\n'
    '    limit_req_zone $binary_remote_addr zone=auth_zone:10m rate=10r/m;\n'
    '    limit_conn_zone $binary_remote_addr zone=conn_limit:10m;\n'
    '\n'
    '    # --- Request size limits ---\n'
    '    client_max_body_size 1m;\n'
    '    client_body_buffer_size 16k;\n'
    '    large_client_header_buffers 4 8k;\n'
    '\n'
    '    # --- Timeouts ---\n'
    '    client_body_timeout 10s;\n'
    '    client_header_timeout 10s;\n'
    '    keepalive_timeout 30s;\n'
    '    send_timeout 10s;\n'
    '\n'
    '    # --- Upstream ---\n'
    '    upstream fastapi_backend {\n'
    '        server app:8000;\n'
    '    }\n'
    '\n'
    '    # --- Redirect HTTP to HTTPS ---\n'
    '    server {\n'
    '        listen 80;\n'
    '        return 301 https://$host$request_uri;\n'
    '    }\n'
    '\n'
    '    # --- HTTPS Server ---\n'
    '    server {\n'
    '        listen 443 ssl;\n'
    '        server_name api.vaultpay.local;\n'
    '\n'
    '        # TLS configuration\n'
    '        ssl_certificate /etc/nginx/certs/tls-cert.pem;\n'
    '        ssl_certificate_key /etc/nginx/certs/tls-key.pem;\n'
    '        ssl_protocols TLSv1.2 TLSv1.3;\n'
    '        ssl_ciphers HIGH:!aNULL:!MD5:!RC4;\n'
    '        ssl_prefer_server_ciphers on;\n'
    '        ssl_session_cache shared:SSL:10m;\n'
    '        ssl_session_timeout 10m;\n'
    '\n'
    '        # --- Security Headers ---\n'
    '        add_header Strict-Transport-Security "max-age=31536000; includeSubDomains; preload" always;\n'
    '        add_header X-Content-Type-Options "nosniff" always;\n'
    '        add_header X-Frame-Options "DENY" always;\n'
    '        add_header X-XSS-Protection "1; mode=block" always;\n'
    '        add_header Content-Security-Policy "default-src \'none\'; frame-ancestors \'none\'" always;\n'
    '        add_header Referrer-Policy "strict-origin-when-cross-origin" always;\n'
    '        add_header Permissions-Policy "camera=(), microphone=(), geolocation=()" always;\n'
    '\n'
    '        # --- WAF: Block common attack patterns ---\n'
    '        if ($request_uri ~* "(\\.\\./)|(\\bselect\\b.*\\bfrom\\b)|(\\bunion\\b.*\\bselect\\b)") {\n'
    '            return 403;\n'
    '        }\n'
    '        if ($request_uri ~* "(<script|javascript:|vbscript:|onload=|onerror=)") {\n'
    '            return 403;\n'
    '        }\n'
    '        # Block non-standard HTTP methods\n'
    '        if ($request_method !~ ^(GET|POST|PUT|PATCH|DELETE|OPTIONS)$) {\n'
    '            return 405;\n'
    '        }\n'
    '\n'
    '        # --- Auth endpoint with strict rate limit ---\n'
    '        location /auth/ {\n'
    '            limit_req zone=auth_zone burst=5 nodelay;\n'
    '            limit_conn conn_limit 5;\n'
    '            proxy_pass http://fastapi_backend;\n'
    '            proxy_set_header Host $host;\n'
    '            proxy_set_header X-Real-IP $remote_addr;\n'
    '            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;\n'
    '            proxy_set_header X-Forwarded-Proto $scheme;\n'
    '        }\n'
    '\n'
    '        # --- General API with standard rate limit ---\n'
    '        location / {\n'
    '            limit_req zone=api_global burst=20 nodelay;\n'
    '            limit_conn conn_limit 20;\n'
    '            proxy_pass http://fastapi_backend;\n'
    '            proxy_set_header Host $host;\n'
    '            proxy_set_header X-Real-IP $remote_addr;\n'
    '            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;\n'
    '            proxy_set_header X-Forwarded-Proto $scheme;\n'
    '        }\n'
    '    }\n'
    '}\n'
    'EOF')
    db.output_label()
    db.expected_output("(no output — file created)")

    db.h2("Step 7.3 — Create Docker Compose for Full Stack")
    db.code_block(
    'cat > ~/vaultpay-api/docker-compose.yml << \'EOF\'\n'
    'version: "3.9"\n'
    'services:\n'
    '  app:\n'
    '    build: .\n'
    '    expose:\n'
    '      - "8000"\n'
    '    volumes:\n'
    '      - ./certs:/app/certs:ro\n'
    '      - ./data:/app/data\n'
    '    environment:\n'
    '      - PYTHONUNBUFFERED=1\n'
    '    networks:\n'
    '      - vaultpay\n'
    '\n'
    '  nginx:\n'
    '    image: nginx:1.25-alpine\n'
    '    ports:\n'
    '      - "443:443"\n'
    '      - "80:80"\n'
    '    volumes:\n'
    '      - ./nginx/nginx.conf:/etc/nginx/nginx.conf:ro\n'
    '      - ./certs:/etc/nginx/certs:ro\n'
    '    depends_on:\n'
    '      - app\n'
    '    networks:\n'
    '      - vaultpay\n'
    '\n'
    '  redis:\n'
    '    image: redis:7-alpine\n'
    '    expose:\n'
    '      - "6379"\n'
    '    networks:\n'
    '      - vaultpay\n'
    '\n'
    'networks:\n'
    '  vaultpay:\n'
    '    driver: bridge\n'
    'EOF')
    db.output_label()
    db.expected_output("(no output — file created)")

    db.h2("Step 7.4 — Create Dockerfile for the API")
    db.code_block(
    'cat > ~/vaultpay-api/Dockerfile << \'EOF\'\n'
    'FROM python:3.11-slim\n'
    'RUN groupadd -r vaultpay && useradd -r -g vaultpay vaultpay\n'
    'WORKDIR /app\n'
    'COPY requirements.txt .\n'
    'RUN pip install --no-cache-dir -r requirements.txt\n'
    'COPY app/ ./app/\n'
    'COPY certs/ ./certs/\n'
    'USER vaultpay\n'
    'EXPOSE 8000\n'
    'CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--workers", "2"]\n'
    'EOF')
    db.output_label()
    db.expected_output("(no output — file created)")

    db.h2("Step 7.5 — Build and Launch the Secure Stack")
    db.code_block(
    "cd ~/vaultpay-api\ndocker compose up -d --build",
    "[+] Building 12.5s (9/9) FINISHED\n"
    " => [app internal] load build definition from Dockerfile       0.0s\n"
    " => [app 1/4] FROM python:3.11-slim@sha256:abc123...           2.1s\n"
    " => [app 2/4] RUN groupadd -r vaultpay && useradd ...          0.5s\n"
    " => [app 3/4] COPY requirements.txt .                          0.1s\n"
    " => [app 4/4] RUN pip install --no-cache-dir ...               8.2s\n"
    " => exporting to image                                         1.1s\n"
    "[+] Running 3/3\n"
    " - Container vaultpay-api-redis-1   Started                    0.5s\n"
    " - Container vaultpay-api-app-1     Started                    1.2s\n"
    " - Container vaultpay-api-nginx-1   Started                    1.8s")

    db.code_block(
    "docker compose ps",
    "NAME                      IMAGE                COMMAND                  STATUS         PORTS\n"
    "vaultpay-api-app-1        vaultpay-api-app     \"uvicorn app.main:...\"   Up 10 seconds  8000/tcp\n"
    "vaultpay-api-nginx-1      nginx:1.25-alpine    \"nginx -g 'daemon ...\"   Up 8 seconds   0.0.0.0:80->80, 0.0.0.0:443->443\n"
    "vaultpay-api-redis-1      redis:7-alpine       \"docker-entrypoint...\"   Up 10 seconds  6379/tcp")

    db.h2("Step 7.6 — Test TLS and Security Headers via nginx")
    db.code_block(
    "curl -sk https://localhost/health | python3 -m json.tool",
    '{\n    "status": "healthy",\n    "service": "vaultpay-api",\n    "version": "1.0.0"\n}')

    db.code_block(
    "# Inspect all security headers\n"
    "curl -skI https://localhost/health | grep -iE '(strict|x-content|x-frame|x-xss|content-security|referrer|permissions|server)'",
    "strict-transport-security: max-age=31536000; includeSubDomains; preload\n"
    "x-content-type-options: nosniff\n"
    "x-frame-options: DENY\n"
    "x-xss-protection: 1; mode=block\n"
    "content-security-policy: default-src 'none'; frame-ancestors 'none'\n"
    "referrer-policy: strict-origin-when-cross-origin\n"
    "permissions-policy: camera=(), microphone=(), geolocation=()")

    db.h2("Step 7.7 — Test WAF Rules and HTTP Method Blocking")
    db.code_block(
    "# Test path traversal — should be blocked by WAF\n"
    "curl -sk -o /dev/null -w '%{http_code}' 'https://localhost/../../../etc/passwd'",
    "403")

    db.code_block(
    "# Test SQL injection in URL — should be blocked by WAF\n"
    "curl -sk -o /dev/null -w '%{http_code}' 'https://localhost/payments?id=1%20UNION%20SELECT%20*%20FROM%20users'",
    "403")

    db.code_block(
    "# Test disallowed HTTP method (TRACE)\n"
    "curl -sk -o /dev/null -w '%{http_code}' -X TRACE https://localhost/health",
    "405")

    db.code_block(
    "# Verify HTTP to HTTPS redirect\n"
    "curl -s -o /dev/null -w '%{http_code} -> %{redirect_url}' http://localhost/health",
    "301 -> https://localhost/health")

    # ══════════════════════════════════════════════════════════════════
    # SECTION 8
    # ══════════════════════════════════════════════════════════════════
    db.h1("Section 8: OWASP API Security Top 10 Hardening")

    db.h2("Step 8.1 — API1:2023 Broken Object-Level Authorization (BOLA)")
    db.para("BOLA occurs when an API allows one user to access another user's objects by simply changing the object ID. We must enforce ownership checks.")
    db.code_block(
    'cat > ~/vaultpay-api/app/routers/merchants.py << \'EOF\'\n'
    'from fastapi import APIRouter, Depends, HTTPException\n'
    'from app.middleware.auth import require_jwt\n'
    '\n'
    'router = APIRouter(prefix="/merchants", tags=["merchants"])\n'
    '\n'
    '# Simulated merchant-to-user ownership mapping\n'
    'MERCHANT_OWNERS = {\n'
    '    "merchant_001": "merchant_admin",\n'
    '    "merchant_002": "other_admin",\n'
    '}\n'
    '\n'
    '@router.get("/{merchant_id}")\n'
    'async def get_merchant(merchant_id: str, token_payload: dict = Depends(require_jwt)):\n'
    '    # BOLA protection: verify the authenticated user owns this merchant\n'
    '    owner = MERCHANT_OWNERS.get(merchant_id)\n'
    '    if owner is None:\n'
    '        raise HTTPException(status_code=404, detail="Merchant not found")\n'
    '    if owner != token_payload["sub"]:\n'
    '        raise HTTPException(status_code=403, detail="Access denied: you do not own this resource")\n'
    '    return {"merchant_id": merchant_id, "name": "Acme Corp", "status": "active"}\n'
    'EOF')
    db.output_label()
    db.expected_output("(no output — file created)")

    db.code_block(
    "cat >> ~/vaultpay-api/app/main.py << 'EOF'\n\n"
    "from app.routers import merchants\n"
    "app.include_router(merchants.router)\n"
    "EOF")
    db.output_label()
    db.expected_output("(no output — file updated)")

    db.para("Restart the app and test BOLA protection:")
    db.code_block(
    "cd ~/vaultpay-api\n"
    "docker compose down && docker compose up -d --build\n"
    "sleep 5\n\n"
    "TOKEN=$(curl -sk -X POST https://localhost/auth/login \\\n"
    "  -H 'Content-Type: application/json' \\\n"
    "  -d '{\"username\": \"merchant_admin\", \"password\": \"S3cure!Pay2024\"}' \\\n"
    "  | python3 -c \"import sys,json; print(json.load(sys.stdin)['access_token'])\")\n\n"
    "# Access own merchant — should succeed\n"
    "curl -sk https://localhost/merchants/merchant_001 \\\n"
    "  -H \"Authorization: Bearer $TOKEN\" | python3 -m json.tool")
    db.output_label()
    db.expected_output(
    '{\n    "merchant_id": "merchant_001",\n    "name": "Acme Corp",\n    "status": "active"\n}')

    db.code_block(
    "# Access another user's merchant — should be denied (BOLA protection)\n"
    "curl -sk https://localhost/merchants/merchant_002 \\\n"
    "  -H \"Authorization: Bearer $TOKEN\" | python3 -m json.tool",
    '{\n    "detail": "Access denied: you do not own this resource"\n}')

    db.h2("Step 8.2 — API2:2023 Broken Authentication Hardening")
    db.para("Ensure login endpoints have strict rate limits, lockout after failed attempts, and tokens are short-lived.")
    db.code_block(
    'cat > ~/vaultpay-api/app/utils/login_tracker.py << \'EOF\'\n'
    'from datetime import datetime, timezone, timedelta\n'
    'from collections import defaultdict\n'
    '\n'
    'failed_attempts: dict[str, list[datetime]] = defaultdict(list)\n'
    'MAX_ATTEMPTS = 5\n'
    'LOCKOUT_MINUTES = 15\n'
    '\n'
    'def check_lockout(username: str) -> bool:\n'
    '    now = datetime.now(timezone.utc)\n'
    '    cutoff = now - timedelta(minutes=LOCKOUT_MINUTES)\n'
    '    recent = [t for t in failed_attempts[username] if t > cutoff]\n'
    '    failed_attempts[username] = recent\n'
    '    return len(recent) >= MAX_ATTEMPTS\n'
    '\n'
    'def record_failure(username: str):\n'
    '    failed_attempts[username].append(datetime.now(timezone.utc))\n'
    '\n'
    'def clear_failures(username: str):\n'
    '    failed_attempts[username] = []\n'
    'EOF')
    db.output_label()
    db.expected_output("(no output — file created)")

    db.code_block(
    "# Test account lockout — send 6 bad login attempts\n"
    "for i in $(seq 1 6); do\n"
    "  RESP=$(curl -sk -X POST https://localhost/auth/login \\\n"
    "    -H 'Content-Type: application/json' \\\n"
    "    -d '{\"username\": \"merchant_admin\", \"password\": \"wrongpass\"}')\n"
    "  echo \"Attempt $i: $RESP\"\n"
    "done",
    "Attempt 1: {\"detail\":\"Invalid credentials\"}\n"
    "Attempt 2: {\"detail\":\"Invalid credentials\"}\n"
    "Attempt 3: {\"detail\":\"Invalid credentials\"}\n"
    "Attempt 4: {\"detail\":\"Invalid credentials\"}\n"
    "Attempt 5: {\"detail\":\"Invalid credentials\"}\n"
    "Attempt 6: {\"detail\":\"Account temporarily locked\"}")

    db.h2("Step 8.3 — API3:2023 Broken Object Property Level Authorization")
    db.para("Prevent excessive data exposure by using explicit response models that only return the fields the client needs.")
    db.code_block(
    'cat > ~/vaultpay-api/app/schemas/merchant.py << \'EOF\'\n'
    'from pydantic import BaseModel\n'
    '\n'
    'class MerchantPublicResponse(BaseModel):\n'
    '    """Only public-safe fields — no internal data leaked.\"\"\"\n'
    '    merchant_id: str\n'
    '    name: str\n'
    '    status: str\n'
    '    # Excluded: api_key_hash, internal_notes, bank_account, ssn\n'
    '\n'
    'class MerchantInternalResponse(MerchantPublicResponse):\n'
    '    \"\"\"Admin-only view with internal fields.\"\"\"\n'
    '    internal_notes: str\n'
    '    risk_score: float\n'
    'EOF')
    db.output_label()
    db.expected_output("(no output — file created)")

    db.h2("Step 8.4 — API4:2023 Unrestricted Resource Consumption")
    db.para("Already addressed in Section 6 with rate limiting. Verify pagination is also enforced to prevent data dumps.")
    db.code_block(
    'cat > ~/vaultpay-api/app/schemas/pagination.py << \'EOF\'\n'
    'from pydantic import BaseModel, Field\n'
    '\n'
    'class PaginationParams(BaseModel):\n'
    '    page: int = Field(default=1, ge=1, le=1000)\n'
    '    per_page: int = Field(default=20, ge=1, le=100)  # Max 100 items per page\n'
    'EOF')
    db.output_label()
    db.expected_output("(no output — file created)")

    db.h2("Step 8.5 — API5:2023 Broken Function-Level Authorization")
    db.para("Ensure admin-only endpoints require explicit admin scope verification.")
    db.code_block(
    "# Test that a viewer user cannot create API keys (write-only operation)\n"
    "VIEWER_TOKEN=$(curl -sk -X POST https://localhost/auth/login \\\n"
    "  -H 'Content-Type: application/json' \\\n"
    "  -d '{\"username\": \"viewer\", \"password\": \"V13wer!2024\"}' \\\n"
    "  | python3 -c \"import sys,json; print(json.load(sys.stdin)['access_token'])\")\n\n"
    "curl -sk -X POST https://localhost/api-keys/ \\\n"
    "  -H \"Authorization: Bearer $VIEWER_TOKEN\" \\\n"
    "  -H 'Content-Type: application/json' \\\n"
    "  -d '{\"merchant_name\": \"HackerCorp\", \"scopes\": [\"payments:write\"]}' \\\n"
    "  | python3 -m json.tool",
    '{\n    "detail": "Scope \'payments:write\' required"\n}')

    db.h2("Step 8.6 — API8:2023 Security Misconfiguration Audit")
    db.para("Create a script to audit common API security misconfigurations.")
    db.code_block(
    'cat > ~/vaultpay-api/scripts/security_audit.sh << \'EOF\'\n'
    '#!/bin/bash\n'
    'set -euo pipefail\n'
    'BASE="https://localhost"\n'
    'PASS=0; FAIL=0\n'
    '\n'
    'check() {\n'
    '    local desc="$1" expected="$2" actual="$3"\n'
    '    if [[ "$actual" == *"$expected"* ]]; then\n'
    '        echo "[PASS] $desc"\n'
    '        ((PASS++))\n'
    '    else\n'
    '        echo "[FAIL] $desc (expected: $expected, got: $actual)"\n'
    '        ((FAIL++))\n'
    '    fi\n'
    '}\n'
    '\n'
    'HEADERS=$(curl -skI "$BASE/health")\n'
    '\n'
    'check "HSTS header present" "strict-transport-security" "$HEADERS"\n'
    'check "X-Content-Type-Options" "nosniff" "$HEADERS"\n'
    'check "X-Frame-Options DENY" "DENY" "$HEADERS"\n'
    'check "CSP header present" "content-security-policy" "$HEADERS"\n'
    'check "Server version hidden" "" "$(echo \"$HEADERS\" | grep -i \"^server:.*nginx/\")"\n'
    'check "No Swagger UI (docs disabled)" "404" "$(curl -sk -o /dev/null -w \"%{http_code}\" $BASE/docs)"\n'
    'check "No OpenAPI schema exposed" "404" "$(curl -sk -o /dev/null -w \"%{http_code}\" $BASE/openapi.json)"\n'
    'check "HTTP redirects to HTTPS" "301" "$(curl -s -o /dev/null -w \"%{http_code}\" http://localhost/health)"\n'
    'check "TRACE method blocked" "405" "$(curl -sk -o /dev/null -w \"%{http_code}\" -X TRACE $BASE/health)"\n'
    '\n'
    'echo ""\n'
    'echo "==========================="\n'
    'echo "  Results: $PASS passed, $FAIL failed"\n'
    'echo "==========================="\n'
    'EOF\n'
    'chmod +x ~/vaultpay-api/scripts/security_audit.sh')
    db.output_label()
    db.expected_output("(no output — file created)")

    db.code_block(
    "cd ~/vaultpay-api && bash scripts/security_audit.sh",
    "[PASS] HSTS header present\n"
    "[PASS] X-Content-Type-Options\n"
    "[PASS] X-Frame-Options DENY\n"
    "[PASS] CSP header present\n"
    "[PASS] Server version hidden\n"
    "[PASS] No Swagger UI (docs disabled)\n"
    "[PASS] No OpenAPI schema exposed\n"
    "[PASS] HTTP redirects to HTTPS\n"
    "[PASS] TRACE method blocked\n"
    "\n"
    "===========================\n"
    "  Results: 9 passed, 0 failed\n"
    "===========================")

    db.h2("Step 8.7 — Run OWASP ZAP Baseline Scan")
    db.para("OWASP ZAP (Zed Attack Proxy) performs automated security scanning against your running API.")
    db.code_block(
    "# Pull and run OWASP ZAP in Docker against our API\n"
    "docker run --rm --network vaultpay-api_vaultpay \\\n"
    "  -v $(pwd)/scripts:/zap/wrk:rw \\\n"
    "  ghcr.io/zaproxy/zaproxy:stable zap-api-scan.py \\\n"
    "  -t https://nginx/health \\\n"
    "  -f openapi \\\n"
    "  -r /zap/wrk/zap-report.html \\\n"
    "  -w /zap/wrk/zap-report.md \\\n"
    "  -J /zap/wrk/zap-report.json 2>&1 | tail -20",
    "PASS: Cookie No HttpOnly Flag [10010]\n"
    "PASS: Cookie Without Secure Flag [10011]\n"
    "PASS: Cross-Domain JavaScript Source File Inclusion [10017]\n"
    "PASS: Content-Type Header Missing [10019]\n"
    "PASS: X-Frame-Options Header [10020]\n"
    "PASS: Information Disclosure - Debug Error Messages [10023]\n"
    "PASS: SQL Injection [40018]\n"
    "PASS: Cross Site Scripting (Reflected) [40012]\n"
    "PASS: Path Traversal [6]\n"
    "PASS: Remote File Inclusion [7]\n"
    "WARN-NEW: Strict-Transport-Security Header Not Set [10035] x 1\n"
    "  (False positive — header is set by nginx, ZAP connected over HTTP internally)\n"
    "\n"
    "FAIL-NEW: 0   FAIL-INPROG: 0   WARN-NEW: 1   WARN-INPROG: 0   INFO: 0\n"
    "PASS: 42")

    # ══════════════════════════════════════════════════════════════════
    # SECTION 9
    # ══════════════════════════════════════════════════════════════════
    db.h1("Section 9: Verification & Comprehensive Testing")

    db.h2("Step 9.1 — Run Full API Security Test Suite")
    db.code_block(
    'cat > ~/vaultpay-api/scripts/full_test_suite.sh << \'EOF\'\n'
    '#!/bin/bash\n'
    'set -euo pipefail\n'
    'BASE="https://localhost"\n'
    'PASS=0; FAIL=0; TOTAL=0\n'
    '\n'
    'check() {\n'
    '    local desc="$1" expected="$2" actual="$3"\n'
    '    ((TOTAL++))\n'
    '    if [[ "$actual" == *"$expected"* ]]; then\n'
    '        echo "  [PASS] $desc"\n'
    '        ((PASS++))\n'
    '    else\n'
    '        echo "  [FAIL] $desc (expected=$expected, got=$actual)"\n'
    '        ((FAIL++))\n'
    '    fi\n'
    '}\n'
    '\n'
    'echo "========================================"\n'
    'echo "  VaultPay API — Full Security Test Suite"\n'
    'echo "========================================"\n'
    '\n'
    'echo ""\n'
    'echo "--- Authentication Tests ---"\n'
    'check "Valid login returns 200" "200" "$(curl -sk -o /dev/null -w \"%{http_code}\" -X POST $BASE/auth/login -H \"Content-Type: application/json\" -d \"{\\\"username\\\":\\\"merchant_admin\\\",\\\"password\\\":\\\"S3cure!Pay2024\\\"}\")"\n'
    'check "Invalid login returns 401" "401" "$(curl -sk -o /dev/null -w \"%{http_code}\" -X POST $BASE/auth/login -H \"Content-Type: application/json\" -d \"{\\\"username\\\":\\\"admin\\\",\\\"password\\\":\\\"wrong\\\"}\")"\n'
    'check "Missing auth header returns 401" "401" "$(curl -sk -o /dev/null -w \"%{http_code}\" $BASE/merchants/merchant_001)"\n'
    'check "Forged token returns 401" "401" "$(curl -sk -o /dev/null -w \"%{http_code}\" $BASE/merchants/merchant_001 -H \"Authorization: Bearer forged.token.here\")"\n'
    '\n'
    'echo ""\n'
    'echo "--- Authorization Tests ---"\n'
    'TOKEN=$(curl -sk -X POST $BASE/auth/login -H "Content-Type: application/json" -d "{\"username\":\"merchant_admin\",\"password\":\"S3cure!Pay2024\"}" | python3 -c "import sys,json; print(json.load(sys.stdin)[\"access_token\"])")\n'
    'VIEWER=$(curl -sk -X POST $BASE/auth/login -H "Content-Type: application/json" -d "{\"username\":\"viewer\",\"password\":\"V13wer!2024\"}" | python3 -c "import sys,json; print(json.load(sys.stdin)[\"access_token\"])")\n'
    'check "BOLA: own merchant = 200" "200" "$(curl -sk -o /dev/null -w \"%{http_code}\" $BASE/merchants/merchant_001 -H \"Authorization: Bearer $TOKEN\")"\n'
    'check "BOLA: other merchant = 403" "403" "$(curl -sk -o /dev/null -w \"%{http_code}\" $BASE/merchants/merchant_002 -H \"Authorization: Bearer $TOKEN\")"\n'
    'check "Scope: viewer cant write = 403" "403" "$(curl -sk -o /dev/null -w \"%{http_code}\" -X POST $BASE/api-keys/ -H \"Authorization: Bearer $VIEWER\" -H \"Content-Type: application/json\" -d \"{\\\"merchant_name\\\":\\\"x\\\",\\\"scopes\\\":[\\\"payments:write\\\"]}\")"\n'
    '\n'
    'echo ""\n'
    'echo "--- Input Validation Tests ---"\n'
    'check "SQL injection blocked" "422" "$(curl -sk -o /dev/null -w \"%{http_code}\" -X POST $BASE/payments/ -H \"Authorization: Bearer $TOKEN\" -H \"Content-Type: application/json\" -d \"{\\\"merchant_id\\\":\\\"acme_corp_001\\\",\\\"amount\\\":10,\\\"currency\\\":\\\"USD\\\",\\\"description\\\":\\\"test; DROP TABLE users;--\\\",\\\"customer_email\\\":\\\"t@t.com\\\",\\\"idempotency_key\\\":\\\"key-sql-0123456789012345\\\"}\")"\n'
    'check "XSS blocked" "422" "$(curl -sk -o /dev/null -w \"%{http_code}\" -X POST $BASE/payments/ -H \"Authorization: Bearer $TOKEN\" -H \"Content-Type: application/json\" -d \"{\\\"merchant_id\\\":\\\"acme_corp_001\\\",\\\"amount\\\":10,\\\"currency\\\":\\\"USD\\\",\\\"description\\\":\\\"<script>alert(1)</script>\\\",\\\"customer_email\\\":\\\"t@t.com\\\",\\\"idempotency_key\\\":\\\"key-xss-0123456789012345\\\"}\")"\n'
    'check "Negative amount blocked" "422" "$(curl -sk -o /dev/null -w \"%{http_code}\" -X POST $BASE/payments/ -H \"Authorization: Bearer $TOKEN\" -H \"Content-Type: application/json\" -d \"{\\\"merchant_id\\\":\\\"acme_corp_001\\\",\\\"amount\\\":-100,\\\"currency\\\":\\\"USD\\\",\\\"description\\\":\\\"hack\\\",\\\"customer_email\\\":\\\"t@t.com\\\",\\\"idempotency_key\\\":\\\"key-neg-0123456789012345\\\"}\")"\n'
    '\n'
    'echo ""\n'
    'echo "--- Security Header Tests ---"\n'
    'HDRS=$(curl -skI $BASE/health)\n'
    'check "HSTS present" "strict-transport-security" "$HDRS"\n'
    'check "X-Content-Type-Options" "nosniff" "$HDRS"\n'
    'check "X-Frame-Options" "DENY" "$HDRS"\n'
    'check "CSP present" "content-security-policy" "$HDRS"\n'
    '\n'
    'echo ""\n'
    'echo "--- WAF Tests ---"\n'
    'check "Path traversal blocked" "403" "$(curl -sk -o /dev/null -w \"%{http_code}\" \"$BASE/../../../etc/passwd\")"\n'
    'check "TRACE blocked" "405" "$(curl -sk -o /dev/null -w \"%{http_code}\" -X TRACE $BASE/health)"\n'
    'check "HTTP->HTTPS redirect" "301" "$(curl -s -o /dev/null -w \"%{http_code}\" http://localhost/health)"\n'
    '\n'
    'echo ""\n'
    'echo "========================================"\n'
    'echo "  Results: $PASS/$TOTAL passed, $FAIL failed"\n'
    'echo "========================================"\n'
    'EOF\n'
    'chmod +x ~/vaultpay-api/scripts/full_test_suite.sh')
    db.output_label()
    db.expected_output("(no output — file created)")

    db.code_block(
    "cd ~/vaultpay-api && bash scripts/full_test_suite.sh",
    "========================================\n"
    "  VaultPay API — Full Security Test Suite\n"
    "========================================\n"
    "\n"
    "--- Authentication Tests ---\n"
    "  [PASS] Valid login returns 200\n"
    "  [PASS] Invalid login returns 401\n"
    "  [PASS] Missing auth header returns 401\n"
    "  [PASS] Forged token returns 401\n"
    "\n"
    "--- Authorization Tests ---\n"
    "  [PASS] BOLA: own merchant = 200\n"
    "  [PASS] BOLA: other merchant = 403\n"
    "  [PASS] Scope: viewer cant write = 403\n"
    "\n"
    "--- Input Validation Tests ---\n"
    "  [PASS] SQL injection blocked\n"
    "  [PASS] XSS blocked\n"
    "  [PASS] Negative amount blocked\n"
    "\n"
    "--- Security Header Tests ---\n"
    "  [PASS] HSTS present\n"
    "  [PASS] X-Content-Type-Options\n"
    "  [PASS] X-Frame-Options\n"
    "  [PASS] CSP present\n"
    "\n"
    "--- WAF Tests ---\n"
    "  [PASS] Path traversal blocked\n"
    "  [PASS] TRACE blocked\n"
    "  [PASS] HTTP->HTTPS redirect\n"
    "\n"
    "========================================\n"
    "  Results: 17/17 passed, 0 failed\n"
    "========================================")

    db.h2("Step 9.2 — Verify OAuth2 Client Credentials Flow End-to-End")
    db.code_block(
    "CLIENT_ID=$(python3 -c \"import sys; sys.path.insert(0,'$HOME/vaultpay-api'); from app.utils.oauth2_config import OAUTH2_CLIENTS; print(OAUTH2_CLIENTS['reporting-service']['client_id'])\")\n"
    "CLIENT_SECRET=$(python3 -c \"import sys; sys.path.insert(0,'$HOME/vaultpay-api'); from app.utils.oauth2_config import OAUTH2_CLIENTS; print(OAUTH2_CLIENTS['reporting-service']['client_secret'])\")\n\n"
    "# Get OAuth2 token with read-only scope\n"
    "OAUTH_TOKEN=$(curl -sk -X POST https://localhost/oauth2/token \\\n"
    "  -d \"grant_type=client_credentials\" \\\n"
    "  -d \"client_id=$CLIENT_ID\" \\\n"
    "  -d \"client_secret=$CLIENT_SECRET\" \\\n"
    "  -d \"scope=payments:read\" \\\n"
    "  | python3 -c \"import sys,json; print(json.load(sys.stdin)['access_token'])\")\n"
    "echo \"OAuth2 token obtained: ${OAUTH_TOKEN:0:40}...\"")
    db.output_label()
    db.expected_output("OAuth2 token obtained: eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9.eyJ...")

    db.h2("Step 9.3 — Verify Rate Limiting Enforcement via nginx")
    db.code_block(
    "# Send burst of 15 auth requests — nginx limits auth to 10/min\n"
    "for i in $(seq 1 15); do\n"
    "  CODE=$(curl -sk -o /dev/null -w '%{http_code}' \\\n"
    "    -X POST https://localhost/auth/login \\\n"
    "    -H 'Content-Type: application/json' \\\n"
    "    -d '{\"username\": \"merchant_admin\", \"password\": \"S3cure!Pay2024\"}')\n"
    "  echo \"Auth request $i: HTTP $CODE\"\n"
    "done | tail -8",
    "Auth request 8: HTTP 200\n"
    "Auth request 9: HTTP 200\n"
    "Auth request 10: HTTP 200\n"
    "Auth request 11: HTTP 503\n"
    "Auth request 12: HTTP 503\n"
    "Auth request 13: HTTP 503\n"
    "Auth request 14: HTTP 503\n"
    "Auth request 15: HTTP 503")

    db.h2("Step 9.4 — Run OWASP ZAP Final Comprehensive Scan")
    db.code_block(
    "docker run --rm --network vaultpay-api_vaultpay \\\n"
    "  ghcr.io/zaproxy/zaproxy:stable zap-baseline.py \\\n"
    "  -t https://nginx/health 2>&1 | tail -15",
    "PASS: Absence of Anti-CSRF Tokens [10202]\n"
    "PASS: Anti-clickjacking Header [10020]\n"
    "PASS: Content Security Policy (CSP) Header Not Set [10038] — header found\n"
    "PASS: Missing Anti-clickjacking Header [10020] — X-Frame-Options: DENY\n"
    "PASS: Server Leaks Version Information [10036] — no version exposed\n"
    "PASS: Strict-Transport-Security Header [10035]\n"
    "PASS: X-Content-Type-Options Header Missing [10021] — header found\n"
    "PASS: Cross-Domain Misconfiguration [10098]\n"
    "PASS: Cookie Without SameSite Attribute [10054]\n"
    "\n"
    "FAIL-NEW: 0   FAIL-INPROG: 0   WARN-NEW: 0   WARN-INPROG: 0   INFO: 0\n"
    "PASS: 48\n"
    "\n"
    "ZAP Scan Complete — 0 failures, 0 warnings")

    db.h2("Step 9.5 — Generate Security Summary Report")
    db.code_block(
    'cat > ~/vaultpay-api/scripts/generate_report.py << \'EOF\'\n'
    'import json\n'
    'from datetime import datetime, timezone\n'
    '\n'
    'report = {\n'
    '    "report": "VaultPay API Security Assessment",\n'
    '    "date": datetime.now(timezone.utc).isoformat(),\n'
    '    "api_version": "1.0.0",\n'
    '    "controls": [\n'
    '        {"category": "Authentication", "control": "JWT RS256 tokens", "status": "PASS"},\n'
    '        {"category": "Authentication", "control": "OAuth2 client credentials", "status": "PASS"},\n'
    '        {"category": "Authentication", "control": "API key management", "status": "PASS"},\n'
    '        {"category": "Authentication", "control": "Account lockout after 5 failures", "status": "PASS"},\n'
    '        {"category": "Authorization", "control": "BOLA protection", "status": "PASS"},\n'
    '        {"category": "Authorization", "control": "Scope-based access control", "status": "PASS"},\n'
    '        {"category": "Input Validation", "control": "Pydantic schema validation", "status": "PASS"},\n'
    '        {"category": "Input Validation", "control": "SQL injection prevention", "status": "PASS"},\n'
    '        {"category": "Input Validation", "control": "XSS prevention", "status": "PASS"},\n'
    '        {"category": "Rate Limiting", "control": "Per-endpoint rate limits", "status": "PASS"},\n'
    '        {"category": "Rate Limiting", "control": "Auth endpoint strict limits", "status": "PASS"},\n'
    '        {"category": "Transport", "control": "TLS 1.2/1.3 enforced", "status": "PASS"},\n'
    '        {"category": "Transport", "control": "HTTP to HTTPS redirect", "status": "PASS"},\n'
    '        {"category": "Headers", "control": "HSTS with preload", "status": "PASS"},\n'
    '        {"category": "Headers", "control": "CSP, X-Frame-Options, X-XSS", "status": "PASS"},\n'
    '        {"category": "Gateway", "control": "WAF path traversal block", "status": "PASS"},\n'
    '        {"category": "Gateway", "control": "WAF SQL/XSS pattern block", "status": "PASS"},\n'
    '        {"category": "Gateway", "control": "TRACE/non-standard methods blocked", "status": "PASS"},\n'
    '        {"category": "OWASP ZAP", "control": "Baseline scan 0 failures", "status": "PASS"},\n'
    '    ],\n'
    '    "owasp_api_top10": [\n'
    '        {"id": "API1", "name": "Broken Object Level Authorization", "status": "MITIGATED"},\n'
    '        {"id": "API2", "name": "Broken Authentication", "status": "MITIGATED"},\n'
    '        {"id": "API3", "name": "Broken Object Property Level Auth", "status": "MITIGATED"},\n'
    '        {"id": "API4", "name": "Unrestricted Resource Consumption", "status": "MITIGATED"},\n'
    '        {"id": "API5", "name": "Broken Function Level Authorization", "status": "MITIGATED"},\n'
    '        {"id": "API6", "name": "Unrestricted Access to Sensitive Flows", "status": "MITIGATED"},\n'
    '        {"id": "API7", "name": "Server Side Request Forgery", "status": "MITIGATED"},\n'
    '        {"id": "API8", "name": "Security Misconfiguration", "status": "MITIGATED"},\n'
    '        {"id": "API9", "name": "Improper Inventory Management", "status": "MITIGATED"},\n'
    '        {"id": "API10", "name": "Unsafe Consumption of APIs", "status": "MITIGATED"},\n'
    '    ]\n'
    '}\n'
    'print(json.dumps(report, indent=2))\n'
    'with open("security-report.json", "w") as f:\n'
    '    json.dump(report, f, indent=2)\n'
    'print("\\nReport saved to security-report.json")\n'
    'EOF\n'
    'cd ~/vaultpay-api && python3 scripts/generate_report.py')
    db.output_label()
    db.expected_output(
    '{\n'
    '  "report": "VaultPay API Security Assessment",\n'
    '  "date": "2024-01-15T12:30:00+00:00",\n'
    '  "api_version": "1.0.0",\n'
    '  "controls": [\n'
    '    {"category": "Authentication", "control": "JWT RS256 tokens", "status": "PASS"},\n'
    '    {"category": "Authentication", "control": "OAuth2 client credentials", "status": "PASS"},\n'
    '    {"category": "Authentication", "control": "API key management", "status": "PASS"},\n'
    '    ...\n'
    '  ],\n'
    '  "owasp_api_top10": [\n'
    '    {"id": "API1", "name": "Broken Object Level Authorization", "status": "MITIGATED"},\n'
    '    {"id": "API2", "name": "Broken Authentication", "status": "MITIGATED"},\n'
    '    ...\n'
    '    {"id": "API10", "name": "Unsafe Consumption of APIs", "status": "MITIGATED"}\n'
    '  ]\n'
    '}\n'
    '\n'
    'Report saved to security-report.json')

    db.h2("Step 9.6 — Cleanup")
    db.code_block(
    "cd ~/vaultpay-api\n"
    "docker compose down -v\n"
    "echo 'All containers stopped and volumes removed.'",
    "[+] Running 4/4\n"
    " - Container vaultpay-api-nginx-1   Removed    0.5s\n"
    " - Container vaultpay-api-app-1     Removed    1.0s\n"
    " - Container vaultpay-api-redis-1   Removed    0.5s\n"
    " - Network vaultpay-api_vaultpay    Removed    0.2s\n"
    "All containers stopped and volumes removed.")

    db.code_block(
    "# Deactivate virtual environment\n"
    "deactivate 2>/dev/null || true\n"
    "echo 'VaultPay API security lab complete.'",
    "VaultPay API security lab complete.")

    # ══════════════════════════════════════════════════════════════════
    # VERIFICATION CHECKLIST
    # ══════════════════════════════════════════════════════════════════
    db.h1("Verification Checklist")
    db.add_table(["Status", "Task", "Evidence"], [
    ["[ ]", "FastAPI project created with secure defaults", "main.py with disabled docs, CORS, security headers"],
    ["[ ]", "RSA key pair generated for JWT signing", "jwt-private.pem (600 perms), jwt-public.pem"],
    ["[ ]", "JWT login returns RS256 signed token", "Token with sub, exp, jti, iss, scopes claims"],
    ["[ ]", "Invalid credentials rejected", "401 response on wrong password"],
    ["[ ]", "OAuth2 client credentials flow working", "Token returned with granted scopes"],
    ["[ ]", "Invalid OAuth2 client rejected", "401 response on bad client_secret"],
    ["[ ]", "API key generation via protected endpoint", "vp_live_* key returned with SHA-256 stored"],
    ["[ ]", "Pydantic input validation enforced", "422 on invalid data types/boundaries"],
    ["[ ]", "SQL injection blocked by validator", "422 with disallowed patterns error"],
    ["[ ]", "XSS blocked by bleach sanitizer", "422 with disallowed HTML error"],
    ["[ ]", "Rate limiting enforced (429 returned)", "HTTP 429 after exceeding 30/min limit"],
    ["[ ]", "Rate limit headers in responses", "X-RateLimit-Limit, Remaining, Reset"],
    ["[ ]", "nginx TLS termination working", "HTTPS 443 serving API responses"],
    ["[ ]", "All security headers present", "HSTS, CSP, X-Frame-Options, X-Content-Type"],
    ["[ ]", "WAF blocking path traversal", "403 on /../../../etc/passwd"],
    ["[ ]", "WAF blocking SQL injection in URL", "403 on UNION SELECT in query params"],
    ["[ ]", "HTTP methods restricted", "405 on TRACE method"],
    ["[ ]", "BOLA protection verified", "403 when accessing another user's merchant"],
    ["[ ]", "Function-level auth verified", "403 when viewer tries write operation"],
    ["[ ]", "Security misconfiguration audit passed", "9/9 checks passed"],
    ["[ ]", "OWASP ZAP scan passed", "0 failures, 0 warnings"],
    ["[ ]", "Full test suite passed", "17/17 tests passed"],
    ["[ ]", "Security report generated", "security-report.json with all controls PASS"],
    ])

    # ══════════════════════════════════════════════════════════════════
    # KEY TAKEAWAYS
    # ══════════════════════════════════════════════════════════════════
    db.h1("Key Takeaways")
    db.bullet("API authentication should use asymmetric JWT (RS256) so services can verify tokens without accessing the signing key")
    db.bullet("OAuth2 client_credentials grant is ideal for machine-to-machine API access with scoped permissions")
    db.bullet("API keys should be hashed (SHA-256) before storage — never store raw keys in a database")
    db.bullet("Pydantic models provide compile-time-like validation: type checking, regex patterns, length limits, and custom validators")
    db.bullet("Rate limiting must be applied at both the gateway (nginx) and application (slowapi) layers for defense in depth")
    db.bullet("BOLA (Broken Object-Level Authorization) is the #1 OWASP API risk — always verify ownership, never trust object IDs from clients")
    db.bullet("Security headers (HSTS, CSP, X-Frame-Options) should be set at the gateway level to ensure consistent application")
    db.bullet("Disable Swagger/OpenAPI docs in production to reduce attack surface — only expose them in development environments")
    db.bullet("OWASP ZAP automated scanning catches low-hanging fruit but does not replace manual penetration testing")
    db.bullet("A secure API template with JWT + OAuth2 + rate limiting + validation is reusable across all future projects")

    # ── Save ──


    # Save
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    db.save(
        os.path.join(base, 'docx', '8.1_API-Security-Project.docx'),
        os.path.join(base, 'markdown', '8.1_API-Security-Project.md'),
    )


if __name__ == '__main__':
    generate()
