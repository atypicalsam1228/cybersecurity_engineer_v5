"""
Generates Module 6.2 — Kubernetes Security
Cybersecurity Engineer & Architect Training Protocol
"""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from docx_helper import DocumentBuilder


def generate():
    db = DocumentBuilder()

    db.add_title('Module 5.2 \u2014 Kubernetes Security')

    db.add_table(
    ['Field', 'Detail'],
    [
    ['Estimated Time', '3.5 \u2013 4 hours'],
    ['Difficulty', 'Advanced'],
    ['Prerequisites', 'Module 5.1 (Container Fundamentals)'],
    ['Scenario Company', 'CloudBite Analytics \u2014 data analytics SaaS'],
    ['Environment', 'Ubuntu 22.04 VM with minikube (local, no cloud costs)'],
    ['Tools', 'minikube, kubectl, OPA Gatekeeper, kube-bench, kubesec'],
    ],
    )

    db.h1('Scenario')
    db.para(
    'CloudBite Analytics is deploying its containerized microservices to '
    'Kubernetes. As the security engineer, you must harden the cluster with '
    'RBAC, Network Policies, Pod Security Standards, OPA Gatekeeper policies, '
    'and proper secrets management. You will build a secure multi-namespace '
    'environment with defense-in-depth controls.'
    )

    db.h1('Learning Objectives')
    db.bullet('Set up a local Kubernetes cluster with minikube')
    db.bullet('Implement RBAC with least-privilege Roles and ClusterRoles')
    db.bullet('Create NetworkPolicies for micro-segmentation')
    db.bullet('Enforce Pod Security Standards (Restricted profile)')
    db.bullet('Deploy OPA Gatekeeper with custom constraint templates')
    db.bullet('Manage secrets securely with encryption at rest')
    db.bullet('Run kube-bench CIS benchmarks against the cluster')
    db.bullet('Audit cluster security with kubesec and kube-hunter')

    # =====================================================================
    # SECTION 1
    # =====================================================================
    db.h1('Section 1 \u2014 Cluster Setup')

    db.h2('1.1 \u2014 Install minikube and kubectl')
    db.code_block([
    '# Install minikube',
    'curl -LO https://storage.googleapis.com/minikube/releases/latest/minikube-linux-amd64',
    'sudo install minikube-linux-amd64 /usr/local/bin/minikube',
    '',
    '# Install kubectl',
    'curl -LO "https://dl.k8s.io/release/$(curl -L -s https://dl.k8s.io/release/stable.txt)/bin/linux/amd64/kubectl"',
    'sudo install kubectl /usr/local/bin/kubectl',
    '',
    'minikube version',
    'kubectl version --client',
    ])
    db.expected_output([
    'minikube version: v1.33.x',
    'Client Version: v1.30.x',
    ])

    db.h2('1.2 \u2014 Start Cluster with Audit Logging')
    db.code_block([
    '# Create audit policy',
    'mkdir -p ~/.minikube/files/etc/kubernetes',
    'cat > ~/.minikube/files/etc/kubernetes/audit-policy.yaml << \'EOF\'',
    'apiVersion: audit.k8s.io/v1',
    'kind: Policy',
    'rules:',
    '  - level: Metadata',
    '    resources:',
    '    - group: ""',
    '      resources: ["secrets", "configmaps"]',
    '  - level: RequestResponse',
    '    resources:',
    '    - group: ""',
    '      resources: ["pods", "services"]',
    '    - group: "apps"',
    '      resources: ["deployments"]',
    '  - level: Metadata',
    '    omitStages:',
    '    - RequestReceived',
    'EOF',
    ])

    db.code_block([
    '# Start minikube with audit logging enabled',
    'minikube start --driver=docker \\',
    '  --extra-config=apiserver.audit-policy-file=/etc/kubernetes/audit-policy.yaml \\',
    '  --extra-config=apiserver.audit-log-path=/var/log/kubernetes/audit.log \\',
    '  --extra-config=apiserver.audit-log-maxage=7 \\',
    '  --extra-config=apiserver.audit-log-maxbackup=3',
    ])
    db.expected_output([
    '\u2728  minikube v1.33.x on Ubuntu 22.04',
    '\u2728  Using the docker driver',
    '\U0001f4e6  Building Kubernetes v1.30.x ...',
    '\U0001f389  Done! kubectl is now configured to use "minikube" cluster',
    ])

    db.code_block([
    'kubectl cluster-info',
    ])
    db.expected_output([
    'Kubernetes control plane is running at https://192.168.49.2:8443',
    'CoreDNS is running at https://192.168.49.2:8443/api/v1/namespaces/kube-system/services/kube-dns:dns/proxy',
    ])

    db.h2('1.3 \u2014 Create Namespaces')
    db.code_block([
    'kubectl create namespace cloudbite-prod',
    'kubectl create namespace cloudbite-dev',
    'kubectl create namespace cloudbite-monitoring',
    'kubectl get namespaces',
    ])
    db.expected_output([
    'NAME                    STATUS   AGE',
    'cloudbite-dev           Active   1s',
    'cloudbite-monitoring    Active   1s',
    'cloudbite-prod          Active   1s',
    'default                 Active   2m',
    'kube-system             Active   2m',
    'kube-public             Active   2m',
    'kube-node-lease         Active   2m',
    ])

    db.summary_list([
    'minikube cluster running with audit logging enabled',
    'Audit policy captures secrets, pods, deployments, services',
    'Three namespaces created: prod, dev, monitoring',
    ])

    # =====================================================================
    # SECTION 2 \u2014 RBAC
    # =====================================================================
    db.h1('Section 2 \u2014 RBAC (Role-Based Access Control)')

    db.h2('2.1 \u2014 Create Service Accounts')
    db.code_block([
    'kubectl create serviceaccount developer -n cloudbite-dev',
    'kubectl create serviceaccount deployer -n cloudbite-prod',
    'kubectl create serviceaccount viewer -n cloudbite-prod',
    'kubectl get serviceaccounts -n cloudbite-dev',
    'kubectl get serviceaccounts -n cloudbite-prod',
    ])
    db.expected_output([
    'NAME        SECRETS   AGE',
    'default     0         30s',
    'developer   0         5s',
    '',
    'NAME        SECRETS   AGE',
    'default     0         30s',
    'deployer    0         5s',
    'viewer      0         5s',
    ])

    db.h2('2.2 \u2014 Create Roles with Least Privilege')

    db.h3('Developer Role (dev namespace only)')
    db.code_block([
    'cat > ~/k8s-security-lab/developer-role.yaml << \'EOF\'',
    'apiVersion: rbac.authorization.k8s.io/v1',
    'kind: Role',
    'metadata:',
    '  name: developer',
    '  namespace: cloudbite-dev',
    'rules:',
    '  - apiGroups: [""]',
    '    resources: ["pods", "services", "configmaps"]',
    '    verbs: ["get", "list", "watch", "create", "update", "delete"]',
    '  - apiGroups: ["apps"]',
    '    resources: ["deployments"]',
    '    verbs: ["get", "list", "watch", "create", "update"]',
    '  - apiGroups: [""]',
    '    resources: ["pods/log"]',
    '    verbs: ["get", "list"]',
    '  # No access to secrets!',
    'EOF',
    'kubectl apply -f ~/k8s-security-lab/developer-role.yaml',
    ])
    db.expected_output([
    'role.rbac.authorization.k8s.io/developer created',
    ])

    db.h3('Viewer Role (read-only prod access)')
    db.code_block([
    'cat > ~/k8s-security-lab/viewer-role.yaml << \'EOF\'',
    'apiVersion: rbac.authorization.k8s.io/v1',
    'kind: Role',
    'metadata:',
    '  name: viewer',
    '  namespace: cloudbite-prod',
    'rules:',
    '  - apiGroups: ["", "apps"]',
    '    resources: ["pods", "services", "deployments", "configmaps"]',
    '    verbs: ["get", "list", "watch"]',
    '  - apiGroups: [""]',
    '    resources: ["pods/log"]',
    '    verbs: ["get", "list"]',
    'EOF',
    'kubectl apply -f ~/k8s-security-lab/viewer-role.yaml',
    ])
    db.expected_output([
    'role.rbac.authorization.k8s.io/viewer created',
    ])

    db.h2('2.3 \u2014 Bind Roles to Service Accounts')
    db.code_block([
    'cat > ~/k8s-security-lab/rolebindings.yaml << \'EOF\'',
    'apiVersion: rbac.authorization.k8s.io/v1',
    'kind: RoleBinding',
    'metadata:',
    '  name: developer-binding',
    '  namespace: cloudbite-dev',
    'subjects:',
    '  - kind: ServiceAccount',
    '    name: developer',
    '    namespace: cloudbite-dev',
    'roleRef:',
    '  kind: Role',
    '  name: developer',
    '  apiGroup: rbac.authorization.k8s.io',
    '---',
    'apiVersion: rbac.authorization.k8s.io/v1',
    'kind: RoleBinding',
    'metadata:',
    '  name: viewer-binding',
    '  namespace: cloudbite-prod',
    'subjects:',
    '  - kind: ServiceAccount',
    '    name: viewer',
    '    namespace: cloudbite-prod',
    'roleRef:',
    '  kind: Role',
    '  name: viewer',
    '  apiGroup: rbac.authorization.k8s.io',
    'EOF',
    'kubectl apply -f ~/k8s-security-lab/rolebindings.yaml',
    ])
    db.expected_output([
    'rolebinding.rbac.authorization.k8s.io/developer-binding created',
    'rolebinding.rbac.authorization.k8s.io/viewer-binding created',
    ])

    db.h2('2.4 \u2014 Test RBAC Permissions')
    db.code_block([
    '# Developer can create pods in dev',
    'kubectl auth can-i create pods -n cloudbite-dev --as=system:serviceaccount:cloudbite-dev:developer',
    ])
    db.expected_output(['yes'])

    db.code_block([
    '# Developer cannot access secrets',
    'kubectl auth can-i get secrets -n cloudbite-dev --as=system:serviceaccount:cloudbite-dev:developer',
    ])
    db.expected_output(['no'])

    db.code_block([
    '# Developer cannot access prod',
    'kubectl auth can-i create pods -n cloudbite-prod --as=system:serviceaccount:cloudbite-dev:developer',
    ])
    db.expected_output(['no'])

    db.code_block([
    '# Viewer can list pods in prod',
    'kubectl auth can-i list pods -n cloudbite-prod --as=system:serviceaccount:cloudbite-prod:viewer',
    ])
    db.expected_output(['yes'])

    db.code_block([
    '# Viewer cannot delete deployments',
    'kubectl auth can-i delete deployments -n cloudbite-prod --as=system:serviceaccount:cloudbite-prod:viewer',
    ])
    db.expected_output(['no'])

    db.summary_list([
    'RBAC follows least privilege: developer has no secrets access',
    'Namespace isolation: developer role only works in dev namespace',
    'Viewer role is strictly read-only in prod',
    'kubectl auth can-i validates permissions without deploying',
    ])

    # =====================================================================
    # SECTION 3 \u2014 Pod Security Standards
    # =====================================================================
    db.h1('Section 3 \u2014 Pod Security Standards')

    db.h2('3.1 \u2014 Apply Pod Security Standards to Namespaces')
    db.code_block([
    '# Enforce "restricted" in prod (strictest)',
    'kubectl label namespace cloudbite-prod \\',
    '  pod-security.kubernetes.io/enforce=restricted \\',
    '  pod-security.kubernetes.io/enforce-version=latest \\',
    '  pod-security.kubernetes.io/warn=restricted \\',
    '  pod-security.kubernetes.io/audit=restricted',
    '',
    '# Enforce "baseline" in dev (moderate)',
    'kubectl label namespace cloudbite-dev \\',
    '  pod-security.kubernetes.io/enforce=baseline \\',
    '  pod-security.kubernetes.io/enforce-version=latest \\',
    '  pod-security.kubernetes.io/warn=restricted',
    ])
    db.expected_output([
    'namespace/cloudbite-prod labeled',
    'namespace/cloudbite-dev labeled',
    ])

    db.h2('3.2 \u2014 Test: Deploy an Insecure Pod to Prod')
    db.code_block([
    'cat > ~/k8s-security-lab/insecure-pod.yaml << \'EOF\'',
    'apiVersion: v1',
    'kind: Pod',
    'metadata:',
    '  name: insecure-pod',
    '  namespace: cloudbite-prod',
    'spec:',
    '  containers:',
    '  - name: app',
    '    image: nginx:latest',
    '    securityContext:',
    '      runAsRoot: true',
    '      privileged: true',
    'EOF',
    'kubectl apply -f ~/k8s-security-lab/insecure-pod.yaml',
    ])

    db.expected_output([
    'Error from server (Forbidden): error when creating "insecure-pod.yaml":',
    'pods "insecure-pod" is forbidden: violates PodSecurity "restricted:latest":',
    'privileged (container "app" must not set securityContext.privileged=true),',
    'runAsNonRoot (pod or containers must set securityContext.runAsNonRoot=true),',
    'seccompProfile (pod or containers must set securityContext.seccompProfile.type',
    'to RuntimeDefault or Localhost)',
    ])

    db.h2('3.3 \u2014 Deploy a Compliant Pod')
    db.code_block([
    'cat > ~/k8s-security-lab/secure-pod.yaml << \'EOF\'',
    'apiVersion: v1',
    'kind: Pod',
    'metadata:',
    '  name: secure-pod',
    '  namespace: cloudbite-prod',
    'spec:',
    '  securityContext:',
    '    runAsNonRoot: true',
    '    runAsUser: 1000',
    '    runAsGroup: 1000',
    '    fsGroup: 1000',
    '    seccompProfile:',
    '      type: RuntimeDefault',
    '  containers:',
    '  - name: app',
    '    image: python:3.11-slim',
    '    command: ["python3", "-m", "http.server", "8080"]',
    '    securityContext:',
    '      allowPrivilegeEscalation: false',
    '      readOnlyRootFilesystem: true',
    '      capabilities:',
    '        drop: ["ALL"]',
    '    resources:',
    '      limits:',
    '        memory: "128Mi"',
    '        cpu: "250m"',
    '      requests:',
    '        memory: "64Mi"',
    '        cpu: "100m"',
    '    volumeMounts:',
    '    - name: tmp',
    '      mountPath: /tmp',
    '  volumes:',
    '  - name: tmp',
    '    emptyDir:',
    '      sizeLimit: "64Mi"',
    'EOF',
    'kubectl apply -f ~/k8s-security-lab/secure-pod.yaml',
    ])
    db.expected_output([
    'pod/secure-pod created',
    ])

    db.code_block([
    'kubectl get pods -n cloudbite-prod',
    ])
    db.expected_output([
    'NAME         READY   STATUS    RESTARTS   AGE',
    'secure-pod   1/1     Running   0          5s',
    ])

    db.summary_list([
    'Pod Security Standards replace deprecated PodSecurityPolicy',
    'Three profiles: privileged, baseline, restricted',
    'Restricted profile enforces non-root, read-only, drop ALL caps, seccomp',
    'Insecure pods are rejected at admission time',
    ])

    # =====================================================================
    # SECTION 4 \u2014 Network Policies
    # =====================================================================
    db.h1('Section 4 \u2014 Network Policies')

    db.h2('4.1 \u2014 Enable Network Plugin')
    db.code_block([
    '# Minikube needs CNI plugin for network policies',
    'minikube stop',
    'minikube start --cni=calico \\',
    '  --extra-config=apiserver.audit-policy-file=/etc/kubernetes/audit-policy.yaml \\',
    '  --extra-config=apiserver.audit-log-path=/var/log/kubernetes/audit.log',
    ])
    db.expected_output([
    '\u2728  Using the docker driver',
    '\U0001f4e6  Using Calico CNI...',
    '\U0001f389  Done!',
    ])

    db.h2('4.2 \u2014 Deploy Sample Workloads')
    db.code_block([
    '# Deploy API and database in prod',
    'cat > ~/k8s-security-lab/workloads.yaml << \'EOF\'',
    'apiVersion: apps/v1',
    'kind: Deployment',
    'metadata:',
    '  name: api',
    '  namespace: cloudbite-prod',
    '  labels:',
    '    app: api',
    '    tier: frontend',
    'spec:',
    '  replicas: 2',
    '  selector:',
    '    matchLabels:',
    '      app: api',
    '  template:',
    '    metadata:',
    '      labels:',
    '        app: api',
    '        tier: frontend',
    '    spec:',
    '      securityContext:',
    '        runAsNonRoot: true',
    '        runAsUser: 1000',
    '        seccompProfile:',
    '          type: RuntimeDefault',
    '      containers:',
    '      - name: api',
    '        image: nginx:alpine',
    '        ports:',
    '        - containerPort: 80',
    '        securityContext:',
    '          allowPrivilegeEscalation: false',
    '          readOnlyRootFilesystem: true',
    '          capabilities:',
    '            drop: ["ALL"]',
    '        volumeMounts:',
    '        - name: tmp',
    '          mountPath: /tmp',
    '        - name: cache',
    '          mountPath: /var/cache/nginx',
    '        - name: run',
    '          mountPath: /var/run',
    '        resources:',
    '          limits:',
    '            memory: "128Mi"',
    '            cpu: "250m"',
    '      volumes:',
    '      - name: tmp',
    '        emptyDir: {}',
    '      - name: cache',
    '        emptyDir: {}',
    '      - name: run',
    '        emptyDir: {}',
    '---',
    'apiVersion: v1',
    'kind: Service',
    'metadata:',
    '  name: api-svc',
    '  namespace: cloudbite-prod',
    'spec:',
    '  selector:',
    '    app: api',
    '  ports:',
    '  - port: 80',
    '    targetPort: 80',
    '---',
    'apiVersion: apps/v1',
    'kind: Deployment',
    'metadata:',
    '  name: database',
    '  namespace: cloudbite-prod',
    '  labels:',
    '    app: database',
    '    tier: backend',
    'spec:',
    '  replicas: 1',
    '  selector:',
    '    matchLabels:',
    '      app: database',
    '  template:',
    '    metadata:',
    '      labels:',
    '        app: database',
    '        tier: backend',
    '    spec:',
    '      securityContext:',
    '        runAsNonRoot: true',
    '        runAsUser: 999',
    '        seccompProfile:',
    '          type: RuntimeDefault',
    '      containers:',
    '      - name: db',
    '        image: redis:alpine',
    '        ports:',
    '        - containerPort: 6379',
    '        securityContext:',
    '          allowPrivilegeEscalation: false',
    '          readOnlyRootFilesystem: true',
    '          capabilities:',
    '            drop: ["ALL"]',
    '        volumeMounts:',
    '        - name: data',
    '          mountPath: /data',
    '        resources:',
    '          limits:',
    '            memory: "256Mi"',
    '            cpu: "500m"',
    '      volumes:',
    '      - name: data',
    '        emptyDir: {}',
    '---',
    'apiVersion: v1',
    'kind: Service',
    'metadata:',
    '  name: db-svc',
    '  namespace: cloudbite-prod',
    'spec:',
    '  selector:',
    '    app: database',
    '  ports:',
    '  - port: 6379',
    '    targetPort: 6379',
    'EOF',
    'kubectl apply -f ~/k8s-security-lab/workloads.yaml',
    ])
    db.expected_output([
    'deployment.apps/api created',
    'service/api-svc created',
    'deployment.apps/database created',
    'service/db-svc created',
    ])

    db.h2('4.3 \u2014 Default Deny All Traffic')
    db.code_block([
    'cat > ~/k8s-security-lab/default-deny.yaml << \'EOF\'',
    'apiVersion: networking.k8s.io/v1',
    'kind: NetworkPolicy',
    'metadata:',
    '  name: default-deny-all',
    '  namespace: cloudbite-prod',
    'spec:',
    '  podSelector: {}',
    '  policyTypes:',
    '  - Ingress',
    '  - Egress',
    'EOF',
    'kubectl apply -f ~/k8s-security-lab/default-deny.yaml',
    ])
    db.expected_output([
    'networkpolicy.networking.k8s.io/default-deny-all created',
    ])

    db.h2('4.4 \u2014 Allow API \u2192 Database Traffic')
    db.code_block([
    'cat > ~/k8s-security-lab/allow-api-to-db.yaml << \'EOF\'',
    'apiVersion: networking.k8s.io/v1',
    'kind: NetworkPolicy',
    'metadata:',
    '  name: allow-api-to-db',
    '  namespace: cloudbite-prod',
    'spec:',
    '  podSelector:',
    '    matchLabels:',
    '      app: database',
    '  policyTypes:',
    '  - Ingress',
    '  ingress:',
    '  - from:',
    '    - podSelector:',
    '        matchLabels:',
    '          app: api',
    '    ports:',
    '    - protocol: TCP',
    '      port: 6379',
    '---',
    'apiVersion: networking.k8s.io/v1',
    'kind: NetworkPolicy',
    'metadata:',
    '  name: allow-api-egress-to-db',
    '  namespace: cloudbite-prod',
    'spec:',
    '  podSelector:',
    '    matchLabels:',
    '      app: api',
    '  policyTypes:',
    '  - Egress',
    '  egress:',
    '  - to:',
    '    - podSelector:',
    '        matchLabels:',
    '          app: database',
    '    ports:',
    '    - protocol: TCP',
    '      port: 6379',
    '  - to:   # Allow DNS',
    '    - namespaceSelector: {}',
    '      podSelector:',
    '        matchLabels:',
    '          k8s-app: kube-dns',
    '    ports:',
    '    - protocol: UDP',
    '      port: 53',
    'EOF',
    'kubectl apply -f ~/k8s-security-lab/allow-api-to-db.yaml',
    ])
    db.expected_output([
    'networkpolicy.networking.k8s.io/allow-api-to-db created',
    'networkpolicy.networking.k8s.io/allow-api-egress-to-db created',
    ])

    db.h2('4.5 \u2014 Allow External Traffic to API')
    db.code_block([
    'cat > ~/k8s-security-lab/allow-external-to-api.yaml << \'EOF\'',
    'apiVersion: networking.k8s.io/v1',
    'kind: NetworkPolicy',
    'metadata:',
    '  name: allow-external-to-api',
    '  namespace: cloudbite-prod',
    'spec:',
    '  podSelector:',
    '    matchLabels:',
    '      app: api',
    '  policyTypes:',
    '  - Ingress',
    '  ingress:',
    '  - ports:',
    '    - protocol: TCP',
    '      port: 80',
    'EOF',
    'kubectl apply -f ~/k8s-security-lab/allow-external-to-api.yaml',
    ])
    db.expected_output([
    'networkpolicy.networking.k8s.io/allow-external-to-api created',
    ])

    db.h2('4.6 \u2014 Verify Network Policies')
    db.code_block([
    'kubectl get networkpolicies -n cloudbite-prod',
    ])
    db.expected_output([
    'NAME                     POD-SELECTOR   AGE',
    'allow-api-egress-to-db   app=api        30s',
    'allow-api-to-db          app=database   35s',
    'allow-external-to-api    app=api        10s',
    'default-deny-all         <none>         60s',
    ])

    db.summary_list([
    'Default deny blocks all traffic \u2014 explicit allow required',
    'API pods can reach database on port 6379 only',
    'Database pods accept connections only from API pods',
    'DNS egress explicitly allowed for service discovery',
    'External traffic allowed to API on port 80 only',
    ])

    # =====================================================================
    # SECTION 5 \u2014 OPA Gatekeeper
    # =====================================================================
    db.h1('Section 5 \u2014 OPA Gatekeeper')

    db.h2('5.1 \u2014 Install Gatekeeper')
    db.code_block([
    'kubectl apply -f https://raw.githubusercontent.com/open-policy-agent/gatekeeper/v3.16.0/deploy/gatekeeper.yaml',
    '',
    '# Wait for Gatekeeper to be ready',
    'kubectl wait --for=condition=ready pod -l control-plane=controller-manager \\',
    '  -n gatekeeper-system --timeout=120s',
    ])
    db.expected_output([
    'namespace/gatekeeper-system created',
    'customresourcedefinition.apiextensions.k8s.io/... created',
    '...',
    'pod/gatekeeper-controller-manager-xxx condition met',
    ])

    db.h2('5.2 \u2014 Constraint Template: Require Labels')
    db.code_block([
    'cat > ~/k8s-security-lab/template-required-labels.yaml << \'EOF\'',
    'apiVersion: templates.gatekeeper.sh/v1',
    'kind: ConstraintTemplate',
    'metadata:',
    '  name: k8srequiredlabels',
    'spec:',
    '  crd:',
    '    spec:',
    '      names:',
    '        kind: K8sRequiredLabels',
    '      validation:',
    '        openAPIV3Schema:',
    '          type: object',
    '          properties:',
    '            labels:',
    '              type: array',
    '              items:',
    '                type: string',
    '  targets:',
    '    - target: admission.k8s.gatekeeper.sh',
    '      rego: |',
    '        package k8srequiredlabels',
    '',
    '        violation[{"msg": msg}] {',
    '          provided := {label | input.review.object.metadata.labels[label]}',
    '          required := {label | label := input.parameters.labels[_]}',
    '          missing := required - provided',
    '          count(missing) > 0',
    '          msg := sprintf("Missing required labels: %v", [missing])',
    '        }',
    'EOF',
    'kubectl apply -f ~/k8s-security-lab/template-required-labels.yaml',
    ])
    db.expected_output([
    'constrainttemplate.templates.gatekeeper.sh/k8srequiredlabels created',
    ])

    db.h2('5.3 \u2014 Constraint: Enforce Labels on Pods')
    db.code_block([
    'cat > ~/k8s-security-lab/constraint-required-labels.yaml << \'EOF\'',
    'apiVersion: constraints.gatekeeper.sh/v1beta1',
    'kind: K8sRequiredLabels',
    'metadata:',
    '  name: require-app-team-labels',
    'spec:',
    '  match:',
    '    kinds:',
    '      - apiGroups: [""]',
    '        kinds: ["Pod"]',
    '      - apiGroups: ["apps"]',
    '        kinds: ["Deployment"]',
    '    namespaces: ["cloudbite-prod", "cloudbite-dev"]',
    '  parameters:',
    '    labels:',
    '      - "app"',
    '      - "team"',
    'EOF',
    'kubectl apply -f ~/k8s-security-lab/constraint-required-labels.yaml',
    ])
    db.expected_output([
    'k8srequiredlabels.constraints.gatekeeper.sh/require-app-team-labels created',
    ])

    db.h2('5.4 \u2014 Test: Deploy Without Required Labels')
    db.code_block([
    'cat > ~/k8s-security-lab/unlabeled-pod.yaml << \'EOF\'',
    'apiVersion: v1',
    'kind: Pod',
    'metadata:',
    '  name: unlabeled-pod',
    '  namespace: cloudbite-prod',
    '  labels:',
    '    app: test',
    '    # Missing "team" label!',
    'spec:',
    '  containers:',
    '  - name: test',
    '    image: nginx:alpine',
    'EOF',
    'kubectl apply -f ~/k8s-security-lab/unlabeled-pod.yaml 2>&1',
    ])
    db.expected_output([
    'Error from server (Forbidden): error when creating "unlabeled-pod.yaml":',
    'admission webhook "validation.gatekeeper.sh" denied the request:',
    '[require-app-team-labels] Missing required labels: {"team"}',
    ])

    db.h2('5.5 \u2014 Constraint Template: Container Image Registry')
    db.code_block([
    'cat > ~/k8s-security-lab/template-allowed-repos.yaml << \'EOF\'',
    'apiVersion: templates.gatekeeper.sh/v1',
    'kind: ConstraintTemplate',
    'metadata:',
    '  name: k8sallowedrepos',
    'spec:',
    '  crd:',
    '    spec:',
    '      names:',
    '        kind: K8sAllowedRepos',
    '      validation:',
    '        openAPIV3Schema:',
    '          type: object',
    '          properties:',
    '            repos:',
    '              type: array',
    '              items:',
    '                type: string',
    '  targets:',
    '    - target: admission.k8s.gatekeeper.sh',
    '      rego: |',
    '        package k8sallowedrepos',
    '',
    '        violation[{"msg": msg}] {',
    '          container := input.review.object.spec.containers[_]',
    '          not startswith_any(container.image, input.parameters.repos)',
    '          msg := sprintf("Container image \'%s\' not from allowed repos: %v", [container.image, input.parameters.repos])',
    '        }',
    '',
    '        startswith_any(str, prefixes) {',
    '          prefix := prefixes[_]',
    '          startswith(str, prefix)',
    '        }',
    'EOF',
    'kubectl apply -f ~/k8s-security-lab/template-allowed-repos.yaml',
    ])
    db.expected_output([
    'constrainttemplate.templates.gatekeeper.sh/k8sallowedrepos created',
    ])

    db.code_block([
    'cat > ~/k8s-security-lab/constraint-allowed-repos.yaml << \'EOF\'',
    'apiVersion: constraints.gatekeeper.sh/v1beta1',
    'kind: K8sAllowedRepos',
    'metadata:',
    '  name: prod-allowed-repos',
    'spec:',
    '  match:',
    '    kinds:',
    '      - apiGroups: [""]',
    '        kinds: ["Pod"]',
    '      - apiGroups: ["apps"]',
    '        kinds: ["Deployment"]',
    '    namespaces: ["cloudbite-prod"]',
    '  parameters:',
    '    repos:',
    '      - "gcr.io/cloudbite/"',
    '      - "ghcr.io/cloudbite/"',
    '      - "registry.cloudbite.internal/"',
    'EOF',
    'kubectl apply -f ~/k8s-security-lab/constraint-allowed-repos.yaml',
    ])
    db.expected_output([
    'k8sallowedrepos.constraints.gatekeeper.sh/prod-allowed-repos created',
    ])

    db.summary_list([
    'OPA Gatekeeper uses ConstraintTemplates (Rego) + Constraints (params)',
    'Required labels enforce organizational metadata standards',
    'Allowed repos restrict production to trusted registries only',
    'Violations are rejected at admission time (before pod creation)',
    ])

    # =====================================================================
    # SECTION 6 \u2014 Secrets Management
    # =====================================================================
    db.h1('Section 6 \u2014 Kubernetes Secrets Management')

    db.h2('6.1 \u2014 Create Secrets (Secure Way)')
    db.code_block([
    '# Create secret from literal (base64 encoded automatically)',
    'kubectl create secret generic db-credentials \\',
    '  --from-literal=username=cloudbite_app \\',
    '  --from-literal=password=\'S3cur3P@ssw0rd!2024\' \\',
    '  -n cloudbite-prod',
    '',
    'kubectl get secret db-credentials -n cloudbite-prod -o yaml',
    ])
    db.expected_output([
    'apiVersion: v1',
    'kind: Secret',
    'metadata:',
    '  name: db-credentials',
    '  namespace: cloudbite-prod',
    'type: Opaque',
    'data:',
    '  password: UzNjdXIzUEBzc3cwcmQhMjAyNA==',
    '  username: Y2xvdWRiaXRlX2FwcA==',
    ])

    db.note('\u26a0\ufe0f', 'Kubernetes secrets are base64 encoded, NOT encrypted! Anyone with API access can decode them.')

    db.h2('6.2 \u2014 Verify Base64 Is Not Encryption')
    db.code_block([
    'echo "UzNjdXIzUEBzc3cwcmQhMjAyNA==" | base64 -d',
    ])
    db.expected_output([
    'S3cur3P@ssw0rd!2024',
    ])

    db.h2('6.3 \u2014 Mount Secrets as Environment Variables (Secure Pattern)')
    db.code_block([
    'cat > ~/k8s-security-lab/pod-with-secrets.yaml << \'EOF\'',
    'apiVersion: v1',
    'kind: Pod',
    'metadata:',
    '  name: app-with-secrets',
    '  namespace: cloudbite-prod',
    '  labels:',
    '    app: api',
    '    team: platform',
    'spec:',
    '  securityContext:',
    '    runAsNonRoot: true',
    '    runAsUser: 1000',
    '    seccompProfile:',
    '      type: RuntimeDefault',
    '  containers:',
    '  - name: app',
    '    image: python:3.11-slim',
    '    command: ["python3", "-c", "import os; print(f\\"DB_USER={os.getenv(\'DB_USERNAME\')}, DB_PASS=***\\")"]',
    '    env:',
    '    - name: DB_USERNAME',
    '      valueFrom:',
    '        secretKeyRef:',
    '          name: db-credentials',
    '          key: username',
    '    - name: DB_PASSWORD',
    '      valueFrom:',
    '        secretKeyRef:',
    '          name: db-credentials',
    '          key: password',
    '    securityContext:',
    '      allowPrivilegeEscalation: false',
    '      readOnlyRootFilesystem: true',
    '      capabilities:',
    '        drop: ["ALL"]',
    '    resources:',
    '      limits:',
    '        memory: "64Mi"',
    '        cpu: "100m"',
    '  restartPolicy: Never',
    'EOF',
    'kubectl apply -f ~/k8s-security-lab/pod-with-secrets.yaml',
    'sleep 5',
    'kubectl logs app-with-secrets -n cloudbite-prod',
    ])
    db.expected_output([
    'DB_USER=cloudbite_app, DB_PASS=***',
    ])

    db.h2('6.4 \u2014 Enable Encryption at Rest')
    db.code_block([
    '# Check current encryption config',
    'minikube ssh -- "sudo cat /etc/kubernetes/enc/enc.yaml 2>/dev/null || echo \'No encryption config found\'"',
    ])

    db.para(
    'For production clusters, configure EncryptionConfiguration in the '
    'API server to encrypt secrets at rest with AES-CBC or KMS. This '
    'prevents reading secrets directly from etcd backups.'
    )

    db.code_block([
    '# Example EncryptionConfiguration (reference only):',
    'cat << \'EOF\'',
    'apiVersion: apiserver.config.k8s.io/v1',
    'kind: EncryptionConfiguration',
    'resources:',
    '  - resources:',
    '    - secrets',
    '    providers:',
    '    - aescbc:',
    '        keys:',
    '        - name: key1',
    '          secret: <base64-encoded-32-byte-key>',
    '    - identity: {}',
    'EOF',
    ])

    db.summary_list([
    'K8s secrets are base64 encoded, not encrypted by default',
    'Use secretKeyRef to inject secrets as env vars',
    'Never commit secret YAML manifests to git',
    'Enable EncryptionConfiguration for secrets at rest',
    'Consider external secret managers (Vault, AWS Secrets Manager) for production',
    ])

    # =====================================================================
    # SECTION 7 \u2014 kube-bench CIS Benchmarks
    # =====================================================================
    db.h1('Section 7 \u2014 CIS Benchmarks with kube-bench')

    db.h2('7.1 \u2014 Run kube-bench')
    db.code_block([
    '# Run kube-bench as a Job',
    'kubectl apply -f https://raw.githubusercontent.com/aquasecurity/kube-bench/main/job.yaml',
    '',
    '# Wait for completion',
    'kubectl wait --for=condition=complete job/kube-bench --timeout=120s',
    '',
    '# View results',
    'kubectl logs job/kube-bench | head -50',
    ])

    db.expected_output([
    '[INFO] 1 Control Plane Security Configuration',
    '[INFO] 1.1 Control Plane Node Configuration Files',
    '[PASS] 1.1.1 Ensure that the API server pod specification file permissions are set to 644',
    '[PASS] 1.1.2 Ensure that the API server pod specification file ownership is set to root:root',
    '[WARN] 1.1.3 Ensure that the controller manager pod specification file permissions are set',
    '[PASS] 1.1.4 Ensure that the controller manager pod specification file ownership is set',
    '...',
    '',
    '== Summary total ==',
    '42 checks PASS',
    '12 checks FAIL',
    '18 checks WARN',
    '2 checks INFO',
    ])

    db.h2('7.2 \u2014 Focus on Failed Checks')
    db.code_block([
    'kubectl logs job/kube-bench | grep "\\[FAIL\\]"',
    ])

    db.expected_output([
    '[FAIL] 1.2.6 Ensure that the --kubelet-certificate-authority argument is set',
    '[FAIL] 1.2.16 Ensure that the admission control plugin PodSecurityPolicy is set',
    '[FAIL] 1.2.21 Ensure that the --audit-log-maxage argument is set to 30 or more',
    '[FAIL] 4.2.6 Ensure that the --protect-kernel-defaults argument is set to true',
    '...',
    ])

    db.h2('7.3 \u2014 Cleanup kube-bench')
    db.code_block([
    'kubectl delete job kube-bench',
    ])

    db.summary_list([
    'kube-bench checks cluster against CIS Kubernetes Benchmark',
    'Focus on FAIL items for remediation priorities',
    'Some failures are expected in minikube (not production-grade)',
    'Run kube-bench regularly as part of cluster security audits',
    ])

    # =====================================================================
    # SECTION 8 \u2014 kubesec Static Analysis
    # =====================================================================
    db.h1('Section 8 \u2014 kubesec Pod Security Scoring')

    db.h2('8.1 \u2014 Install and Run kubesec')
    db.code_block([
    '# Use the online API for quick scanning',
    'curl -sSX POST --data-binary @~/k8s-security-lab/secure-pod.yaml \\',
    '  https://v2.kubesec.io/api/v1/scan',
    ])

    db.expected_output([
    '[',
    '  {',
    '    "object": "Pod/secure-pod.cloudbite-prod",',
    '    "valid": true,',
    '    "score": 9,',
    '    "scoring": {',
    '      "passed": [',
    '        { "id": "RunAsNonRoot", "points": 1 },',
    '        { "id": "ReadOnlyRootFilesystem", "points": 1 },',
    '        { "id": "RunAsUser", "points": 1 },',
    '        { "id": "LimitsCPU", "points": 1 },',
    '        { "id": "LimitsMemory", "points": 1 },',
    '        { "id": "RequestsCPU", "points": 1 },',
    '        { "id": "RequestsMemory", "points": 1 },',
    '        { "id": "CapDropAll", "points": 1 },',
    '        { "id": "SeccompProfileRuntimeDefault", "points": 1 }',
    '      ],',
    '      "advise": []',
    '    }',
    '  }',
    ']',
    ])

    db.h2('8.2 \u2014 Scan Insecure Pod for Comparison')
    db.code_block([
    'curl -sSX POST --data-binary @~/k8s-security-lab/insecure-pod.yaml \\',
    '  https://v2.kubesec.io/api/v1/scan',
    ])

    db.expected_output([
    '[',
    '  {',
    '    "score": -30,',
    '    "scoring": {',
    '      "critical": [',
    '        { "id": "Privileged", "points": -30 }',
    '      ],',
    '      "advise": [',
    '        { "id": "RunAsNonRoot" },',
    '        { "id": "ReadOnlyRootFilesystem" },',
    '        { "id": "CapDropAll" },',
    '        ...',
    '      ]',
    '    }',
    '  }',
    ']',
    ])

    db.summary_list([
    'kubesec scores pod manifests from -30 (terrible) to 10+ (excellent)',
    'Secure pod scores 9/10, insecure scores -30',
    'Use in CI to enforce minimum security score for deployments',
    ])

    # =====================================================================
    # SECTION 9 \u2014 Verification
    # =====================================================================
    db.h1('Section 9 \u2014 Verification Checklist')
    db.para('Confirm you have completed all tasks in this module:')

    db.add_table(
    ['\u2610', 'Task', 'Evidence'],
    [
    ['\u2610', 'minikube cluster running with audit logging', 'kubectl cluster-info output'],
    ['\u2610', 'Three namespaces created (prod, dev, monitoring)', 'kubectl get namespaces'],
    ['\u2610', 'RBAC: Service accounts with least-privilege roles', 'auth can-i returns yes/no correctly'],
    ['\u2610', 'Pod Security Standards enforced (restricted in prod)', 'Insecure pod rejected with violation message'],
    ['\u2610', 'Compliant pod deployed successfully', 'kubectl get pods shows Running'],
    ['\u2610', 'Default-deny NetworkPolicy applied', 'kubectl get networkpolicies shows 4 policies'],
    ['\u2610', 'API \u2192 Database traffic allowed, all else blocked', 'NetworkPolicy YAML applied'],
    ['\u2610', 'OPA Gatekeeper installed and running', 'Gatekeeper pods ready'],
    ['\u2610', 'Required labels constraint blocks unlabeled pods', 'Admission webhook denied error'],
    ['\u2610', 'Allowed repos constraint restricts image sources', 'ConstraintTemplate and Constraint created'],
    ['\u2610', 'Secrets created and mounted as env vars', 'kubectl logs shows DB_USER populated'],
    ['\u2610', 'kube-bench CIS scan completed', 'Summary with PASS/FAIL/WARN counts'],
    ['\u2610', 'kubesec scoring: secure=9, insecure=-30', 'JSON scores for both pods'],
    ],
    )

    db.h1('Key Takeaways')
    db.bullet('RBAC: least-privilege Roles scoped to namespaces, not ClusterRoles')
    db.bullet('Pod Security Standards: enforce "restricted" in production namespaces')
    db.bullet('Network Policies: default-deny with explicit allow rules (micro-segmentation)')
    db.bullet('OPA Gatekeeper: custom admission policies in Rego for organizational standards')
    db.bullet('Secrets: base64 \u2260 encrypted; enable EncryptionConfiguration for at-rest protection')
    db.bullet('Audit continuously: kube-bench for CIS compliance, kubesec for pod security scoring')

    # ── Save ─────────────────────────────────────────────────────────────


    # Save
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    db.save(
        os.path.join(base, 'docx', '6.2_Kubernetes-Security-Project.docx'),
        os.path.join(base, 'markdown', '6.2_Kubernetes-Security-Project.md'),
    )


if __name__ == '__main__':
    generate()
