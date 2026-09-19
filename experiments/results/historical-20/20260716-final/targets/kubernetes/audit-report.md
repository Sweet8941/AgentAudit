# AgentAudit-LookSec Audit Report

## Project Overview

- Audit mode: `standard`
- Project path: `E:\Code\semester6\AgentAudit\test\kubernetes-master`
- Source files: 10402
- Languages: Go(10120), Python(7), Shell(275)
- Frameworks: None detected
- Dependency files: go.mod, go.sum, hack/tools/go.mod, hack/tools/go.sum, staging/src/k8s.io/api/go.mod, staging/src/k8s.io/api/go.sum, staging/src/k8s.io/apiextensions-apiserver/go.mod, staging/src/k8s.io/apiextensions-apiserver/go.sum, staging/src/k8s.io/apimachinery/go.mod, staging/src/k8s.io/apimachinery/go.sum, staging/src/k8s.io/apiserver/go.mod, staging/src/k8s.io/apiserver/go.sum, staging/src/k8s.io/cli-runtime/go.mod, staging/src/k8s.io/cli-runtime/go.sum, staging/src/k8s.io/client-go/go.mod, staging/src/k8s.io/client-go/go.sum, staging/src/k8s.io/cloud-provider/go.mod, staging/src/k8s.io/cloud-provider/go.sum, staging/src/k8s.io/cluster-bootstrap/go.mod, staging/src/k8s.io/cluster-bootstrap/go.sum, staging/src/k8s.io/code-generator/go.mod, staging/src/k8s.io/code-generator/go.sum, staging/src/k8s.io/component-base/go.mod, staging/src/k8s.io/component-base/go.sum, staging/src/k8s.io/component-helpers/go.mod, staging/src/k8s.io/component-helpers/go.sum, staging/src/k8s.io/controller-manager/go.mod, staging/src/k8s.io/controller-manager/go.sum, staging/src/k8s.io/cri-api/go.mod, staging/src/k8s.io/cri-api/go.sum, staging/src/k8s.io/csi-translation-lib/go.mod, staging/src/k8s.io/csi-translation-lib/go.sum, staging/src/k8s.io/dynamic-resource-allocation/go.mod, staging/src/k8s.io/dynamic-resource-allocation/go.sum, staging/src/k8s.io/endpointslice/go.mod, staging/src/k8s.io/endpointslice/go.sum, staging/src/k8s.io/kms/go.mod, staging/src/k8s.io/kms/go.sum, staging/src/k8s.io/kms/internal/plugins/mock/go.mod, staging/src/k8s.io/kms/internal/plugins/mock/go.sum, staging/src/k8s.io/kube-aggregator/go.mod, staging/src/k8s.io/kube-aggregator/go.sum, staging/src/k8s.io/kube-controller-manager/go.mod, staging/src/k8s.io/kube-controller-manager/go.sum, staging/src/k8s.io/kube-proxy/go.mod, staging/src/k8s.io/kube-proxy/go.sum, staging/src/k8s.io/kube-scheduler/go.mod, staging/src/k8s.io/kube-scheduler/go.sum, staging/src/k8s.io/kubectl/go.mod, staging/src/k8s.io/kubectl/go.sum, staging/src/k8s.io/kubelet/go.mod, staging/src/k8s.io/kubelet/go.sum, staging/src/k8s.io/legacy-cloud-providers/go.mod, staging/src/k8s.io/legacy-cloud-providers/go.sum, staging/src/k8s.io/metrics/go.mod, staging/src/k8s.io/metrics/go.sum, staging/src/k8s.io/mount-utils/go.mod, staging/src/k8s.io/mount-utils/go.sum, staging/src/k8s.io/pod-security-admission/go.mod, staging/src/k8s.io/pod-security-admission/go.sum, staging/src/k8s.io/sample-apiserver/go.mod, staging/src/k8s.io/sample-apiserver/go.sum, staging/src/k8s.io/sample-cli-plugin/go.mod, staging/src/k8s.io/sample-cli-plugin/go.sum, staging/src/k8s.io/sample-controller/go.mod, staging/src/k8s.io/sample-controller/go.sum
- Entry points: 3
- Symbols indexed: 500
- Data-flow facts: 67

## Executive Summary

> Scanner findings are candidates. Treat only evidence-supported Verified or Confirmed items as validated vulnerabilities.

- Candidate findings: 270
- Critical / High: 52
- Priority triage: 23
- Verified / Confirmed: 0
- Rejected: 0
- Filtering statistics: `{}`
- LLM budget record: `{"total_calls": 0, "total_cost_cny": 0.0, "total_input_tokens": 0, "total_output_tokens": 0, "soft_limit_cny": 120.0, "hard_limit_cny": 150.0, "soft_limit_reached": false, "hard_limit_reached": false, "by_model": {}, "by_role": {}}`

## Agent Execution

No agent execution steps were recorded.

## Risk Summary

- Candidate findings: 270
- Reviewed findings: 0
- Validation artifacts: 0
- Evidence graphs: 270
- Evidence ledger entries: 599

## Tool Execution

| Scanner | Status | Findings | Duration | Message | Artifacts |
| --- | --- | ---: | ---: | --- | --- |
| rule-based-scanner | completed | 306 | 61.06s | Rule scanner completed with 306 finding(s). | experiments\results\historical-20\20260716-final\targets\kubernetes\tool-execution\rule-based-scanner-execution.json |
| semgrep | completed | 844 | 179.62s | Semgrep completed with 844 finding(s). | experiments\results\historical-20\20260716-final\targets\kubernetes\tool-execution\semgrep-execution.json |
| gitleaks | completed | 311 | 7.14s | Gitleaks completed with 311 finding(s). | experiments\results\historical-20\20260716-final\targets\kubernetes\tool-execution\gitleaks-execution.json |

## Findings

| Severity | Triage | Category | File | Line | Title | Evidence Decision | Coverage |
| --- | --- | --- | --- | ---: | --- | --- | ---: |
| Critical | priority | Secret Exposure | `cmd/kubeadm/app/apis/kubeadm/v1beta3/doc.go` | 166 | 疑似泄露密钥：Detected a Generic API Key, potentially exposing access to various services and sensitive operations. | Needs Review | 0.60 |
| Critical | priority | Secret Exposure | `cmd/kubeadm/app/apis/kubeadm/v1beta4/doc.go` | 158 | 疑似泄露密钥：Detected a Generic API Key, potentially exposing access to various services and sensitive operations. | Needs Review | 0.60 |
| Critical | priority | Secret Exposure | `cmd/kubeadm/app/util/config/initconfiguration.go` | 54 | 疑似泄露密钥：Detected a Generic API Key, potentially exposing access to various services and sensitive operations. | Needs Review | 0.60 |
| Critical | priority | Secret Exposure | `staging/src/k8s.io/apiserver/pkg/admission/plugin/webhook/testcerts/certs.go` | 22 | 疑似泄露密钥：Identified a Private Key, which may compromise cryptographic security and sensitive data encryption. | Needs Review | 0.60 |
| Critical | priority | Secret Exposure | `staging/src/k8s.io/apiserver/pkg/admission/plugin/webhook/testcerts/certs.go` | 71 | 疑似泄露密钥：Identified a Private Key, which may compromise cryptographic security and sensitive data encryption. | Needs Review | 0.60 |
| Critical | priority | Secret Exposure | `staging/src/k8s.io/apiserver/pkg/admission/plugin/webhook/testcerts/certs.go` | 120 | 疑似泄露密钥：Identified a Private Key, which may compromise cryptographic security and sensitive data encryption. | Needs Review | 0.60 |
| Critical | priority | Secret Exposure | `staging/src/k8s.io/apiserver/pkg/admission/plugin/webhook/testcerts/certs.go` | 169 | 疑似泄露密钥：Identified a Private Key, which may compromise cryptographic security and sensitive data encryption. | Needs Review | 0.60 |
| Critical | priority | Secret Exposure | `staging/src/k8s.io/apiserver/pkg/apis/config/types.go` | 61 | 疑似泄露密钥：Detected a Generic API Key, potentially exposing access to various services and sensitive operations. | Needs Review | 0.60 |
| Critical | priority | Secret Exposure | `staging/src/k8s.io/apiserver/pkg/apis/config/types.go` | 68 | 疑似泄露密钥：Detected a Generic API Key, potentially exposing access to various services and sensitive operations. | Needs Review | 0.60 |
| Critical | priority | Secret Exposure | `staging/src/k8s.io/apiserver/pkg/apis/config/v1/types.go` | 61 | 疑似泄露密钥：Detected a Generic API Key, potentially exposing access to various services and sensitive operations. | Needs Review | 0.60 |
| Critical | priority | Secret Exposure | `staging/src/k8s.io/apiserver/pkg/apis/config/v1/types.go` | 68 | 疑似泄露密钥：Detected a Generic API Key, potentially exposing access to various services and sensitive operations. | Needs Review | 0.60 |
| Critical | priority | Secret Exposure | `cmd/kubeadm/app/apis/kubeadm/v1beta3/doc.go` | 191 | 疑似泄露密钥：Detected a Generic API Key, potentially exposing access to various services and sensitive operations. | Needs Review | 0.60 |
| Critical | priority | Secret Exposure | `cmd/kubeadm/app/apis/kubeadm/v1beta4/doc.go` | 183 | 疑似泄露密钥：Detected a Generic API Key, potentially exposing access to various services and sensitive operations. | Needs Review | 0.60 |
| Critical | priority | Secret Exposure | `hack/update-openapi-spec.sh` | 104 | 疑似泄露密钥：Discovered a potential authorization token provided in a curl command header, which could compromise the curl accessed resource. | Needs Review | 0.60 |
| Critical | priority | Secret Exposure | `hack/update-openapi-spec.sh` | 109 | 疑似泄露密钥：Discovered a potential authorization token provided in a curl command header, which could compromise the curl accessed resource. | Needs Review | 0.60 |
| Critical | priority | Secret Exposure | `hack/update-openapi-spec.sh` | 122 | 疑似泄露密钥：Discovered a potential authorization token provided in a curl command header, which could compromise the curl accessed resource. | Needs Review | 0.60 |
| Critical | priority | Secret Exposure | `hack/update-openapi-spec.sh` | 130 | 疑似泄露密钥：Discovered a potential authorization token provided in a curl command header, which could compromise the curl accessed resource. | Needs Review | 0.60 |
| Critical | priority | Secret Exposure | `hack/update-openapi-spec.sh` | 139 | 疑似泄露密钥：Discovered a potential authorization token provided in a curl command header, which could compromise the curl accessed resource. | Needs Review | 0.60 |
| Critical | priority | Secret Exposure | `staging/src/k8s.io/apiserver/pkg/apis/config/types.go` | 54 | 疑似泄露密钥：Detected a Generic API Key, potentially exposing access to various services and sensitive operations. | Needs Review | 0.60 |
| Critical | priority | Secret Exposure | `staging/src/k8s.io/apiserver/pkg/apis/config/v1/types.go` | 54 | 疑似泄露密钥：Detected a Generic API Key, potentially exposing access to various services and sensitive operations. | Needs Review | 0.60 |
| Critical | priority | Secret Exposure | `staging/src/k8s.io/cloud-provider/volume/helpers/zones.go` | 191 | 疑似泄露密钥：Detected a Generic API Key, potentially exposing access to various services and sensitive operations. | Needs Review | 0.60 |
| Critical | priority | Secret Exposure | `staging/src/k8s.io/csi-translation-lib/plugins/in_tree_volume.go` | 321 | 疑似泄露密钥：Detected a Generic API Key, potentially exposing access to various services and sensitive operations. | Needs Review | 0.60 |
| Critical | priority | Secret Exposure | `staging/src/k8s.io/kubectl/pkg/cmd/config/set_credentials.go` | 91 | 疑似泄露密钥：Detected a Generic API Key, potentially exposing access to various services and sensitive operations. | Needs Review | 0.60 |
| High | review | CWE-250: Execution with Unnecessary Privileges | `cluster/addons/addon-manager/Dockerfile` | 25 | By not specifying a USER, a program in the container may run as 'root'. This is a security hazard. If an attacker can control a process running as root, they may have control over the container. Ensure that the last USER in a Dockerfile is a USER other than 'root'. | Needs Verification | 0.33 |
| High | review | CWE-269: Improper Privilege Management | `cluster/gce/gci/mounter/Dockerfile` | 19 | By not specifying a USER, a program in the container may run as 'root'. This is a security hazard. If an attacker can control a process running as root, they may have control over the container. Ensure that the last USER in a Dockerfile is a USER other than 'root'. | Needs Verification | 0.33 |
| High | review | CWE-94: Improper Control of Generation of Code ('Code Injection') | `cluster/images/etcd/migrate/migrate_client.go` | 152 | Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code. | Needs Verification | 0.33 |
| High | review | CWE-94: Improper Control of Generation of Code ('Code Injection') | `cluster/images/etcd/migrate/migrate_server.go` | 44 | Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code. | Needs Verification | 0.33 |
| High | review | CWE-94: Improper Control of Generation of Code ('Code Injection') | `cmd/dependencyverifier/dependencyverifier.go` | 53 | Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code. | Needs Review | 0.50 |
| High | review | Secret Exposure | `cmd/kubeadm/app/apis/kubeadm/v1beta3/doc.go` | 169 | 疑似硬编码密钥或口令 | Needs Review | 0.60 |
| High | review | Secret Exposure | `cmd/kubeadm/app/apis/kubeadm/v1beta4/doc.go` | 161 | 疑似硬编码密钥或口令 | Needs Review | 0.60 |
| High | review | Secret Exposure | `cmd/kubeadm/app/apis/output/fuzzer/fuzzer.go` | 42 | 疑似硬编码密钥或口令 | Needs Review | 0.60 |
| High | review | CWE-94: Improper Control of Generation of Code ('Code Injection') | `pkg/credentialprovider/plugin/plugin.go` | 398 | Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code. | Needs Verification | 0.33 |
| High | review | CWE-300: Channel Accessible by Non-Endpoint | `pkg/kubelet/cri/remote/fake/fake_runtime.go` | 46 | Found an insecure gRPC server without 'grpc.Creds()' or options with credentials. This allows for a connection without encryption to this server. A malicious attacker could tamper with the gRPC message, which could compromise the machine. Include credentials derived from an SSL certificate in order to create a secure gRPC connection. You can create credentials using 'credentials.NewServerTLSFromFile("cert.pem", "cert.key")'. | Needs Verification | 0.33 |
| High | review | CWE-94: Improper Control of Generation of Code ('Code Injection') | `pkg/kubelet/kubelet_server_journal.go` | 324 | Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code. | Needs Verification | 0.33 |
| High | review | CWE-300: Channel Accessible by Non-Endpoint | `pkg/kubelet/pluginmanager/pluginwatcher/example_plugin.go` | 126 | Found an insecure gRPC server without 'grpc.Creds()' or options with credentials. This allows for a connection without encryption to this server. A malicious attacker could tamper with the gRPC message, which could compromise the machine. Include credentials derived from an SSL certificate in order to create a secure gRPC connection. You can create credentials using 'credentials.NewServerTLSFromFile("cert.pem", "cert.key")'. | Needs Verification | 0.33 |
| High | review | CWE-94: Improper Control of Generation of Code ('Code Injection') | `pkg/volume/util/fsquota/common/quota_common_linux_impl.go` | 130 | Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code. | Needs Verification | 0.33 |
| High | review | CWE-94: Improper Control of Generation of Code ('Code Injection') | `pkg/volume/util/volumepathhandler/volume_path_handler_linux.go` | 91 | Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code. | Needs Verification | 0.33 |
| High | review | CWE-94: Improper Control of Generation of Code ('Code Injection') | `pkg/volume/util/volumepathhandler/volume_path_handler_linux.go` | 105 | Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code. | Needs Verification | 0.33 |
| High | review | CWE-269: Improper Privilege Management | `staging/src/k8s.io/apiextensions-apiserver/artifacts/simple-image/Dockerfile` | 17 | By not specifying a USER, a program in the container may run as 'root'. This is a security hazard. If an attacker can control a process running as root, they may have control over the container. Ensure that the last USER in a Dockerfile is a USER other than 'root'. | Needs Verification | 0.33 |
| High | review | CWE-94: Improper Control of Generation of Code ('Code Injection') | `staging/src/k8s.io/client-go/plugin/pkg/client/auth/exec/exec.go` | 436 | Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code. | Needs Verification | 0.33 |
| High | review | Secret Exposure | `staging/src/k8s.io/client-go/tools/clientcmd/api/helpers.go` | 103 | 疑似硬编码密钥或口令 | Needs Review | 0.60 |
| High | review | CWE-94: Improper Control of Generation of Code ('Code Injection') | `staging/src/k8s.io/component-base/logs/kube-log-runner/kube-log-runner.go` | 77 | Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code. | Needs Verification | 0.33 |
| High | review | CWE-269: Improper Privilege Management | `staging/src/k8s.io/kms/internal/plugins/mock/Dockerfile` | 36 | By not specifying a USER, a program in the container may run as 'root'. This is a security hazard. If an attacker can control a process running as root, they may have control over the container. Ensure that the last USER in a Dockerfile is a USER other than 'root'. | Needs Verification | 0.33 |
| High | review | CWE-269: Improper Privilege Management | `staging/src/k8s.io/kube-aggregator/artifacts/simple-image/Dockerfile` | 17 | By not specifying a USER, a program in the container may run as 'root'. This is a security hazard. If an attacker can control a process running as root, they may have control over the container. Ensure that the last USER in a Dockerfile is a USER other than 'root'. | Needs Verification | 0.33 |
| High | review | CWE-94: Improper Control of Generation of Code ('Code Injection') | `staging/src/k8s.io/kubectl/pkg/cmd/cmd.go` | 224 | Detected non-static command inside exec.Cmd. Audit the input to 'exec.Cmd'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code. | Needs Review | 0.50 |
| High | review | CWE-94: Improper Control of Generation of Code ('Code Injection') | `staging/src/k8s.io/kubectl/pkg/cmd/cmd.go` | 259 | Detected non-static command inside Exec. Audit the input to 'syscall.Exec'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code. | Needs Review | 0.50 |
| High | review | CWE-94: Improper Control of Generation of Code ('Code Injection') | `staging/src/k8s.io/kubectl/pkg/cmd/plugin/plugin_completion.go` | 201 | Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code. | Needs Verification | 0.33 |
| High | review | CWE-94: Improper Control of Generation of Code ('Code Injection') | `staging/src/k8s.io/kubectl/pkg/cmd/util/editor/editor.go` | 122 | Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code. | Needs Verification | 0.33 |
| High | review | CWE-94: Improper Control of Generation of Code ('Code Injection') | `staging/src/k8s.io/mount-utils/mount_linux.go` | 219 | Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code. | Needs Verification | 0.33 |
| High | review | Authentication Bypass | `staging/src/k8s.io/mount-utils/mount_windows.go` | 166 | 硬编码认证凭据或弱比较 | Needs Verification | 0.40 |
| High | review | CWE-269: Improper Privilege Management | `staging/src/k8s.io/pod-security-admission/webhook/Dockerfile` | 19 | By not specifying a USER, a program in the container may run as 'root'. This is a security hazard. If an attacker can control a process running as root, they may have control over the container. Ensure that the last USER in a Dockerfile is a USER other than 'root'. | Needs Verification | 0.33 |
| High | review | CWE-269: Improper Privilege Management | `staging/src/k8s.io/sample-apiserver/artifacts/simple-image/Dockerfile` | 17 | By not specifying a USER, a program in the container may run as 'root'. This is a security hazard. If an attacker can control a process running as root, they may have control over the container. Ensure that the last USER in a Dockerfile is a USER other than 'root'. | Needs Verification | 0.33 |
| Medium | context | CWE-406: Insufficient Control of Network Message Volume (Network Amplification) | `cluster/addons/calico-policy-controller/calico-node-daemonset.yaml` | 23 | Pod may use the node network namespace. This gives the pod access to the loopback device, services listening on localhost, and could be used to snoop on network activity of other pods on the same node. Remove the 'hostNetwork' key to disable this functionality. | Candidate | 0.33 |
| Medium | context | CWE-250: Execution with Unnecessary Privileges | `cluster/addons/calico-policy-controller/calico-node-daemonset.yaml` | 80 | Container or pod is running in privileged mode. This grants the container the equivalent of root capabilities on the host machine. This can lead to container escapes, privilege escalation, and other security concerns. Remove the 'privileged' key to disable this capability. | Candidate | 0.33 |
| Medium | context | CWE-732: Incorrect Permission Assignment for Critical Resource | `cluster/addons/calico-policy-controller/calico-node-daemonset.yaml` | 121 | In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding the `allowPrivilegeEscalation` parameter to your the `securityContext`, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Medium | context | CWE-732: Incorrect Permission Assignment for Critical Resource | `cluster/addons/calico-policy-controller/calico-node-vertical-autoscaler-deployment.yaml` | 22 | In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Medium | context | CWE-406: Insufficient Control of Network Message Volume (Network Amplification) | `cluster/addons/calico-policy-controller/typha-deployment.yaml` | 23 | Pod may use the node network namespace. This gives the pod access to the loopback device, services listening on localhost, and could be used to snoop on network activity of other pods on the same node. Remove the 'hostNetwork' key to disable this functionality. | Candidate | 0.33 |
| Medium | context | CWE-732: Incorrect Permission Assignment for Critical Resource | `cluster/addons/calico-policy-controller/typha-deployment.yaml` | 27 | In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Medium | context | CWE-732: Incorrect Permission Assignment for Critical Resource | `cluster/addons/calico-policy-controller/typha-horizontal-autoscaler-deployment.yaml` | 25 | In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Medium | context | CWE-732: Incorrect Permission Assignment for Critical Resource | `cluster/addons/calico-policy-controller/typha-vertical-autoscaler-deployment.yaml` | 22 | In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Medium | context | CWE-732: Incorrect Permission Assignment for Critical Resource | `cluster/addons/cluster-loadbalancing/glbc/default-svc-controller.yaml` | 25 | In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Medium | context | CWE-250: Execution with Unnecessary Privileges | `cluster/addons/device-plugins/nvidia-gpu/daemonset.yaml` | 39 | Container or pod is running in privileged mode. This grants the container the equivalent of root capabilities on the host machine. This can lead to container escapes, privilege escalation, and other security concerns. Remove the 'privileged' key to disable this capability. | Candidate | 0.33 |
| Medium | context | CWE-732: Incorrect Permission Assignment for Critical Resource | `cluster/addons/device-plugins/nvidia-gpu/daemonset.yaml` | 49 | In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding the `allowPrivilegeEscalation` parameter to your the `securityContext`, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Medium | context | CWE-732: Incorrect Permission Assignment for Critical Resource | `cluster/addons/dns-horizontal-autoscaler/dns-horizontal-autoscaler.yaml` | 88 | In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Medium | context | CWE-406: Insufficient Control of Network Message Volume (Network Amplification) | `cluster/addons/dns/nodelocaldns/nodelocaldns.yaml` | 130 | Pod may use the node network namespace. This gives the pod access to the loopback device, services listening on localhost, and could be used to snoop on network activity of other pods on the same node. Remove the 'hostNetwork' key to disable this functionality. | Candidate | 0.33 |
| Medium | context | CWE-732: Incorrect Permission Assignment for Critical Resource | `cluster/addons/dns/nodelocaldns/nodelocaldns.yaml` | 147 | In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding the `allowPrivilegeEscalation` parameter to your the `securityContext`, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Medium | context | CWE-732: Incorrect Permission Assignment for Critical Resource | `cluster/addons/fluentd-gcp/event-exporter.yaml` | 53 | In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Medium | context | CWE-732: Incorrect Permission Assignment for Critical Resource | `cluster/addons/fluentd-gcp/event-exporter.yaml` | 59 | In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Medium | context | CWE-732: Incorrect Permission Assignment for Critical Resource | `cluster/addons/fluentd-gcp/scaler-deployment.yaml` | 21 | In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Medium | context | CWE-406: Insufficient Control of Network Message Volume (Network Amplification) | `cluster/addons/ip-masq-agent/ip-masq-agent.yaml` | 29 | Pod may use the node network namespace. This gives the pod access to the loopback device, services listening on localhost, and could be used to snoop on network activity of other pods on the same node. Remove the 'hostNetwork' key to disable this functionality. | Candidate | 0.33 |
| Medium | context | CWE-250: Execution with Unnecessary Privileges | `cluster/addons/ip-masq-agent/ip-masq-agent.yaml` | 31 | Container or pod is running in privileged mode. This grants the container the equivalent of root capabilities on the host machine. This can lead to container escapes, privilege escalation, and other security concerns. Remove the 'privileged' key to disable this capability. | Candidate | 0.33 |
| Medium | context | CWE-732: Incorrect Permission Assignment for Critical Resource | `cluster/addons/ip-masq-agent/ip-masq-agent.yaml` | 40 | In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding the `allowPrivilegeEscalation` parameter to your the `securityContext`, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Medium | context | CWE-732: Incorrect Permission Assignment for Critical Resource | `cluster/addons/metadata-agent/stackdriver/metadata-agent.yaml` | 38 | In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Medium | context | CWE-732: Incorrect Permission Assignment for Critical Resource | `cluster/addons/metadata-agent/stackdriver/metadata-agent.yaml` | 103 | In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Medium | context | CWE-406: Insufficient Control of Network Message Volume (Network Amplification) | `cluster/addons/metadata-proxy/gce/metadata-proxy.yaml` | 37 | Pod may use the node network namespace. This gives the pod access to the loopback device, services listening on localhost, and could be used to snoop on network activity of other pods on the same node. Remove the 'hostNetwork' key to disable this functionality. | Candidate | 0.33 |
| Medium | context | CWE-250: Execution with Unnecessary Privileges | `cluster/addons/metadata-proxy/gce/metadata-proxy.yaml` | 45 | Container or pod is running in privileged mode. This grants the container the equivalent of root capabilities on the host machine. This can lead to container escapes, privilege escalation, and other security concerns. Remove the 'privileged' key to disable this capability. | Candidate | 0.33 |
| Medium | context | CWE-732: Incorrect Permission Assignment for Critical Resource | `cluster/addons/metadata-proxy/gce/metadata-proxy.yaml` | 48 | In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding the `allowPrivilegeEscalation` parameter to your the `securityContext`, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Medium | context | CWE-732: Incorrect Permission Assignment for Critical Resource | `cluster/addons/metadata-proxy/gce/metadata-proxy.yaml` | 59 | In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Medium | context | CWE-732: Incorrect Permission Assignment for Critical Resource | `cluster/addons/metrics-server/metrics-server-deployment.yaml` | 52 | In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Medium | context | CWE-732: Incorrect Permission Assignment for Critical Resource | `cluster/addons/metrics-server/metrics-server-deployment.yaml` | 83 | In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Medium | context | CWE-250: Execution with Unnecessary Privileges | `cluster/addons/node-problem-detector/npd.yaml` | 49 | Container or pod is running in privileged mode. This grants the container the equivalent of root capabilities on the host machine. This can lead to container escapes, privilege escalation, and other security concerns. Remove the 'privileged' key to disable this capability. | Candidate | 0.33 |
| Medium | context | CWE-732: Incorrect Permission Assignment for Critical Resource | `cluster/addons/node-problem-detector/npd.yaml` | 55 | In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding the `allowPrivilegeEscalation` parameter to your the `securityContext`, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Medium | context | CWE-732: Incorrect Permission Assignment for Critical Resource | `cluster/addons/volumesnapshots/volume-snapshot-controller/volume-snapshot-controller-deployment.yaml` | 24 | In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Medium | context | CWE-20: Improper Input Validation | `cluster/common.sh` | 80 | The special variable IFS affects how splitting takes place when expanding unquoted variables. Don't set it globally. Prefer a dedicated utility such as 'cut' or 'awk' if you need to split input data. If you must use 'read', set IFS locally using e.g. 'IFS="," read -a my_array'. | Candidate | 0.33 |
| Medium | context | CWE-20: Improper Input Validation | `cluster/common.sh` | 87 | The special variable IFS affects how splitting takes place when expanding unquoted variables. Don't set it globally. Prefer a dedicated utility such as 'cut' or 'awk' if you need to split input data. If you must use 'read', set IFS locally using e.g. 'IFS="," read -a my_array'. | Candidate | 0.33 |
| Medium | context | CWE-406: Insufficient Control of Network Message Volume (Network Amplification) | `cluster/gce/manifests/kube-addon-manager.yaml` | 16 | Pod may use the node network namespace. This gives the pod access to the loopback device, services listening on localhost, and could be used to snoop on network activity of other pods on the same node. Remove the 'hostNetwork' key to disable this functionality. | Candidate | 0.33 |
| Medium | context | CWE-406: Insufficient Control of Network Message Volume (Network Amplification) | `cluster/images/etcd-version-monitor/etcd-version-monitor.yaml` | 7 | Pod may use the node network namespace. This gives the pod access to the loopback device, services listening on localhost, and could be used to snoop on network activity of other pods on the same node. Remove the 'hostNetwork' key to disable this functionality. | Candidate | 0.33 |
| Medium | context | CWE-732: Incorrect Permission Assignment for Critical Resource | `cluster/images/etcd-version-monitor/etcd-version-monitor.yaml` | 9 | In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Medium | context | CWE-732: Incorrect Permission Assignment for Critical Resource | `cluster/log-dump/logexporter-daemonset.yaml` | 38 | In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `cmd/kubeadm/app/cmd/join.go` | 25 | When working with web applications that involve rendering user-generated  content, it's important to properly escape any HTML content to prevent  Cross-Site Scripting (XSS) attacks. In Go, the `text/template` package does  not automatically escape HTML content, which can leave your application  vulnerable to these types of attacks. To mitigate this risk, it's  recommended to use the `html/template` package instead, which provides  built-in functionality for HTML escaping. By using `html/template` to render  your HTML content, you can help to ensure that your web application is more  secure and less susceptible to XSS vulnerabilities. | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `cmd/kubeadm/app/cmd/phases/init/showjoincommand.go` | 21 | When working with web applications that involve rendering user-generated  content, it's important to properly escape any HTML content to prevent  Cross-Site Scripting (XSS) attacks. In Go, the `text/template` package does  not automatically escape HTML content, which can leave your application  vulnerable to these types of attacks. To mitigate this risk, it's  recommended to use the `html/template` package instead, which provides  built-in functionality for HTML escaping. By using `html/template` to render  your HTML content, you can help to ensure that your web application is more  secure and less susceptible to XSS vulnerabilities. | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `cmd/kubeadm/app/cmd/phases/init/waitcontrolplane.go` | 22 | When working with web applications that involve rendering user-generated  content, it's important to properly escape any HTML content to prevent  Cross-Site Scripting (XSS) attacks. In Go, the `text/template` package does  not automatically escape HTML content, which can leave your application  vulnerable to these types of attacks. To mitigate this risk, it's  recommended to use the `html/template` package instead, which provides  built-in functionality for HTML escaping. By using `html/template` to render  your HTML content, you can help to ensure that your web application is more  secure and less susceptible to XSS vulnerabilities. | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `cmd/kubeadm/app/cmd/phases/join/preflight.go` | 22 | When working with web applications that involve rendering user-generated  content, it's important to properly escape any HTML content to prevent  Cross-Site Scripting (XSS) attacks. In Go, the `text/template` package does  not automatically escape HTML content, which can leave your application  vulnerable to these types of attacks. To mitigate this risk, it's  recommended to use the `html/template` package instead, which provides  built-in functionality for HTML escaping. By using `html/template` to render  your HTML content, you can help to ensure that your web application is more  secure and less susceptible to XSS vulnerabilities. | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `cmd/kubeadm/app/util/template.go` | 21 | When working with web applications that involve rendering user-generated  content, it's important to properly escape any HTML content to prevent  Cross-Site Scripting (XSS) attacks. In Go, the `text/template` package does  not automatically escape HTML content, which can leave your application  vulnerable to these types of attacks. To mitigate this risk, it's  recommended to use the `html/template` package instead, which provides  built-in functionality for HTML escaping. By using `html/template` to render  your HTML content, you can help to ensure that your web application is more  secure and less susceptible to XSS vulnerabilities. | Candidate | 0.33 |
| Medium | context | CWE-20: Improper Input Validation | `hack/cherry_pick_pull.sh` | 91 | The special variable IFS affects how splitting takes place when expanding unquoted variables. Don't set it globally. Prefer a dedicated utility such as 'cut' or 'awk' if you need to split input data. If you must use 'read', set IFS locally using e.g. 'IFS="," read -a my_array'. | Candidate | 0.33 |
| Medium | context | CWE-20: Improper Input Validation | `hack/lib/util.sh` | 657 | The special variable IFS affects how splitting takes place when expanding unquoted variables. Don't set it globally. Prefer a dedicated utility such as 'cut' or 'awk' if you need to split input data. If you must use 'read', set IFS locally using e.g. 'IFS="," read -a my_array'. | Candidate | 0.33 |
| Medium | context | CWE-20: Improper Input Validation | `hack/update-generated-protobuf-dockerized.sh` | 46 | The special variable IFS affects how splitting takes place when expanding unquoted variables. Don't set it globally. Prefer a dedicated utility such as 'cut' or 'awk' if you need to split input data. If you must use 'read', set IFS locally using e.g. 'IFS="," read -a my_array'. | Candidate | 0.33 |
| Medium | context | CWE-20: Improper Input Validation | `hack/verify-import-boss.sh` | 46 | The special variable IFS affects how splitting takes place when expanding unquoted variables. Don't set it globally. Prefer a dedicated utility such as 'cut' or 'awk' if you need to split input data. If you must use 'read', set IFS locally using e.g. 'IFS="," read -a my_array'. | Candidate | 0.33 |
| Medium | context | CWE-20: Improper Input Validation | `hack/verify-no-vendor-cycles.sh` | 32 | The special variable IFS affects how splitting takes place when expanding unquoted variables. Don't set it globally. Prefer a dedicated utility such as 'cut' or 'awk' if you need to split input data. If you must use 'read', set IFS locally using e.g. 'IFS="," read -a my_array'. | Candidate | 0.33 |
| Medium | context | CWE-20: Improper Input Validation | `hack/verify-shellcheck.sh` | 50 | The special variable IFS affects how splitting takes place when expanding unquoted variables. Don't set it globally. Prefer a dedicated utility such as 'cut' or 'awk' if you need to split input data. If you must use 'read', set IFS locally using e.g. 'IFS="," read -a my_array'. | Candidate | 0.33 |
| Medium | context | CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection') | `pkg/apis/core/fuzzer/fuzzer.go` | 324 | If an attacker can supply values that the application then uses to determine which method or field to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner. | Candidate | 0.33 |
| Medium | context | CWE-681: Incorrect Conversion between Numeric Types | `pkg/controller/deployment/util/deployment_util.go` | 393 | Downcasting or changing sign of an integer with `int32` method | Candidate | 0.33 |
| Medium | context | CWE-681: Incorrect Conversion between Numeric Types | `pkg/controller/deployment/util/deployment_util.go` | 820 | Downcasting or changing sign of an integer with `int32` method | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `pkg/controller/garbagecollector/dump.go` | 341 | Detected directly writing or similar in 'http.ResponseWriter.write()'. This bypasses HTML escaping that prevents cross-site scripting vulnerabilities. Instead, use the 'html/template' package and render data using 'template.Execute()'. | Candidate | 0.33 |
| Medium | context | CWE-681: Incorrect Conversion between Numeric Types | `pkg/controller/history/controller_history.go` | 119 | Downcasting or changing sign of an integer with `$CAST_METHOD` method | Candidate | 0.33 |
| Medium | context | CWE-681: Incorrect Conversion between Numeric Types | `pkg/controller/history/controller_history.go` | 126 | Downcasting or changing sign of an integer with `$CAST_METHOD` method | Candidate | 0.33 |
| Medium | context | CWE-681: Incorrect Conversion between Numeric Types | `pkg/controller/job/indexed_job_utils.go` | 444 | Downcasting or changing sign of an integer with `int32` method | Candidate | 0.33 |
| Medium | context | CWE-665: Improper Initialization | `pkg/quota/v1/evaluator/core/pods.go` | 130 | Iteration over a possibly empty map `missingSetResourceToContainerNames`. This is likely a bug or redundant code | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `pkg/routes/openidmetadata.go` | 100 | Detected directly writing or similar in 'http.ResponseWriter.write()'. This bypasses HTML escaping that prevents cross-site scripting vulnerabilities. Instead, use the 'html/template' package and render data using 'template.Execute()'. | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `pkg/routes/openidmetadata.go` | 110 | Detected directly writing or similar in 'http.ResponseWriter.write()'. This bypasses HTML escaping that prevents cross-site scripting vulnerabilities. Instead, use the 'html/template' package and render data using 'template.Execute()'. | Candidate | 0.33 |
| Medium | context | CWE-681: Incorrect Conversion between Numeric Types | `pkg/volume/fc/fc_util.go` | 177 | Downcasting or changing sign of an integer with `int32` method | Candidate | 0.33 |
| Medium | context | CWE-502: Deserialization of Untrusted Data | `staging/src/k8s.io/apiextensions-apiserver/pkg/apis/apiextensions/v1/conversion.go` | 60 | Deserializing into `interface{}` allows arbitrary data structures and types, which can lead to security vulnerabilities (CWE-502). Use a concrete struct type instead. | Candidate | 0.33 |
| Medium | context | CWE-502: Deserialization of Untrusted Data | `staging/src/k8s.io/apiextensions-apiserver/pkg/apis/apiextensions/v1beta1/conversion.go` | 59 | Deserializing into `interface{}` allows arbitrary data structures and types, which can lead to security vulnerabilities (CWE-502). Use a concrete struct type instead. | Candidate | 0.33 |
| Medium | context | CWE-681: Incorrect Conversion between Numeric Types | `staging/src/k8s.io/apimachinery/pkg/api/resource/suffix.go` | 190 | Downcasting or changing sign of an integer with `int32` method | Candidate | 0.33 |
| Medium | context | CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection') | `staging/src/k8s.io/apimachinery/pkg/runtime/helper.go` | 52 | If an attacker can supply values that the application then uses to determine which method or field to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner. | Candidate | 0.33 |
| Medium | context | CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection') | `staging/src/k8s.io/apimachinery/pkg/runtime/helper.go` | 71 | If an attacker can supply values that the application then uses to determine which method or field to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner. | Candidate | 0.33 |
| Medium | context | CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection') | `staging/src/k8s.io/apimachinery/pkg/runtime/helper.go` | 94 | If an attacker can supply values that the application then uses to determine which method or field to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner. | Candidate | 0.33 |
| Medium | context | CWE-732: Incorrect Permission Assignment for Critical Resource | `staging/src/k8s.io/apimachinery/pkg/util/managedfields/pod.yaml` | 49 | In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Medium | context | CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection') | `staging/src/k8s.io/apiserver/pkg/cel/value.go` | 243 | If an attacker can supply values that the application then uses to determine which method or field to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner. | Candidate | 0.33 |
| Medium | context | CWE-732: Incorrect Permission Assignment for Critical Resource | `staging/src/k8s.io/apiserver/pkg/endpoints/handlers/fieldmanager/pod.yaml` | 49 | In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `staging/src/k8s.io/apiserver/pkg/endpoints/handlers/responsewriters/writers.go` | 342 | Detected directly writing or similar in 'http.ResponseWriter.write()'. This bypasses HTML escaping that prevents cross-site scripting vulnerabilities. Instead, use the 'html/template' package and render data using 'template.Execute()'. | Candidate | 0.33 |
| Medium | context | CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection') | `staging/src/k8s.io/apiserver/pkg/endpoints/installer.go` | 1141 | If an attacker can supply values that the application then uses to determine which method or field to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner. | Candidate | 0.33 |
| Medium | context | CWE-681: Incorrect Conversion between Numeric Types | `staging/src/k8s.io/apiserver/pkg/storage/cacher/cacher.go` | 1277 | Downcasting or changing sign of an integer with `$CAST_METHOD` method | Candidate | 0.33 |
| Medium | context | CWE-732: Incorrect Permission Assignment for Critical Resource | `staging/src/k8s.io/cli-runtime/artifacts/guestbook/frontend-controller.yaml` | 14 | In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Medium | context | CWE-732: Incorrect Permission Assignment for Critical Resource | `staging/src/k8s.io/cli-runtime/artifacts/guestbook/redis-master-controller.yaml` | 19 | In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Medium | context | CWE-732: Incorrect Permission Assignment for Critical Resource | `staging/src/k8s.io/cli-runtime/artifacts/guestbook/redis-slave-controller.yaml` | 19 | In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Medium | context | CWE-732: Incorrect Permission Assignment for Critical Resource | `staging/src/k8s.io/cli-runtime/artifacts/kitten-rc.yaml` | 17 | In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Medium | context | CWE-732: Incorrect Permission Assignment for Critical Resource | `staging/src/k8s.io/cli-runtime/artifacts/kustomization/deployment.yaml` | 13 | In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Medium | context | CWE-732: Incorrect Permission Assignment for Critical Resource | `staging/src/k8s.io/cli-runtime/artifacts/oddly-named-file[x].yaml` | 9 | In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Medium | context | CWE-732: Incorrect Permission Assignment for Critical Resource | `staging/src/k8s.io/cli-runtime/artifacts/pod.yaml` | 10 | In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Medium | context | CWE-732: Incorrect Permission Assignment for Critical Resource | `staging/src/k8s.io/cli-runtime/artifacts/redis-master-controller.yaml` | 19 | In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `staging/src/k8s.io/cli-runtime/pkg/printers/template.go` | 24 | When working with web applications that involve rendering user-generated  content, it's important to properly escape any HTML content to prevent  Cross-Site Scripting (XSS) attacks. In Go, the `text/template` package does  not automatically escape HTML content, which can leave your application  vulnerable to these types of attacks. To mitigate this risk, it's  recommended to use the `html/template` package instead, which provides  built-in functionality for HTML escaping. By using `html/template` to render  your HTML content, you can help to ensure that your web application is more  secure and less susceptible to XSS vulnerabilities. | Candidate | 0.33 |
| Medium | context | CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection') | `staging/src/k8s.io/client-go/util/jsonpath/jsonpath.go` | 389 | If an attacker can supply values that the application then uses to determine which method or field to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner. | Candidate | 0.33 |
| Medium | context | CWE-20: Improper Input Validation | `staging/src/k8s.io/code-generator/generate-internal-groups.sh` | 102 | The special variable IFS affects how splitting takes place when expanding unquoted variables. Don't set it globally. Prefer a dedicated utility such as 'cut' or 'awk' if you need to split input data. If you must use 'read', set IFS locally using e.g. 'IFS="," read -a my_array'. | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `staging/src/k8s.io/component-base/configz/configz.go` | 123 | Detected directly writing or similar in 'http.ResponseWriter.write()'. This bypasses HTML escaping that prevents cross-site scripting vulnerabilities. Instead, use the 'html/template' package and render data using 'template.Execute()'. | Candidate | 0.33 |
| Medium | context | CWE-681: Incorrect Conversion between Numeric Types | `staging/src/k8s.io/csi-translation-lib/plugins/aws_ebs.go` | 185 | Downcasting or changing sign of an integer with `int32` method | Candidate | 0.33 |
| Medium | context | CWE-681: Incorrect Conversion between Numeric Types | `staging/src/k8s.io/csi-translation-lib/plugins/gce_pd.go` | 287 | Downcasting or changing sign of an integer with `int32` method | Candidate | 0.33 |
| Medium | context | CWE-665: Improper Initialization | `staging/src/k8s.io/dynamic-resource-allocation/controller/controller.go` | 592 | Variable `claim` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference | Candidate | 0.33 |
| Medium | context | CWE-406: Insufficient Control of Network Message Volume (Network Amplification) | `staging/src/k8s.io/kms/internal/plugins/mock/kms.yaml` | 10 | Pod may use the node network namespace. This gives the pod access to the loopback device, services listening on localhost, and could be used to snoop on network activity of other pods on the same node. Remove the 'hostNetwork' key to disable this functionality. | Candidate | 0.33 |
| Medium | context | CWE-732: Incorrect Permission Assignment for Critical Resource | `staging/src/k8s.io/kms/internal/plugins/mock/kms.yaml` | 12 | In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Medium | context | CWE-406: Insufficient Control of Network Message Volume (Network Amplification) | `staging/src/k8s.io/kube-aggregator/artifacts/hostpath-pods/insecure-etcd-pod.yaml` | 7 | Pod may use the node network namespace. This gives the pod access to the loopback device, services listening on localhost, and could be used to snoop on network activity of other pods on the same node. Remove the 'hostNetwork' key to disable this functionality. | Candidate | 0.33 |
| Medium | context | CWE-732: Incorrect Permission Assignment for Critical Resource | `staging/src/k8s.io/kube-aggregator/artifacts/hostpath-pods/insecure-etcd-pod.yaml` | 9 | In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Medium | context | CWE-732: Incorrect Permission Assignment for Critical Resource | `staging/src/k8s.io/kube-aggregator/artifacts/self-contained/etcd-pod.yaml` | 17 | In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Medium | context | CWE-732: Incorrect Permission Assignment for Critical Resource | `staging/src/k8s.io/kube-aggregator/artifacts/self-contained/kubernetes-discover-pod.yaml` | 17 | In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Medium | context | CWE-400: Uncontrolled Resource Consumption | `staging/src/k8s.io/kubectl/pkg/cmd/cp/cp.go` | 544 | Detected a possible denial-of-service via a zip bomb attack. By limiting the max bytes read, you can mitigate this attack. `io.CopyN()` can specify a size. | Candidate | 0.33 |
| Medium | context | CWE-681: Incorrect Conversion between Numeric Types | `staging/src/k8s.io/kubectl/pkg/cmd/create/create_service.go` | 400 | Downcasting or changing sign of an integer with `int32` method | Candidate | 0.33 |
| Medium | context | CWE-681: Incorrect Conversion between Numeric Types | `staging/src/k8s.io/kubectl/pkg/cmd/portforward/portforward.go` | 167 | Downcasting or changing sign of an integer with `int32` method | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `staging/src/k8s.io/kubectl/pkg/explain/v2/funcs.go` | 26 | When working with web applications that involve rendering user-generated  content, it's important to properly escape any HTML content to prevent  Cross-Site Scripting (XSS) attacks. In Go, the `text/template` package does  not automatically escape HTML content, which can leave your application  vulnerable to these types of attacks. To mitigate this risk, it's  recommended to use the `html/template` package instead, which provides  built-in functionality for HTML escaping. By using `html/template` to render  your HTML content, you can help to ensure that your web application is more  secure and less susceptible to XSS vulnerabilities. | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `staging/src/k8s.io/kubectl/pkg/explain/v2/generator.go` | 22 | When working with web applications that involve rendering user-generated  content, it's important to properly escape any HTML content to prevent  Cross-Site Scripting (XSS) attacks. In Go, the `text/template` package does  not automatically escape HTML content, which can leave your application  vulnerable to these types of attacks. To mitigate this risk, it's  recommended to use the `html/template` package instead, which provides  built-in functionality for HTML escaping. By using `html/template` to render  your HTML content, you can help to ensure that your web application is more  secure and less susceptible to XSS vulnerabilities. | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `staging/src/k8s.io/kubectl/pkg/explain/v2/templates/plaintext.tmpl` | 112 | Detected template variable interpolation in an HTML tag. This is potentially vulnerable to cross-site scripting (XSS) attacks because a malicious actor has control over HTML but without the need to use escaped characters. Use explicit tags instead. | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `staging/src/k8s.io/kubectl/pkg/explain/v2/templates/plaintext.tmpl` | 204 | Detected template variable interpolation in an HTML tag. This is potentially vulnerable to cross-site scripting (XSS) attacks because a malicious actor has control over HTML but without the need to use escaped characters. Use explicit tags instead. | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `staging/src/k8s.io/kubectl/pkg/util/templates/templater.go` | 23 | When working with web applications that involve rendering user-generated  content, it's important to properly escape any HTML content to prevent  Cross-Site Scripting (XSS) attacks. In Go, the `text/template` package does  not automatically escape HTML content, which can leave your application  vulnerable to these types of attacks. To mitigate this risk, it's  recommended to use the `html/template` package instead, which provides  built-in functionality for HTML escaping. By using `html/template` to render  your HTML content, you can help to ensure that your web application is more  secure and less susceptible to XSS vulnerabilities. | Candidate | 0.33 |
| Medium | context | CWE-502: Deserialization of Untrusted Data | `staging/src/k8s.io/kubectl/pkg/validation/validation.go` | 94 | Deserializing into `interface{}` allows arbitrary data structures and types, which can lead to security vulnerabilities (CWE-502). Use a concrete struct type instead. | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `staging/src/k8s.io/kubelet/pkg/cri/streaming/errors.go` | 49 | Detected directly writing or similar in 'http.ResponseWriter.write()'. This bypasses HTML escaping that prevents cross-site scripting vulnerabilities. Instead, use the 'html/template' package and render data using 'template.Execute()'. | Candidate | 0.33 |
| Medium | context | CWE-681: Incorrect Conversion between Numeric Types | `staging/src/k8s.io/legacy-cloud-providers/azure/azure_loadbalancer.go` | 892 | Downcasting or changing sign of an integer with `int32` method | Candidate | 0.33 |
| Medium | context | CWE-665: Improper Initialization | `staging/src/k8s.io/legacy-cloud-providers/vsphere/vsphere.go` | 1159 | Variable `nodeInfo` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference | Candidate | 0.33 |
| Medium | context | CWE-665: Improper Initialization | `staging/src/k8s.io/legacy-cloud-providers/vsphere/vsphere_util.go` | 627 | Variable `nodeInfo` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference | Candidate | 0.33 |
| Low | context | CWE-250: Execution with Unnecessary Privileges | `cluster/addons/calico-policy-controller/calico-node-daemonset.yaml` | 19 | When running containers in Kubernetes, it's important to ensure that they  are properly secured to prevent privilege escalation attacks.  One potential vulnerability is when a container is allowed to run  applications as the root user, which could allow an attacker to gain  access to sensitive resources. To mitigate this risk, it's recommended to  add a `securityContext` to the container, with the parameter `runAsNonRoot`  set to `true`. This will ensure that the container runs as a non-root user,  limiting the damage that could be caused by any potential attacks. By  adding a `securityContext` to the container in your Kubernetes pod, you can  help to ensure that your containerized applications are more secure and  less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Low | context | CWE-250: Execution with Unnecessary Privileges | `cluster/addons/calico-policy-controller/calico-node-vertical-autoscaler-deployment.yaml` | 18 | When running containers in Kubernetes, it's important to ensure that they  are properly secured to prevent privilege escalation attacks.  One potential vulnerability is when a container is allowed to run  applications as the root user, which could allow an attacker to gain  access to sensitive resources. To mitigate this risk, it's recommended to  add a `securityContext` to the container, with the parameter `runAsNonRoot`  set to `true`. This will ensure that the container runs as a non-root user,  limiting the damage that could be caused by any potential attacks. By  adding a `securityContext` to the container in your Kubernetes pod, you can  help to ensure that your containerized applications are more secure and  less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Low | context | CWE-250: Execution with Unnecessary Privileges | `cluster/addons/calico-policy-controller/typha-deployment.yaml` | 18 | When running containers in Kubernetes, it's important to ensure that they  are properly secured to prevent privilege escalation attacks.  One potential vulnerability is when a container is allowed to run  applications as the root user, which could allow an attacker to gain  access to sensitive resources. To mitigate this risk, it's recommended to  add a `securityContext` to the container, with the parameter `runAsNonRoot`  set to `true`. This will ensure that the container runs as a non-root user,  limiting the damage that could be caused by any potential attacks. By  adding a `securityContext` to the container in your Kubernetes pod, you can  help to ensure that your containerized applications are more secure and  less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Low | context | CWE-250: Execution with Unnecessary Privileges | `cluster/addons/calico-policy-controller/typha-vertical-autoscaler-deployment.yaml` | 18 | When running containers in Kubernetes, it's important to ensure that they  are properly secured to prevent privilege escalation attacks.  One potential vulnerability is when a container is allowed to run  applications as the root user, which could allow an attacker to gain  access to sensitive resources. To mitigate this risk, it's recommended to  add a `securityContext` to the container, with the parameter `runAsNonRoot`  set to `true`. This will ensure that the container runs as a non-root user,  limiting the damage that could be caused by any potential attacks. By  adding a `securityContext` to the container in your Kubernetes pod, you can  help to ensure that your containerized applications are more secure and  less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Low | context | CWE-250: Execution with Unnecessary Privileges | `cluster/addons/device-plugins/nvidia-gpu/daemonset.yaml` | 17 | When running containers in Kubernetes, it's important to ensure that they  are properly secured to prevent privilege escalation attacks.  One potential vulnerability is when a container is allowed to run  applications as the root user, which could allow an attacker to gain  access to sensitive resources. To mitigate this risk, it's recommended to  add a `securityContext` to the container, with the parameter `runAsNonRoot`  set to `true`. This will ensure that the container runs as a non-root user,  limiting the damage that could be caused by any potential attacks. By  adding a `securityContext` to the container in your Kubernetes pod, you can  help to ensure that your containerized applications are more secure and  less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Low | context | CWE-250: Execution with Unnecessary Privileges | `cluster/addons/dns/nodelocaldns/nodelocaldns.yaml` | 127 | When running containers in Kubernetes, it's important to ensure that they  are properly secured to prevent privilege escalation attacks.  One potential vulnerability is when a container is allowed to run  applications as the root user, which could allow an attacker to gain  access to sensitive resources. To mitigate this risk, it's recommended to  add a `securityContext` to the container, with the parameter `runAsNonRoot`  set to `true`. This will ensure that the container runs as a non-root user,  limiting the damage that could be caused by any potential attacks. By  adding a `securityContext` to the container in your Kubernetes pod, you can  help to ensure that your containerized applications are more secure and  less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Low | context | CWE-250: Execution with Unnecessary Privileges | `cluster/addons/fluentd-gcp/event-exporter.yaml` | 50 | When running containers in Kubernetes, it's important to ensure that they  are properly secured to prevent privilege escalation attacks.  One potential vulnerability is when a container is allowed to run  applications as the root user, which could allow an attacker to gain  access to sensitive resources. To mitigate this risk, it's recommended to  add a `securityContext` to the container, with the parameter `runAsNonRoot`  set to `true`. This will ensure that the container runs as a non-root user,  limiting the damage that could be caused by any potential attacks. By  adding a `securityContext` to the container in your Kubernetes pod, you can  help to ensure that your containerized applications are more secure and  less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Low | context | CWE-250: Execution with Unnecessary Privileges | `cluster/addons/fluentd-gcp/scaler-deployment.yaml` | 18 | When running containers in Kubernetes, it's important to ensure that they  are properly secured to prevent privilege escalation attacks.  One potential vulnerability is when a container is allowed to run  applications as the root user, which could allow an attacker to gain  access to sensitive resources. To mitigate this risk, it's recommended to  add a `securityContext` to the container, with the parameter `runAsNonRoot`  set to `true`. This will ensure that the container runs as a non-root user,  limiting the damage that could be caused by any potential attacks. By  adding a `securityContext` to the container in your Kubernetes pod, you can  help to ensure that your containerized applications are more secure and  less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Low | context | CWE-250: Execution with Unnecessary Privileges | `cluster/addons/ip-masq-agent/ip-masq-agent.yaml` | 26 | When running containers in Kubernetes, it's important to ensure that they  are properly secured to prevent privilege escalation attacks.  One potential vulnerability is when a container is allowed to run  applications as the root user, which could allow an attacker to gain  access to sensitive resources. To mitigate this risk, it's recommended to  add a `securityContext` to the container, with the parameter `runAsNonRoot`  set to `true`. This will ensure that the container runs as a non-root user,  limiting the damage that could be caused by any potential attacks. By  adding a `securityContext` to the container in your Kubernetes pod, you can  help to ensure that your containerized applications are more secure and  less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Low | context | CWE-250: Execution with Unnecessary Privileges | `cluster/addons/metadata-proxy/gce/metadata-proxy.yaml` | 34 | When running containers in Kubernetes, it's important to ensure that they  are properly secured to prevent privilege escalation attacks.  One potential vulnerability is when a container is allowed to run  applications as the root user, which could allow an attacker to gain  access to sensitive resources. To mitigate this risk, it's recommended to  add a `securityContext` to the container, with the parameter `runAsNonRoot`  set to `true`. This will ensure that the container runs as a non-root user,  limiting the damage that could be caused by any potential attacks. By  adding a `securityContext` to the container in your Kubernetes pod, you can  help to ensure that your containerized applications are more secure and  less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Medium | context | CWE-319: Cleartext Transmission of Sensitive Information | `cluster/addons/metrics-server/metrics-apiservice.yaml` | 8 | Service is disabling TLS certificate verification when communicating with the server. This makes your HTTPS connections insecure. Remove the 'insecureSkipTLSVerify: true' key to secure communication. | Candidate | 0.33 |
| Low | context | CWE-250: Execution with Unnecessary Privileges | `cluster/addons/node-problem-detector/npd.yaml` | 47 | When running containers in Kubernetes, it's important to ensure that they  are properly secured to prevent privilege escalation attacks.  One potential vulnerability is when a container is allowed to run  applications as the root user, which could allow an attacker to gain  access to sensitive resources. To mitigate this risk, it's recommended to  add a `securityContext` to the container, with the parameter `runAsNonRoot`  set to `true`. This will ensure that the container runs as a non-root user,  limiting the damage that could be caused by any potential attacks. By  adding a `securityContext` to the container in your Kubernetes pod, you can  help to ensure that your containerized applications are more secure and  less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Low | context | CWE-250: Execution with Unnecessary Privileges | `cluster/addons/volumesnapshots/volume-snapshot-controller/volume-snapshot-controller-deployment.yaml` | 21 | When running containers in Kubernetes, it's important to ensure that they  are properly secured to prevent privilege escalation attacks.  One potential vulnerability is when a container is allowed to run  applications as the root user, which could allow an attacker to gain  access to sensitive resources. To mitigate this risk, it's recommended to  add a `securityContext` to the container, with the parameter `runAsNonRoot`  set to `true`. This will ensure that the container runs as a non-root user,  limiting the damage that could be caused by any potential attacks. By  adding a `securityContext` to the container in your Kubernetes pod, you can  help to ensure that your containerized applications are more secure and  less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Medium | context | CWE-319: Cleartext Transmission of Sensitive Information | `cluster/images/etcd-version-monitor/etcd-version-monitor.go` | 403 | Found an HTTP server without TLS. Use 'http.ListenAndServeTLS' instead. See https://golang.org/pkg/net/http/#ListenAndServeTLS for more information. | Candidate | 0.33 |
| Low | context | CWE-250: Execution with Unnecessary Privileges | `cluster/images/etcd-version-monitor/etcd-version-monitor.yaml` | 6 | When running containers in Kubernetes, it's important to ensure that they  are properly secured to prevent privilege escalation attacks.  One potential vulnerability is when a container is allowed to run  applications as the root user, which could allow an attacker to gain  access to sensitive resources. To mitigate this risk, it's recommended to  add a `securityContext` to the container, with the parameter `runAsNonRoot`  set to `true`. This will ensure that the container runs as a non-root user,  limiting the damage that could be caused by any potential attacks. By  adding a `securityContext` to the container in your Kubernetes pod, you can  help to ensure that your containerized applications are more secure and  less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Low | context | CWE-250: Execution with Unnecessary Privileges | `cluster/log-dump/logexporter-daemonset.yaml` | 36 | When running containers in Kubernetes, it's important to ensure that they  are properly secured to prevent privilege escalation attacks.  One potential vulnerability is when a container is allowed to run  applications as the root user, which could allow an attacker to gain  access to sensitive resources. To mitigate this risk, it's recommended to  add a `securityContext` to the container, with the parameter `runAsNonRoot`  set to `true`. This will ensure that the container runs as a non-root user,  limiting the damage that could be caused by any potential attacks. By  adding a `securityContext` to the container in your Kubernetes pod, you can  help to ensure that your containerized applications are more secure and  less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Medium | context | CWE-327: Use of a Broken or Risky Cryptographic Algorithm | `cmd/kube-apiserver/app/server.go` | 201 | `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3. | Candidate | 0.33 |
| Medium | context | CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG) | `cmd/kube-controller-manager/app/controllermanager.go` | 25 | Do not use `math/rand`. Use `crypto/rand` instead. | Candidate | 0.33 |
| Medium | context | CWE-319: Cleartext Transmission of Sensitive Information | `cmd/kube-proxy/app/server.go` | 827 | Found an HTTP server without TLS. Use 'http.ListenAndServeTLS' instead. See https://golang.org/pkg/net/http/#ListenAndServeTLS for more information. | Candidate | 0.33 |
| Medium | context | CWE-327: Use of a Broken or Risky Cryptographic Algorithm | `cmd/kubeadm/app/preflight/checks.go` | 745 | `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3. | Candidate | 0.33 |
| Medium | context | CWE-327: Use of a Broken or Risky Cryptographic Algorithm | `cmd/kubeadm/app/preflight/checks.go` | 762 | `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3. | Candidate | 0.33 |
| Medium | context | Weak Cryptography | `cmd/kubeadm/app/util/staticpod/utils.go` | 21 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | CWE-328: Use of Weak Hash | `cmd/kubeadm/app/util/staticpod/utils.go` | 365 | Detected MD5 hash algorithm which is considered insecure. MD5 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead. | Candidate | 0.33 |
| Medium | context | CWE-319: Cleartext Transmission of Sensitive Information | `cmd/kubelet/app/server.go` | 850 | Found an HTTP server without TLS. Use 'http.ListenAndServeTLS' instead. See https://golang.org/pkg/net/http/#ListenAndServeTLS for more information. | Candidate | 0.33 |
| Medium | context | Weak Cryptography | `hack/lib/util.sh` | 824 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `pkg/api/v1/endpoints/util.go` | 21 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | CWE-328: Use of Weak Hash | `pkg/api/v1/endpoints/util.go` | 157 | Detected MD5 hash algorithm which is considered insecure. MD5 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead. | Candidate | 0.33 |
| Medium | context | CWE-328: Use of Weak Hash | `pkg/api/v1/endpoints/util.go` | 213 | Detected MD5 hash algorithm which is considered insecure. MD5 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead. | Candidate | 0.33 |
| Medium | context | CWE-328: Use of Weak Hash | `pkg/api/v1/endpoints/util.go` | 232 | Detected MD5 hash algorithm which is considered insecure. MD5 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead. | Candidate | 0.33 |
| Medium | context | CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG) | `pkg/controller/nodeipam/ipam/cloud_cidr_allocator.go` | 25 | Do not use `math/rand`. Use `crypto/rand` instead. | Candidate | 0.33 |
| Medium | context | CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG) | `pkg/kubelet/apis/config/fuzzer/fuzzer.go` | 20 | Do not use `math/rand`. Use `crypto/rand` instead. | Candidate | 0.33 |
| Medium | context | CWE-327: Use of a Broken or Risky Cryptographic Algorithm | `pkg/kubelet/certificate/transport.go` | 88 | `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3. | Candidate | 0.33 |
| Medium | context | Weak Cryptography | `pkg/kubelet/config/common.go` | 20 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | CWE-328: Use of Weak Hash | `pkg/kubelet/config/common.go` | 58 | Detected MD5 hash algorithm which is considered insecure. MD5 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead. | Candidate | 0.33 |
| Medium | context | CWE-327: Use of a Broken or Risky Cryptographic Algorithm | `pkg/kubelet/kubelet.go` | 499 | `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3. | Candidate | 0.33 |
| Medium | context | CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG) | `pkg/kubelet/kuberuntime/kuberuntime_container.go` | 24 | Do not use `math/rand`. Use `crypto/rand` instead. | Candidate | 0.33 |
| Medium | context | CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG) | `pkg/kubelet/prober/worker.go` | 21 | Do not use `math/rand`. Use `crypto/rand` instead. | Candidate | 0.33 |
| Medium | context | CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG) | `pkg/kubelet/token/token_manager.go` | 25 | Do not use `math/rand`. Use `crypto/rand` instead. | Candidate | 0.33 |
| Medium | context | CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG) | `pkg/kubemark/controller.go` | 22 | Do not use `math/rand`. Use `crypto/rand` instead. | Candidate | 0.33 |
| Medium | context | CWE-327: Use of a Broken or Risky Cryptographic Algorithm | `pkg/probe/http/http.go` | 41 | `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3. | Candidate | 0.33 |
| Medium | context | Weak Cryptography | `pkg/proxy/winkernel/hns.go` | 23 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | CWE-328: Use of Weak Hash | `pkg/proxy/winkernel/hns.go` | 446 | Detected SHA1 hash algorithm which is considered insecure. SHA1 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead. | Candidate | 0.33 |
| Medium | context | CWE-327: Use of a Broken or Risky Cryptographic Algorithm | `pkg/registry/core/rest/storage_core.go` | 462 | `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3. | Candidate | 0.33 |
| Medium | context | CWE-327: Use of a Broken or Risky Cryptographic Algorithm | `pkg/registry/core/rest/storage_core.go` | 463 | `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3. | Candidate | 0.33 |
| Medium | context | CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG) | `pkg/registry/core/service/allocator/bitmap.go` | 23 | Do not use `math/rand`. Use `crypto/rand` instead. | Candidate | 0.33 |
| Medium | context | CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG) | `pkg/registry/core/service/ipallocator/ipallocator.go` | 24 | Do not use `math/rand`. Use `crypto/rand` instead. | Candidate | 0.33 |
| Medium | context | CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG) | `pkg/registry/core/service/storage/storage.go` | 22 | Do not use `math/rand`. Use `crypto/rand` instead. | Candidate | 0.33 |
| Medium | context | CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG) | `pkg/scheduler/framework/plugins/defaultpreemption/default_preemption.go` | 22 | Do not use `math/rand`. Use `crypto/rand` instead. | Candidate | 0.33 |
| Medium | context | CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG) | `pkg/scheduler/internal/queue/scheduling_queue.go` | 33 | Do not use `math/rand`. Use `crypto/rand` instead. | Candidate | 0.33 |
| Medium | context | CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG) | `pkg/scheduler/schedule_one.go` | 24 | Do not use `math/rand`. Use `crypto/rand` instead. | Candidate | 0.33 |
| Medium | context | Weak Cryptography | `pkg/volume/util/attach_limit.go` | 20 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | CWE-328: Use of Weak Hash | `pkg/volume/util/attach_limit.go` | 63 | Detected SHA1 hash algorithm which is considered insecure. SHA1 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead. | Candidate | 0.33 |
| Medium | context | CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG) | `plugin/pkg/admission/serviceaccount/admission.go` | 23 | Do not use `math/rand`. Use `crypto/rand` instead. | Candidate | 0.33 |
| Medium | context | CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG) | `staging/src/k8s.io/apimachinery/pkg/api/apitesting/fuzzer/fuzzer.go` | 20 | Do not use `math/rand`. Use `crypto/rand` instead. | Candidate | 0.33 |
| Medium | context | CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG) | `staging/src/k8s.io/apimachinery/pkg/api/apitesting/roundtrip/roundtrip.go` | 22 | Do not use `math/rand`. Use `crypto/rand` instead. | Candidate | 0.33 |
| Medium | context | CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG) | `staging/src/k8s.io/apimachinery/pkg/apis/meta/fuzzer/fuzzer.go` | 21 | Do not use `math/rand`. Use `crypto/rand` instead. | Candidate | 0.33 |
| Medium | context | CWE-327: Use of a Broken or Risky Cryptographic Algorithm | `staging/src/k8s.io/apimachinery/pkg/util/httpstream/spdy/roundtripper.go` | 260 | `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3. | Candidate | 0.33 |
| Medium | context | CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG) | `staging/src/k8s.io/apimachinery/pkg/util/managedfields/internal/skipnonapplied.go` | 21 | Do not use `math/rand`. Use `crypto/rand` instead. | Candidate | 0.33 |
| Medium | context | CWE-327: Use of a Broken or Risky Cryptographic Algorithm | `staging/src/k8s.io/apimachinery/pkg/util/proxy/dial.go` | 70 | `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3. | Candidate | 0.33 |
| Medium | context | CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG) | `staging/src/k8s.io/apimachinery/pkg/util/rand/rand.go` | 21 | Do not use `math/rand`. Use `crypto/rand` instead. | Candidate | 0.33 |
| Medium | context | CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG) | `staging/src/k8s.io/apimachinery/pkg/util/wait/wait.go` | 21 | Do not use `math/rand`. Use `crypto/rand` instead. | Candidate | 0.33 |
| Medium | context | CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG) | `staging/src/k8s.io/apiserver/pkg/endpoints/handlers/get.go` | 22 | Do not use `math/rand`. Use `crypto/rand` instead. | Candidate | 0.33 |
| Medium | context | CWE-327: Use of a Broken or Risky Cryptographic Algorithm | `staging/src/k8s.io/apiserver/pkg/server/egressselector/egress_selector.go` | 292 | `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3. | Candidate | 0.33 |
| Medium | context | CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG) | `staging/src/k8s.io/apiserver/pkg/server/filters/goaway.go` | 20 | Do not use `math/rand`. Use `crypto/rand` instead. | Candidate | 0.33 |
| Medium | context | CWE-327: Use of a Broken or Risky Cryptographic Algorithm | `staging/src/k8s.io/apiserver/pkg/server/storage/storage_factory.go` | 328 | `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3. | Candidate | 0.33 |
| Medium | context | CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG) | `staging/src/k8s.io/apiserver/pkg/storage/etcd3/preflight/checks.go` | 21 | Do not use `math/rand`. Use `crypto/rand` instead. | Candidate | 0.33 |
| Medium | context | CWE-200: Exposure of Sensitive Information to an Unauthorized Actor | `staging/src/k8s.io/apiserver/pkg/storage/etcd3/testserver/test_server.go` | 39 | Detected a network listener listening on 0.0.0.0 or an empty string. This could unexpectedly expose the server publicly as it binds to all available interfaces. Instead, specify another IP address that is not 0.0.0.0 nor the empty string. | Candidate | 0.33 |
| Medium | context | CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG) | `staging/src/k8s.io/apiserver/pkg/storage/storagebackend/factory/etcd3.go` | 23 | Do not use `math/rand`. Use `crypto/rand` instead. | Candidate | 0.33 |
| Medium | context | CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG) | `staging/src/k8s.io/apiserver/pkg/util/flowcontrol/apf_controller.go` | 26 | Do not use `math/rand`. Use `crypto/rand` instead. | Candidate | 0.33 |
| Medium | context | CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG) | `staging/src/k8s.io/apiserver/pkg/util/peerproxy/peerproxy_handler.go` | 23 | Do not use `math/rand`. Use `crypto/rand` instead. | Candidate | 0.33 |
| Medium | context | CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG) | `staging/src/k8s.io/apiserver/pkg/util/proxy/proxy.go` | 22 | Do not use `math/rand`. Use `crypto/rand` instead. | Candidate | 0.33 |
| Medium | context | CWE-327: Use of a Broken or Risky Cryptographic Algorithm | `staging/src/k8s.io/apiserver/plugin/pkg/authenticator/token/oidc/oidc.go` | 290 | `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3. | Candidate | 0.33 |
| Low | context | CWE-250: Execution with Unnecessary Privileges | `staging/src/k8s.io/cli-runtime/artifacts/guestbook/frontend-controller.yaml` | 12 | When running containers in Kubernetes, it's important to ensure that they  are properly secured to prevent privilege escalation attacks.  One potential vulnerability is when a container is allowed to run  applications as the root user, which could allow an attacker to gain  access to sensitive resources. To mitigate this risk, it's recommended to  add a `securityContext` to the container, with the parameter `runAsNonRoot`  set to `true`. This will ensure that the container runs as a non-root user,  limiting the damage that could be caused by any potential attacks. By  adding a `securityContext` to the container in your Kubernetes pod, you can  help to ensure that your containerized applications are more secure and  less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Low | context | CWE-250: Execution with Unnecessary Privileges | `staging/src/k8s.io/cli-runtime/artifacts/guestbook/redis-master-controller.yaml` | 17 | When running containers in Kubernetes, it's important to ensure that they  are properly secured to prevent privilege escalation attacks.  One potential vulnerability is when a container is allowed to run  applications as the root user, which could allow an attacker to gain  access to sensitive resources. To mitigate this risk, it's recommended to  add a `securityContext` to the container, with the parameter `runAsNonRoot`  set to `true`. This will ensure that the container runs as a non-root user,  limiting the damage that could be caused by any potential attacks. By  adding a `securityContext` to the container in your Kubernetes pod, you can  help to ensure that your containerized applications are more secure and  less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Low | context | CWE-250: Execution with Unnecessary Privileges | `staging/src/k8s.io/cli-runtime/artifacts/guestbook/redis-slave-controller.yaml` | 17 | When running containers in Kubernetes, it's important to ensure that they  are properly secured to prevent privilege escalation attacks.  One potential vulnerability is when a container is allowed to run  applications as the root user, which could allow an attacker to gain  access to sensitive resources. To mitigate this risk, it's recommended to  add a `securityContext` to the container, with the parameter `runAsNonRoot`  set to `true`. This will ensure that the container runs as a non-root user,  limiting the damage that could be caused by any potential attacks. By  adding a `securityContext` to the container in your Kubernetes pod, you can  help to ensure that your containerized applications are more secure and  less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Low | context | CWE-250: Execution with Unnecessary Privileges | `staging/src/k8s.io/cli-runtime/artifacts/kitten-rc.yaml` | 14 | When running containers in Kubernetes, it's important to ensure that they  are properly secured to prevent privilege escalation attacks.  One potential vulnerability is when a container is allowed to run  applications as the root user, which could allow an attacker to gain  access to sensitive resources. To mitigate this risk, it's recommended to  add a `securityContext` to the container, with the parameter `runAsNonRoot`  set to `true`. This will ensure that the container runs as a non-root user,  limiting the damage that could be caused by any potential attacks. By  adding a `securityContext` to the container in your Kubernetes pod, you can  help to ensure that your containerized applications are more secure and  less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Low | context | CWE-250: Execution with Unnecessary Privileges | `staging/src/k8s.io/cli-runtime/artifacts/kustomization/deployment.yaml` | 11 | When running containers in Kubernetes, it's important to ensure that they  are properly secured to prevent privilege escalation attacks.  One potential vulnerability is when a container is allowed to run  applications as the root user, which could allow an attacker to gain  access to sensitive resources. To mitigate this risk, it's recommended to  add a `securityContext` to the container, with the parameter `runAsNonRoot`  set to `true`. This will ensure that the container runs as a non-root user,  limiting the damage that could be caused by any potential attacks. By  adding a `securityContext` to the container in your Kubernetes pod, you can  help to ensure that your containerized applications are more secure and  less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Low | context | CWE-250: Execution with Unnecessary Privileges | `staging/src/k8s.io/cli-runtime/artifacts/oddly-named-file[x].yaml` | 7 | When running containers in Kubernetes, it's important to ensure that they  are properly secured to prevent privilege escalation attacks.  One potential vulnerability is when a container is allowed to run  applications as the root user, which could allow an attacker to gain  access to sensitive resources. To mitigate this risk, it's recommended to  add a `securityContext` to the container, with the parameter `runAsNonRoot`  set to `true`. This will ensure that the container runs as a non-root user,  limiting the damage that could be caused by any potential attacks. By  adding a `securityContext` to the container in your Kubernetes pod, you can  help to ensure that your containerized applications are more secure and  less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Low | context | CWE-250: Execution with Unnecessary Privileges | `staging/src/k8s.io/cli-runtime/artifacts/pod.yaml` | 8 | When running containers in Kubernetes, it's important to ensure that they  are properly secured to prevent privilege escalation attacks.  One potential vulnerability is when a container is allowed to run  applications as the root user, which could allow an attacker to gain  access to sensitive resources. To mitigate this risk, it's recommended to  add a `securityContext` to the container, with the parameter `runAsNonRoot`  set to `true`. This will ensure that the container runs as a non-root user,  limiting the damage that could be caused by any potential attacks. By  adding a `securityContext` to the container in your Kubernetes pod, you can  help to ensure that your containerized applications are more secure and  less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Low | context | CWE-250: Execution with Unnecessary Privileges | `staging/src/k8s.io/cli-runtime/artifacts/redis-master-controller.yaml` | 17 | When running containers in Kubernetes, it's important to ensure that they  are properly secured to prevent privilege escalation attacks.  One potential vulnerability is when a container is allowed to run  applications as the root user, which could allow an attacker to gain  access to sensitive resources. To mitigate this risk, it's recommended to  add a `securityContext` to the container, with the parameter `runAsNonRoot`  set to `true`. This will ensure that the container runs as a non-root user,  limiting the damage that could be caused by any potential attacks. By  adding a `securityContext` to the container in your Kubernetes pod, you can  help to ensure that your containerized applications are more secure and  less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Medium | context | CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG) | `staging/src/k8s.io/client-go/tools/cache/reflector.go` | 24 | Do not use `math/rand`. Use `crypto/rand` instead. | Candidate | 0.33 |
| Medium | context | CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG) | `staging/src/k8s.io/client-go/tools/record/event.go` | 22 | Do not use `math/rand`. Use `crypto/rand` instead. | Candidate | 0.33 |
| Medium | context | CWE-327: Use of a Broken or Risky Cryptographic Algorithm | `staging/src/k8s.io/client-go/util/cert/server_inspection.go` | 32 | `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3. | Candidate | 0.33 |
| Medium | context | CWE-327: Use of a Broken or Risky Cryptographic Algorithm | `staging/src/k8s.io/client-go/util/cert/server_inspection.go` | 66 | `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3. | Candidate | 0.33 |
| Medium | context | CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG) | `staging/src/k8s.io/client-go/util/flowcontrol/backoff.go` | 20 | Do not use `math/rand`. Use `crypto/rand` instead. | Candidate | 0.33 |
| Medium | context | CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG) | `staging/src/k8s.io/cloud-provider/app/controllermanager.go` | 23 | Do not use `math/rand`. Use `crypto/rand` instead. | Candidate | 0.33 |
| Medium | context | CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG) | `staging/src/k8s.io/cloud-provider/options/options.go` | 21 | Do not use `math/rand`. Use `crypto/rand` instead. | Candidate | 0.33 |
| Medium | context | CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG) | `staging/src/k8s.io/cloud-provider/volume/helpers/zones.go` | 22 | Do not use `math/rand`. Use `crypto/rand` instead. | Candidate | 0.33 |
| Medium | context | CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG) | `staging/src/k8s.io/component-base/cli/run.go` | 21 | Do not use `math/rand`. Use `crypto/rand` instead. | Candidate | 0.33 |
| Medium | context | Weak Cryptography | `staging/src/k8s.io/csi-translation-lib/plugins/rbd.go` | 20 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | CWE-328: Use of Weak Hash | `staging/src/k8s.io/csi-translation-lib/plugins/rbd.go` | 105 | Detected MD5 hash algorithm which is considered insecure. MD5 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead. | Candidate | 0.33 |
| Medium | context | CWE-328: Use of Weak Hash | `staging/src/k8s.io/csi-translation-lib/plugins/rbd.go` | 139 | Detected MD5 hash algorithm which is considered insecure. MD5 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead. | Candidate | 0.33 |
| Medium | context | CWE-328: Use of Weak Hash | `staging/src/k8s.io/csi-translation-lib/plugins/rbd.go` | 184 | Detected MD5 hash algorithm which is considered insecure. MD5 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead. | Candidate | 0.33 |
| Medium | context | CWE-328: Use of Weak Hash | `staging/src/k8s.io/csi-translation-lib/plugins/rbd.go` | 294 | Detected MD5 hash algorithm which is considered insecure. MD5 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead. | Candidate | 0.33 |
| Medium | context | Weak Cryptography | `staging/src/k8s.io/endpointslice/util/controller_utils.go` | 20 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | CWE-328: Use of Weak Hash | `staging/src/k8s.io/endpointslice/util/controller_utils.go` | 86 | Detected MD5 hash algorithm which is considered insecure. MD5 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead. | Candidate | 0.33 |
| Low | context | CWE-250: Execution with Unnecessary Privileges | `staging/src/k8s.io/kms/internal/plugins/mock/kms.yaml` | 9 | When running containers in Kubernetes, it's important to ensure that they  are properly secured to prevent privilege escalation attacks.  One potential vulnerability is when a container is allowed to run  applications as the root user, which could allow an attacker to gain  access to sensitive resources. To mitigate this risk, it's recommended to  add a `securityContext` to the container, with the parameter `runAsNonRoot`  set to `true`. This will ensure that the container runs as a non-root user,  limiting the damage that could be caused by any potential attacks. By  adding a `securityContext` to the container in your Kubernetes pod, you can  help to ensure that your containerized applications are more secure and  less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Low | context | CWE-250: Execution with Unnecessary Privileges | `staging/src/k8s.io/kube-aggregator/artifacts/hostpath-pods/insecure-etcd-pod.yaml` | 6 | When running containers in Kubernetes, it's important to ensure that they  are properly secured to prevent privilege escalation attacks.  One potential vulnerability is when a container is allowed to run  applications as the root user, which could allow an attacker to gain  access to sensitive resources. To mitigate this risk, it's recommended to  add a `securityContext` to the container, with the parameter `runAsNonRoot`  set to `true`. This will ensure that the container runs as a non-root user,  limiting the damage that could be caused by any potential attacks. By  adding a `securityContext` to the container in your Kubernetes pod, you can  help to ensure that your containerized applications are more secure and  less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Low | context | CWE-250: Execution with Unnecessary Privileges | `staging/src/k8s.io/kube-aggregator/artifacts/self-contained/etcd-pod.yaml` | 15 | When running containers in Kubernetes, it's important to ensure that they  are properly secured to prevent privilege escalation attacks.  One potential vulnerability is when a container is allowed to run  applications as the root user, which could allow an attacker to gain  access to sensitive resources. To mitigate this risk, it's recommended to  add a `securityContext` to the container, with the parameter `runAsNonRoot`  set to `true`. This will ensure that the container runs as a non-root user,  limiting the damage that could be caused by any potential attacks. By  adding a `securityContext` to the container in your Kubernetes pod, you can  help to ensure that your containerized applications are more secure and  less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Low | context | CWE-250: Execution with Unnecessary Privileges | `staging/src/k8s.io/kube-aggregator/artifacts/self-contained/kubernetes-discover-pod.yaml` | 15 | When running containers in Kubernetes, it's important to ensure that they  are properly secured to prevent privilege escalation attacks.  One potential vulnerability is when a container is allowed to run  applications as the root user, which could allow an attacker to gain  access to sensitive resources. To mitigate this risk, it's recommended to  add a `securityContext` to the container, with the parameter `runAsNonRoot`  set to `true`. This will ensure that the container runs as a non-root user,  limiting the damage that could be caused by any potential attacks. By  adding a `securityContext` to the container in your Kubernetes pod, you can  help to ensure that your containerized applications are more secure and  less vulnerable to privilege escalation attacks. | Candidate | 0.33 |
| Medium | context | Weak Cryptography | `staging/src/k8s.io/kubectl/pkg/util/util.go` | 20 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | CWE-328: Use of Weak Hash | `staging/src/k8s.io/kubectl/pkg/util/util.go` | 50 | Detected MD5 hash algorithm which is considered insecure. MD5 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead. | Candidate | 0.33 |
| Medium | context | CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG) | `staging/src/k8s.io/legacy-cloud-providers/azure/retry/azure_retry.go` | 23 | Do not use `math/rand`. Use `crypto/rand` instead. | Candidate | 0.33 |
| Medium | context | Weak Cryptography | `staging/src/k8s.io/legacy-cloud-providers/gce/gce_loadbalancer_naming.go` | 23 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | CWE-328: Use of Weak Hash | `staging/src/k8s.io/legacy-cloud-providers/gce/gce_loadbalancer_naming.go` | 47 | Detected SHA1 hash algorithm which is considered insecure. SHA1 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead. | Candidate | 0.33 |
| Medium | context | CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG) | `staging/src/k8s.io/legacy-cloud-providers/vsphere/vsphere_util.go` | 26 | Do not use `math/rand`. Use `crypto/rand` instead. | Candidate | 0.33 |
| Medium | context | Sensitive Data Exposure | `cluster/gce/gci/configure.sh` | 162 | 敏感数据可能写入日志或错误响应 | Candidate | 0.33 |
| Medium | context | Sensitive Data Exposure | `pkg/volume/csi/csi_mounter.go` | 238 | 敏感数据可能写入日志或错误响应 | Candidate | 0.33 |
| Medium | context | Sensitive Data Exposure | `pkg/volume/csi/csi_mounter.go` | 359 | 敏感数据可能写入日志或错误响应 | Candidate | 0.33 |
| Medium | context | Sensitive Data Exposure | `pkg/volume/csi/csi_mounter.go` | 395 | 敏感数据可能写入日志或错误响应 | Candidate | 0.33 |
| Medium | context | Sensitive Data Exposure | `pkg/volume/csi/csi_util.go` | 49 | 敏感数据可能写入日志或错误响应 | Candidate | 0.33 |
| Medium | context | Sensitive Data Exposure | `staging/src/k8s.io/legacy-cloud-providers/azure/auth/azure_auth.go` | 157 | 敏感数据可能写入日志或错误响应 | Candidate | 0.33 |
| Medium | context | Sensitive Data Exposure | `staging/src/k8s.io/legacy-cloud-providers/azure/auth/azure_auth.go` | 191 | 敏感数据可能写入日志或错误响应 | Candidate | 0.33 |

## Finding Details

### 1. 疑似泄露密钥：Detected a Generic API Key, potentially exposing access to various services and sensitive operations.

- Finding ID: `5fcc5b06773c`
- Category: Secret Exposure
- Severity: Critical
- Confidence: High
- Location: `cmd/kubeadm/app/apis/kubeadm/v1beta3/doc.go:166`
- Scanner: multi-scanner

```text
token: "REDACTED"
```

Scanner evidence: gitleaks: Gitleaks rule `generic-api-key` detected a secret-like value. | rule-based-scanner: 规则 `hardcoded-secret-generic` 命中了高风险代码模式。

Recommendation: 立即轮换该凭据，清理历史提交，并加入提交前密钥扫描。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | cmd/kubeadm/app/apis/kubeadm/v1beta3/doc.go:166 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | multi-scanner | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

### 2. 疑似泄露密钥：Detected a Generic API Key, potentially exposing access to various services and sensitive operations.

- Finding ID: `27d67601448c`
- Category: Secret Exposure
- Severity: Critical
- Confidence: High
- Location: `cmd/kubeadm/app/apis/kubeadm/v1beta4/doc.go:158`
- Scanner: multi-scanner

```text
token: "REDACTED"
```

Scanner evidence: gitleaks: Gitleaks rule `generic-api-key` detected a secret-like value. | rule-based-scanner: 规则 `hardcoded-secret-generic` 命中了高风险代码模式。

Recommendation: 立即轮换该凭据，清理历史提交，并加入提交前密钥扫描。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | cmd/kubeadm/app/apis/kubeadm/v1beta4/doc.go:158 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | multi-scanner | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

### 3. 疑似泄露密钥：Detected a Generic API Key, potentially exposing access to various services and sensitive operations.

- Finding ID: `8a1a6ac64b06`
- Category: Secret Exposure
- Severity: Critical
- Confidence: High
- Location: `cmd/kubeadm/app/util/config/initconfiguration.go:54`
- Scanner: multi-scanner

```text
Secret: "REDACTED"
```

Scanner evidence: gitleaks: Gitleaks rule `generic-api-key` detected a secret-like value. | rule-based-scanner: 规则 `hardcoded-secret-generic` 命中了高风险代码模式。

Recommendation: 立即轮换该凭据，清理历史提交，并加入提交前密钥扫描。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | cmd/kubeadm/app/util/config/initconfiguration.go:54 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | multi-scanner | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

### 4. 疑似泄露密钥：Identified a Private Key, which may compromise cryptographic security and sensitive data encryption.

- Finding ID: `e4fb216b239e`
- Category: Secret Exposure
- Severity: Critical
- Confidence: High
- Location: `staging/src/k8s.io/apiserver/pkg/admission/plugin/webhook/testcerts/certs.go:22`
- Scanner: multi-scanner

```text
REDACTED
```

Scanner evidence: gitleaks: Gitleaks rule `private-key` detected a secret-like value. | rule-based-scanner: 规则 `private-key-material` 命中了高风险代码模式。 | semgrep: Semgrep rule `generic.secrets.security.detected-private-key.detected-private-key` matched this code location.

Recommendation: 立即轮换该凭据，清理历史提交，并加入提交前密钥扫描。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | staging/src/k8s.io/apiserver/pkg/admission/plugin/webhook/testcerts/certs.go:22 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | multi-scanner | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

### 5. 疑似泄露密钥：Identified a Private Key, which may compromise cryptographic security and sensitive data encryption.

- Finding ID: `ce9a82029a1c`
- Category: Secret Exposure
- Severity: Critical
- Confidence: High
- Location: `staging/src/k8s.io/apiserver/pkg/admission/plugin/webhook/testcerts/certs.go:71`
- Scanner: multi-scanner

```text
REDACTED
```

Scanner evidence: gitleaks: Gitleaks rule `private-key` detected a secret-like value. | rule-based-scanner: 规则 `private-key-material` 命中了高风险代码模式。 | semgrep: Semgrep rule `generic.secrets.security.detected-private-key.detected-private-key` matched this code location.

Recommendation: 立即轮换该凭据，清理历史提交，并加入提交前密钥扫描。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | staging/src/k8s.io/apiserver/pkg/admission/plugin/webhook/testcerts/certs.go:71 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | multi-scanner | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

### 6. 疑似泄露密钥：Identified a Private Key, which may compromise cryptographic security and sensitive data encryption.

- Finding ID: `52745a863a17`
- Category: Secret Exposure
- Severity: Critical
- Confidence: High
- Location: `staging/src/k8s.io/apiserver/pkg/admission/plugin/webhook/testcerts/certs.go:120`
- Scanner: multi-scanner

```text
REDACTED
```

Scanner evidence: gitleaks: Gitleaks rule `private-key` detected a secret-like value. | rule-based-scanner: 规则 `private-key-material` 命中了高风险代码模式。 | semgrep: Semgrep rule `generic.secrets.security.detected-private-key.detected-private-key` matched this code location.

Recommendation: 立即轮换该凭据，清理历史提交，并加入提交前密钥扫描。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | staging/src/k8s.io/apiserver/pkg/admission/plugin/webhook/testcerts/certs.go:120 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | multi-scanner | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

### 7. 疑似泄露密钥：Identified a Private Key, which may compromise cryptographic security and sensitive data encryption.

- Finding ID: `5fc964416edc`
- Category: Secret Exposure
- Severity: Critical
- Confidence: High
- Location: `staging/src/k8s.io/apiserver/pkg/admission/plugin/webhook/testcerts/certs.go:169`
- Scanner: multi-scanner

```text
REDACTED
```

Scanner evidence: gitleaks: Gitleaks rule `private-key` detected a secret-like value. | rule-based-scanner: 规则 `private-key-material` 命中了高风险代码模式。 | semgrep: Semgrep rule `generic.secrets.security.detected-private-key.detected-private-key` matched this code location.

Recommendation: 立即轮换该凭据，清理历史提交，并加入提交前密钥扫描。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | staging/src/k8s.io/apiserver/pkg/admission/plugin/webhook/testcerts/certs.go:169 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | multi-scanner | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

### 8. 疑似泄露密钥：Detected a Generic API Key, potentially exposing access to various services and sensitive operations.

- Finding ID: `31ab121dadaf`
- Category: Secret Exposure
- Severity: Critical
- Confidence: High
- Location: `staging/src/k8s.io/apiserver/pkg/apis/config/types.go:61`
- Scanner: multi-scanner

```text
secret: REDACTED
```

Scanner evidence: gitleaks: Gitleaks rule `generic-api-key` detected a secret-like value. | semgrep: Semgrep rule `generic.secrets.security.detected-generic-secret.detected-generic-secret` matched this code location.

Recommendation: 立即轮换该凭据，清理历史提交，并加入提交前密钥扫描。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | staging/src/k8s.io/apiserver/pkg/apis/config/types.go:61 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | multi-scanner | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

### 9. 疑似泄露密钥：Detected a Generic API Key, potentially exposing access to various services and sensitive operations.

- Finding ID: `3f963ae616e9`
- Category: Secret Exposure
- Severity: Critical
- Confidence: High
- Location: `staging/src/k8s.io/apiserver/pkg/apis/config/types.go:68`
- Scanner: multi-scanner

```text
secret: REDACTED
```

Scanner evidence: gitleaks: Gitleaks rule `generic-api-key` detected a secret-like value. | semgrep: Semgrep rule `generic.secrets.security.detected-generic-secret.detected-generic-secret` matched this code location.

Recommendation: 立即轮换该凭据，清理历史提交，并加入提交前密钥扫描。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | staging/src/k8s.io/apiserver/pkg/apis/config/types.go:68 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | multi-scanner | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

### 10. 疑似泄露密钥：Detected a Generic API Key, potentially exposing access to various services and sensitive operations.

- Finding ID: `f779f7e2c0a5`
- Category: Secret Exposure
- Severity: Critical
- Confidence: High
- Location: `staging/src/k8s.io/apiserver/pkg/apis/config/v1/types.go:61`
- Scanner: multi-scanner

```text
secret: REDACTED
```

Scanner evidence: gitleaks: Gitleaks rule `generic-api-key` detected a secret-like value. | semgrep: Semgrep rule `generic.secrets.security.detected-generic-secret.detected-generic-secret` matched this code location.

Recommendation: 立即轮换该凭据，清理历史提交，并加入提交前密钥扫描。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | staging/src/k8s.io/apiserver/pkg/apis/config/v1/types.go:61 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | multi-scanner | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

### 11. 疑似泄露密钥：Detected a Generic API Key, potentially exposing access to various services and sensitive operations.

- Finding ID: `a5fe6bc54147`
- Category: Secret Exposure
- Severity: Critical
- Confidence: High
- Location: `staging/src/k8s.io/apiserver/pkg/apis/config/v1/types.go:68`
- Scanner: multi-scanner

```text
secret: REDACTED
```

Scanner evidence: gitleaks: Gitleaks rule `generic-api-key` detected a secret-like value. | semgrep: Semgrep rule `generic.secrets.security.detected-generic-secret.detected-generic-secret` matched this code location.

Recommendation: 立即轮换该凭据，清理历史提交，并加入提交前密钥扫描。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | staging/src/k8s.io/apiserver/pkg/apis/config/v1/types.go:68 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | multi-scanner | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

### 12. 疑似泄露密钥：Detected a Generic API Key, potentially exposing access to various services and sensitive operations.

- Finding ID: `d164c6a23c6a`
- Category: Secret Exposure
- Severity: Critical
- Confidence: High
- Location: `cmd/kubeadm/app/apis/kubeadm/v1beta3/doc.go:191`
- Scanner: gitleaks

```text
certificateKey: "REDACTED"
```

Scanner evidence: Gitleaks rule `generic-api-key` detected a secret-like value.

Recommendation: 立即轮换该凭据，清理历史提交，并加入提交前密钥扫描。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | gitleaks | cmd/kubeadm/app/apis/kubeadm/v1beta3/doc.go:191 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | gitleaks | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

### 13. 疑似泄露密钥：Detected a Generic API Key, potentially exposing access to various services and sensitive operations.

- Finding ID: `90f9a04723b2`
- Category: Secret Exposure
- Severity: Critical
- Confidence: High
- Location: `cmd/kubeadm/app/apis/kubeadm/v1beta4/doc.go:183`
- Scanner: gitleaks

```text
certificateKey: "REDACTED"
```

Scanner evidence: Gitleaks rule `generic-api-key` detected a secret-like value.

Recommendation: 立即轮换该凭据，清理历史提交，并加入提交前密钥扫描。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | gitleaks | cmd/kubeadm/app/apis/kubeadm/v1beta4/doc.go:183 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | gitleaks | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

### 14. 疑似泄露密钥：Discovered a potential authorization token provided in a curl command header, which could compromise the curl accessed resource.

- Finding ID: `19e172841661`
- Category: Secret Exposure
- Severity: Critical
- Confidence: High
- Location: `hack/update-openapi-spec.sh:104`
- Scanner: gitleaks

```text
curl -kfsS -H 'Authorization: Bearer REDACTED'
```

Scanner evidence: Gitleaks rule `curl-auth-header` detected a secret-like value.

Recommendation: 立即轮换该凭据，清理历史提交，并加入提交前密钥扫描。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | gitleaks | hack/update-openapi-spec.sh:104 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | gitleaks | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

### 15. 疑似泄露密钥：Discovered a potential authorization token provided in a curl command header, which could compromise the curl accessed resource.

- Finding ID: `7bf79ea8698c`
- Category: Secret Exposure
- Severity: Critical
- Confidence: High
- Location: `hack/update-openapi-spec.sh:109`
- Scanner: gitleaks

```text
curl -w "\n" -kfsS -H 'Authorization: Bearer REDACTED'
```

Scanner evidence: Gitleaks rule `curl-auth-header` detected a secret-like value.

Recommendation: 立即轮换该凭据，清理历史提交，并加入提交前密钥扫描。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | gitleaks | hack/update-openapi-spec.sh:109 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | gitleaks | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

### 16. 疑似泄露密钥：Discovered a potential authorization token provided in a curl command header, which could compromise the curl accessed resource.

- Finding ID: `d462c0e6e9fd`
- Category: Secret Exposure
- Severity: Critical
- Confidence: High
- Location: `hack/update-openapi-spec.sh:122`
- Scanner: gitleaks

```text
curl -w "\n" -kfsS -H 'Authorization: Bearer REDACTED'
```

Scanner evidence: Gitleaks rule `curl-auth-header` detected a secret-like value.

Recommendation: 立即轮换该凭据，清理历史提交，并加入提交前密钥扫描。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | gitleaks | hack/update-openapi-spec.sh:122 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | gitleaks | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

### 17. 疑似泄露密钥：Discovered a potential authorization token provided in a curl command header, which could compromise the curl accessed resource.

- Finding ID: `cc88d451207e`
- Category: Secret Exposure
- Severity: Critical
- Confidence: High
- Location: `hack/update-openapi-spec.sh:130`
- Scanner: gitleaks

```text
curl -w "\n" -kfsS -H 'Authorization: Bearer REDACTED'
```

Scanner evidence: Gitleaks rule `curl-auth-header` detected a secret-like value.

Recommendation: 立即轮换该凭据，清理历史提交，并加入提交前密钥扫描。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | gitleaks | hack/update-openapi-spec.sh:130 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | gitleaks | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

### 18. 疑似泄露密钥：Discovered a potential authorization token provided in a curl command header, which could compromise the curl accessed resource.

- Finding ID: `f9c144ae7e77`
- Category: Secret Exposure
- Severity: Critical
- Confidence: High
- Location: `hack/update-openapi-spec.sh:139`
- Scanner: gitleaks

```text
curl -kfsS -H 'Authorization: Bearer REDACTED'
```

Scanner evidence: Gitleaks rule `curl-auth-header` detected a secret-like value.

Recommendation: 立即轮换该凭据，清理历史提交，并加入提交前密钥扫描。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | gitleaks | hack/update-openapi-spec.sh:139 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | gitleaks | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

### 19. 疑似泄露密钥：Detected a Generic API Key, potentially exposing access to various services and sensitive operations.

- Finding ID: `08abe04a1343`
- Category: Secret Exposure
- Severity: Critical
- Confidence: High
- Location: `staging/src/k8s.io/apiserver/pkg/apis/config/types.go:54`
- Scanner: gitleaks

```text
secret: REDACTED
```

Scanner evidence: Gitleaks rule `generic-api-key` detected a secret-like value.

Recommendation: 立即轮换该凭据，清理历史提交，并加入提交前密钥扫描。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | gitleaks | staging/src/k8s.io/apiserver/pkg/apis/config/types.go:54 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | gitleaks | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

### 20. 疑似泄露密钥：Detected a Generic API Key, potentially exposing access to various services and sensitive operations.

- Finding ID: `63db4fa46a30`
- Category: Secret Exposure
- Severity: Critical
- Confidence: High
- Location: `staging/src/k8s.io/apiserver/pkg/apis/config/v1/types.go:54`
- Scanner: gitleaks

```text
secret: REDACTED
```

Scanner evidence: Gitleaks rule `generic-api-key` detected a secret-like value.

Recommendation: 立即轮换该凭据，清理历史提交，并加入提交前密钥扫描。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | gitleaks | staging/src/k8s.io/apiserver/pkg/apis/config/v1/types.go:54 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | gitleaks | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

### 21. 疑似泄露密钥：Detected a Generic API Key, potentially exposing access to various services and sensitive operations.

- Finding ID: `26f0da231823`
- Category: Secret Exposure
- Severity: Critical
- Confidence: High
- Location: `staging/src/k8s.io/cloud-provider/volume/helpers/zones.go:191`
- Scanner: gitleaks

```text
exp.Key == REDACTED
```

Scanner evidence: Gitleaks rule `generic-api-key` detected a secret-like value.

Recommendation: 立即轮换该凭据，清理历史提交，并加入提交前密钥扫描。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | gitleaks | staging/src/k8s.io/cloud-provider/volume/helpers/zones.go:191 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | gitleaks | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

### 22. 疑似泄露密钥：Detected a Generic API Key, potentially exposing access to various services and sensitive operations.

- Finding ID: `667f94e34c95`
- Category: Secret Exposure
- Severity: Critical
- Confidence: High
- Location: `staging/src/k8s.io/csi-translation-lib/plugins/in_tree_volume.go:321`
- Scanner: gitleaks

```text
exp.Key == REDACTED
```

Scanner evidence: Gitleaks rule `generic-api-key` detected a secret-like value.

Recommendation: 立即轮换该凭据，清理历史提交，并加入提交前密钥扫描。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | gitleaks | staging/src/k8s.io/csi-translation-lib/plugins/in_tree_volume.go:321 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | gitleaks | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

### 23. 疑似泄露密钥：Detected a Generic API Key, potentially exposing access to various services and sensitive operations.

- Finding ID: `7d0fc1afa9c3`
- Category: Secret Exposure
- Severity: Critical
- Confidence: High
- Location: `staging/src/k8s.io/kubectl/pkg/cmd/config/set_credentials.go:91`
- Scanner: gitleaks

```text
--password=REDACTED
```

Scanner evidence: Gitleaks rule `generic-api-key` detected a secret-like value.

Recommendation: 立即轮换该凭据，清理历史提交，并加入提交前密钥扫描。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | gitleaks | staging/src/k8s.io/kubectl/pkg/cmd/config/set_credentials.go:91 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | gitleaks | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

### 24. By not specifying a USER, a program in the container may run as 'root'. This is a security hazard. If an attacker can control a process running as root, they may have control over the container. Ensure that the last USER in a Dockerfile is a USER other than 'root'.

- Finding ID: `69fe4f46feea`
- Category: CWE-250: Execution with Unnecessary Privileges
- Severity: High
- Confidence: Medium
- Location: `cluster/addons/addon-manager/Dockerfile:25`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `dockerfile.security.missing-user.missing-user` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cluster/addons/addon-manager/Dockerfile:25 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `dockerfile.security.missing-user.missing-user` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 25. By not specifying a USER, a program in the container may run as 'root'. This is a security hazard. If an attacker can control a process running as root, they may have control over the container. Ensure that the last USER in a Dockerfile is a USER other than 'root'.

- Finding ID: `f342a7e079e6`
- Category: CWE-269: Improper Privilege Management
- Severity: High
- Confidence: Medium
- Location: `cluster/gce/gci/mounter/Dockerfile:19`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `dockerfile.security.missing-user-entrypoint.missing-user-entrypoint` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cluster/gce/gci/mounter/Dockerfile:19 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `dockerfile.security.missing-user-entrypoint.missing-user-entrypoint` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 26. Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code.

- Finding ID: `d6ee667cc7d2`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: High
- Confidence: Medium
- Location: `cluster/images/etcd/migrate/migrate_client.go:152`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cluster/images/etcd/migrate/migrate_client.go:152 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 27. Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code.

- Finding ID: `b41a165dda52`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: High
- Confidence: Medium
- Location: `cluster/images/etcd/migrate/migrate_server.go:44`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cluster/images/etcd/migrate/migrate_server.go:44 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 28. Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code.

- Finding ID: `6b920f0c02be`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: High
- Confidence: Medium
- Location: `cmd/dependencyverifier/dependencyverifier.go:53`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cmd/dependencyverifier/dependencyverifier.go:53 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：os.Args(os.Args)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 29. 疑似硬编码密钥或口令

- Finding ID: `29b3001076ee`
- Category: Secret Exposure
- Severity: High
- Confidence: Medium
- Location: `cmd/kubeadm/app/apis/kubeadm/v1beta3/doc.go:169`
- Scanner: rule-based-scanner

```text
//	- token: "783bde.3f89s0fje9f38fhf"
```

Scanner evidence: 规则 `hardcoded-secret-generic` 命中了高风险代码模式。

Recommendation: 将密钥迁移到环境变量或密钥管理系统，并立即轮换已泄露凭据。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | cmd/kubeadm/app/apis/kubeadm/v1beta3/doc.go:169 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | rule-based-scanner | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

### 30. 疑似硬编码密钥或口令

- Finding ID: `2297bd770197`
- Category: Secret Exposure
- Severity: High
- Confidence: Medium
- Location: `cmd/kubeadm/app/apis/kubeadm/v1beta4/doc.go:161`
- Scanner: rule-based-scanner

```text
//	- token: "783bde.3f89s0fje9f38fhf"
```

Scanner evidence: 规则 `hardcoded-secret-generic` 命中了高风险代码模式。

Recommendation: 将密钥迁移到环境变量或密钥管理系统，并立即轮换已泄露凭据。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | cmd/kubeadm/app/apis/kubeadm/v1beta4/doc.go:161 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | rule-based-scanner | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

### 31. 疑似硬编码密钥或口令

- Finding ID: `76939f740235`
- Category: Secret Exposure
- Severity: High
- Confidence: Medium
- Location: `cmd/kubeadm/app/apis/output/fuzzer/fuzzer.go:42`
- Scanner: rule-based-scanner

```text
obj.Token = &bootstraptokenv1.BootstrapTokenString{ID: "uvxdac", Secret: "fq35fuyue3kd4gda"}
```

Scanner evidence: 规则 `hardcoded-secret-generic` 命中了高风险代码模式。

Recommendation: 将密钥迁移到环境变量或密钥管理系统，并立即轮换已泄露凭据。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | cmd/kubeadm/app/apis/output/fuzzer/fuzzer.go:42 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | rule-based-scanner | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

### 32. Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code.

- Finding ID: `bfae04335186`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: High
- Confidence: Medium
- Location: `pkg/credentialprovider/plugin/plugin.go:398`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | pkg/credentialprovider/plugin/plugin.go:398 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 33. Found an insecure gRPC server without 'grpc.Creds()' or options with credentials. This allows for a connection without encryption to this server. A malicious attacker could tamper with the gRPC message, which could compromise the machine. Include credentials derived from an SSL certificate in order to create a secure gRPC connection. You can create credentials using 'credentials.NewServerTLSFromFile("cert.pem", "cert.key")'.

- Finding ID: `15fa9d05ccb6`
- Category: CWE-300: Channel Accessible by Non-Endpoint
- Severity: High
- Confidence: Medium
- Location: `pkg/kubelet/cri/remote/fake/fake_runtime.go:46`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.grpc.security.grpc-server-insecure-connection.grpc-server-insecure-connection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | pkg/kubelet/cri/remote/fake/fake_runtime.go:46 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.grpc.security.grpc-server-insecure-connection.grpc-server-insecure-connection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 34. Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code.

- Finding ID: `9e62d4dbff8a`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: High
- Confidence: Medium
- Location: `pkg/kubelet/kubelet_server_journal.go:324`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | pkg/kubelet/kubelet_server_journal.go:324 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 35. Found an insecure gRPC server without 'grpc.Creds()' or options with credentials. This allows for a connection without encryption to this server. A malicious attacker could tamper with the gRPC message, which could compromise the machine. Include credentials derived from an SSL certificate in order to create a secure gRPC connection. You can create credentials using 'credentials.NewServerTLSFromFile("cert.pem", "cert.key")'.

- Finding ID: `649e3970dcc3`
- Category: CWE-300: Channel Accessible by Non-Endpoint
- Severity: High
- Confidence: Medium
- Location: `pkg/kubelet/pluginmanager/pluginwatcher/example_plugin.go:126`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.grpc.security.grpc-server-insecure-connection.grpc-server-insecure-connection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | pkg/kubelet/pluginmanager/pluginwatcher/example_plugin.go:126 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.grpc.security.grpc-server-insecure-connection.grpc-server-insecure-connection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 36. Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code.

- Finding ID: `5784400bee0b`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: High
- Confidence: Medium
- Location: `pkg/volume/util/fsquota/common/quota_common_linux_impl.go:130`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | pkg/volume/util/fsquota/common/quota_common_linux_impl.go:130 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 37. Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code.

- Finding ID: `4deb060e79a5`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: High
- Confidence: Medium
- Location: `pkg/volume/util/volumepathhandler/volume_path_handler_linux.go:91`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | pkg/volume/util/volumepathhandler/volume_path_handler_linux.go:91 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 38. Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code.

- Finding ID: `a1ea4d157e2d`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: High
- Confidence: Medium
- Location: `pkg/volume/util/volumepathhandler/volume_path_handler_linux.go:105`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | pkg/volume/util/volumepathhandler/volume_path_handler_linux.go:105 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 39. By not specifying a USER, a program in the container may run as 'root'. This is a security hazard. If an attacker can control a process running as root, they may have control over the container. Ensure that the last USER in a Dockerfile is a USER other than 'root'.

- Finding ID: `51df6b3d6d58`
- Category: CWE-269: Improper Privilege Management
- Severity: High
- Confidence: Medium
- Location: `staging/src/k8s.io/apiextensions-apiserver/artifacts/simple-image/Dockerfile:17`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `dockerfile.security.missing-user-entrypoint.missing-user-entrypoint` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/apiextensions-apiserver/artifacts/simple-image/Dockerfile:17 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `dockerfile.security.missing-user-entrypoint.missing-user-entrypoint` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 40. Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code.

- Finding ID: `16a7995c2576`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: High
- Confidence: Medium
- Location: `staging/src/k8s.io/client-go/plugin/pkg/client/auth/exec/exec.go:436`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/client-go/plugin/pkg/client/auth/exec/exec.go:436 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 41. 疑似硬编码密钥或口令

- Finding ID: `c09824bcfabe`
- Category: Secret Exposure
- Severity: High
- Confidence: Medium
- Location: `staging/src/k8s.io/client-go/tools/clientcmd/api/helpers.go:103`
- Scanner: rule-based-scanner

```text
authInfo.Token = "REDACTED"
```

Scanner evidence: 规则 `hardcoded-secret-generic` 命中了高风险代码模式。

Recommendation: 将密钥迁移到环境变量或密钥管理系统，并立即轮换已泄露凭据。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | staging/src/k8s.io/client-go/tools/clientcmd/api/helpers.go:103 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | rule-based-scanner | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

### 42. Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code.

- Finding ID: `dcd3c41ce0d3`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: High
- Confidence: Medium
- Location: `staging/src/k8s.io/component-base/logs/kube-log-runner/kube-log-runner.go:77`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/component-base/logs/kube-log-runner/kube-log-runner.go:77 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 43. By not specifying a USER, a program in the container may run as 'root'. This is a security hazard. If an attacker can control a process running as root, they may have control over the container. Ensure that the last USER in a Dockerfile is a USER other than 'root'.

- Finding ID: `0dac5d326608`
- Category: CWE-269: Improper Privilege Management
- Severity: High
- Confidence: Medium
- Location: `staging/src/k8s.io/kms/internal/plugins/mock/Dockerfile:36`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `dockerfile.security.missing-user-entrypoint.missing-user-entrypoint` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/kms/internal/plugins/mock/Dockerfile:36 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `dockerfile.security.missing-user-entrypoint.missing-user-entrypoint` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 44. By not specifying a USER, a program in the container may run as 'root'. This is a security hazard. If an attacker can control a process running as root, they may have control over the container. Ensure that the last USER in a Dockerfile is a USER other than 'root'.

- Finding ID: `9fec4b405baf`
- Category: CWE-269: Improper Privilege Management
- Severity: High
- Confidence: Medium
- Location: `staging/src/k8s.io/kube-aggregator/artifacts/simple-image/Dockerfile:17`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `dockerfile.security.missing-user-entrypoint.missing-user-entrypoint` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/kube-aggregator/artifacts/simple-image/Dockerfile:17 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `dockerfile.security.missing-user-entrypoint.missing-user-entrypoint` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 45. Detected non-static command inside exec.Cmd. Audit the input to 'exec.Cmd'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code.

- Finding ID: `4878b7d65c8d`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: High
- Confidence: Medium
- Location: `staging/src/k8s.io/kubectl/pkg/cmd/cmd.go:224`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.dangerous-exec-cmd.dangerous-exec-cmd` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/kubectl/pkg/cmd/cmd.go:224 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.dangerous-exec-cmd.dangerous-exec-cmd` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：os.Args(os.Args)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 46. Detected non-static command inside Exec. Audit the input to 'syscall.Exec'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code.

- Finding ID: `f44844d22424`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: High
- Confidence: Medium
- Location: `staging/src/k8s.io/kubectl/pkg/cmd/cmd.go:259`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.dangerous-syscall-exec.dangerous-syscall-exec` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/kubectl/pkg/cmd/cmd.go:259 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.dangerous-syscall-exec.dangerous-syscall-exec` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：os.Args(os.Args)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 47. Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code.

- Finding ID: `aabdc829c34d`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: High
- Confidence: Medium
- Location: `staging/src/k8s.io/kubectl/pkg/cmd/plugin/plugin_completion.go:201`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/kubectl/pkg/cmd/plugin/plugin_completion.go:201 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 48. Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code.

- Finding ID: `d3f0457b5dcf`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: High
- Confidence: Medium
- Location: `staging/src/k8s.io/kubectl/pkg/cmd/util/editor/editor.go:122`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/kubectl/pkg/cmd/util/editor/editor.go:122 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 49. Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code.

- Finding ID: `4ea08807e8b3`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: High
- Confidence: Medium
- Location: `staging/src/k8s.io/mount-utils/mount_linux.go:219`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/mount-utils/mount_linux.go:219 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 50. 硬编码认证凭据或弱比较

- Finding ID: `f86fb5d71d75`
- Category: Authentication Bypass
- Severity: High
- Confidence: Medium
- Location: `staging/src/k8s.io/mount-utils/mount_windows.go:166`
- Scanner: rule-based-scanner

```text
if username == "" || password == "" || remotepath == "" {
```

Scanner evidence: 规则 `auth-bypass-hardcoded` 命中了高风险代码模式。

Recommendation: 凭据必须从安全存储读取，使用常量时间比较函数防止时序攻击。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 操作需要已认证身份; 存在绕过认证的路径或方法; 验证认证绕过是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | staging/src/k8s.io/mount-utils/mount_windows.go:166 |
| 认证逻辑存在缺陷 | Supported | rule-based-scanner | 规则 `auth-bypass-hardcoded` 命中了高风险代码模式。 |
| 操作需要已认证身份 | Unknown | - | - |
| 存在绕过认证的路径或方法 | Unknown | - | - |
| 验证认证绕过是否可利用 | Unknown | - | - |

### 51. By not specifying a USER, a program in the container may run as 'root'. This is a security hazard. If an attacker can control a process running as root, they may have control over the container. Ensure that the last USER in a Dockerfile is a USER other than 'root'.

- Finding ID: `9dfe54e2a7b1`
- Category: CWE-269: Improper Privilege Management
- Severity: High
- Confidence: Medium
- Location: `staging/src/k8s.io/pod-security-admission/webhook/Dockerfile:19`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `dockerfile.security.missing-user-entrypoint.missing-user-entrypoint` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/pod-security-admission/webhook/Dockerfile:19 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `dockerfile.security.missing-user-entrypoint.missing-user-entrypoint` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 52. By not specifying a USER, a program in the container may run as 'root'. This is a security hazard. If an attacker can control a process running as root, they may have control over the container. Ensure that the last USER in a Dockerfile is a USER other than 'root'.

- Finding ID: `07d0efe49c6d`
- Category: CWE-269: Improper Privilege Management
- Severity: High
- Confidence: Medium
- Location: `staging/src/k8s.io/sample-apiserver/artifacts/simple-image/Dockerfile:17`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `dockerfile.security.missing-user-entrypoint.missing-user-entrypoint` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/sample-apiserver/artifacts/simple-image/Dockerfile:17 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `dockerfile.security.missing-user-entrypoint.missing-user-entrypoint` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 53. Pod may use the node network namespace. This gives the pod access to the loopback device, services listening on localhost, and could be used to snoop on network activity of other pods on the same node. Remove the 'hostNetwork' key to disable this functionality.

- Finding ID: `7cb1764f9f6b`
- Category: CWE-406: Insufficient Control of Network Message Volume (Network Amplification)
- Severity: Medium
- Confidence: Medium
- Location: `cluster/addons/calico-policy-controller/calico-node-daemonset.yaml:23`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.hostnetwork-pod.hostnetwork-pod` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cluster/addons/calico-policy-controller/calico-node-daemonset.yaml:23 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.hostnetwork-pod.hostnetwork-pod` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 54. Container or pod is running in privileged mode. This grants the container the equivalent of root capabilities on the host machine. This can lead to container escapes, privilege escalation, and other security concerns. Remove the 'privileged' key to disable this capability.

- Finding ID: `c3c0f8c5ef3d`
- Category: CWE-250: Execution with Unnecessary Privileges
- Severity: Medium
- Confidence: Medium
- Location: `cluster/addons/calico-policy-controller/calico-node-daemonset.yaml:80`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.privileged-container.privileged-container` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cluster/addons/calico-policy-controller/calico-node-daemonset.yaml:80 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.privileged-container.privileged-container` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 55. In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding the `allowPrivilegeEscalation` parameter to your the `securityContext`, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks.

- Finding ID: `48febe1437c3`
- Category: CWE-732: Incorrect Permission Assignment for Critical Resource
- Severity: Medium
- Confidence: Medium
- Location: `cluster/addons/calico-policy-controller/calico-node-daemonset.yaml:121`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation.allow-privilege-escalation` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cluster/addons/calico-policy-controller/calico-node-daemonset.yaml:121 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation.allow-privilege-escalation` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 56. In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks.

- Finding ID: `497a3f085c90`
- Category: CWE-732: Incorrect Permission Assignment for Critical Resource
- Severity: Medium
- Confidence: Medium
- Location: `cluster/addons/calico-policy-controller/calico-node-vertical-autoscaler-deployment.yaml:22`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cluster/addons/calico-policy-controller/calico-node-vertical-autoscaler-deployment.yaml:22 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 57. Pod may use the node network namespace. This gives the pod access to the loopback device, services listening on localhost, and could be used to snoop on network activity of other pods on the same node. Remove the 'hostNetwork' key to disable this functionality.

- Finding ID: `a084ed832767`
- Category: CWE-406: Insufficient Control of Network Message Volume (Network Amplification)
- Severity: Medium
- Confidence: Medium
- Location: `cluster/addons/calico-policy-controller/typha-deployment.yaml:23`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.hostnetwork-pod.hostnetwork-pod` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cluster/addons/calico-policy-controller/typha-deployment.yaml:23 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.hostnetwork-pod.hostnetwork-pod` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 58. In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks.

- Finding ID: `c5dc9120205a`
- Category: CWE-732: Incorrect Permission Assignment for Critical Resource
- Severity: Medium
- Confidence: Medium
- Location: `cluster/addons/calico-policy-controller/typha-deployment.yaml:27`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cluster/addons/calico-policy-controller/typha-deployment.yaml:27 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 59. In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks.

- Finding ID: `1ed18673e605`
- Category: CWE-732: Incorrect Permission Assignment for Critical Resource
- Severity: Medium
- Confidence: Medium
- Location: `cluster/addons/calico-policy-controller/typha-horizontal-autoscaler-deployment.yaml:25`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cluster/addons/calico-policy-controller/typha-horizontal-autoscaler-deployment.yaml:25 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 60. In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks.

- Finding ID: `fc22e21c1f54`
- Category: CWE-732: Incorrect Permission Assignment for Critical Resource
- Severity: Medium
- Confidence: Medium
- Location: `cluster/addons/calico-policy-controller/typha-vertical-autoscaler-deployment.yaml:22`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cluster/addons/calico-policy-controller/typha-vertical-autoscaler-deployment.yaml:22 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 61. In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks.

- Finding ID: `e315a5dc6350`
- Category: CWE-732: Incorrect Permission Assignment for Critical Resource
- Severity: Medium
- Confidence: Medium
- Location: `cluster/addons/cluster-loadbalancing/glbc/default-svc-controller.yaml:25`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cluster/addons/cluster-loadbalancing/glbc/default-svc-controller.yaml:25 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 62. Container or pod is running in privileged mode. This grants the container the equivalent of root capabilities on the host machine. This can lead to container escapes, privilege escalation, and other security concerns. Remove the 'privileged' key to disable this capability.

- Finding ID: `b28966bb2af1`
- Category: CWE-250: Execution with Unnecessary Privileges
- Severity: Medium
- Confidence: Medium
- Location: `cluster/addons/device-plugins/nvidia-gpu/daemonset.yaml:39`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.privileged-container.privileged-container` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cluster/addons/device-plugins/nvidia-gpu/daemonset.yaml:39 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.privileged-container.privileged-container` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 63. In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding the `allowPrivilegeEscalation` parameter to your the `securityContext`, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks.

- Finding ID: `43b210197749`
- Category: CWE-732: Incorrect Permission Assignment for Critical Resource
- Severity: Medium
- Confidence: Medium
- Location: `cluster/addons/device-plugins/nvidia-gpu/daemonset.yaml:49`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation.allow-privilege-escalation` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cluster/addons/device-plugins/nvidia-gpu/daemonset.yaml:49 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation.allow-privilege-escalation` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 64. In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks.

- Finding ID: `e079ea536b0c`
- Category: CWE-732: Incorrect Permission Assignment for Critical Resource
- Severity: Medium
- Confidence: Medium
- Location: `cluster/addons/dns-horizontal-autoscaler/dns-horizontal-autoscaler.yaml:88`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cluster/addons/dns-horizontal-autoscaler/dns-horizontal-autoscaler.yaml:88 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 65. Pod may use the node network namespace. This gives the pod access to the loopback device, services listening on localhost, and could be used to snoop on network activity of other pods on the same node. Remove the 'hostNetwork' key to disable this functionality.

- Finding ID: `be864231a05b`
- Category: CWE-406: Insufficient Control of Network Message Volume (Network Amplification)
- Severity: Medium
- Confidence: Medium
- Location: `cluster/addons/dns/nodelocaldns/nodelocaldns.yaml:130`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.hostnetwork-pod.hostnetwork-pod` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cluster/addons/dns/nodelocaldns/nodelocaldns.yaml:130 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.hostnetwork-pod.hostnetwork-pod` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 66. In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding the `allowPrivilegeEscalation` parameter to your the `securityContext`, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks.

- Finding ID: `17b9a259679d`
- Category: CWE-732: Incorrect Permission Assignment for Critical Resource
- Severity: Medium
- Confidence: Medium
- Location: `cluster/addons/dns/nodelocaldns/nodelocaldns.yaml:147`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation.allow-privilege-escalation` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cluster/addons/dns/nodelocaldns/nodelocaldns.yaml:147 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation.allow-privilege-escalation` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 67. In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks.

- Finding ID: `c27d31270941`
- Category: CWE-732: Incorrect Permission Assignment for Critical Resource
- Severity: Medium
- Confidence: Medium
- Location: `cluster/addons/fluentd-gcp/event-exporter.yaml:53`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cluster/addons/fluentd-gcp/event-exporter.yaml:53 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 68. In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks.

- Finding ID: `c77cd21235d0`
- Category: CWE-732: Incorrect Permission Assignment for Critical Resource
- Severity: Medium
- Confidence: Medium
- Location: `cluster/addons/fluentd-gcp/event-exporter.yaml:59`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cluster/addons/fluentd-gcp/event-exporter.yaml:59 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 69. In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks.

- Finding ID: `cb58234bcaa8`
- Category: CWE-732: Incorrect Permission Assignment for Critical Resource
- Severity: Medium
- Confidence: Medium
- Location: `cluster/addons/fluentd-gcp/scaler-deployment.yaml:21`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cluster/addons/fluentd-gcp/scaler-deployment.yaml:21 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 70. Pod may use the node network namespace. This gives the pod access to the loopback device, services listening on localhost, and could be used to snoop on network activity of other pods on the same node. Remove the 'hostNetwork' key to disable this functionality.

- Finding ID: `daffa637741c`
- Category: CWE-406: Insufficient Control of Network Message Volume (Network Amplification)
- Severity: Medium
- Confidence: Medium
- Location: `cluster/addons/ip-masq-agent/ip-masq-agent.yaml:29`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.hostnetwork-pod.hostnetwork-pod` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cluster/addons/ip-masq-agent/ip-masq-agent.yaml:29 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.hostnetwork-pod.hostnetwork-pod` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 71. Container or pod is running in privileged mode. This grants the container the equivalent of root capabilities on the host machine. This can lead to container escapes, privilege escalation, and other security concerns. Remove the 'privileged' key to disable this capability.

- Finding ID: `ebab2dc8bb4b`
- Category: CWE-250: Execution with Unnecessary Privileges
- Severity: Medium
- Confidence: Medium
- Location: `cluster/addons/ip-masq-agent/ip-masq-agent.yaml:31`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.privileged-container.privileged-container` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cluster/addons/ip-masq-agent/ip-masq-agent.yaml:31 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.privileged-container.privileged-container` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 72. In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding the `allowPrivilegeEscalation` parameter to your the `securityContext`, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks.

- Finding ID: `3657fd53d60e`
- Category: CWE-732: Incorrect Permission Assignment for Critical Resource
- Severity: Medium
- Confidence: Medium
- Location: `cluster/addons/ip-masq-agent/ip-masq-agent.yaml:40`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation.allow-privilege-escalation` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cluster/addons/ip-masq-agent/ip-masq-agent.yaml:40 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation.allow-privilege-escalation` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 73. In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks.

- Finding ID: `fb3c36bf4570`
- Category: CWE-732: Incorrect Permission Assignment for Critical Resource
- Severity: Medium
- Confidence: Medium
- Location: `cluster/addons/metadata-agent/stackdriver/metadata-agent.yaml:38`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cluster/addons/metadata-agent/stackdriver/metadata-agent.yaml:38 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 74. In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks.

- Finding ID: `9755d4a446e6`
- Category: CWE-732: Incorrect Permission Assignment for Critical Resource
- Severity: Medium
- Confidence: Medium
- Location: `cluster/addons/metadata-agent/stackdriver/metadata-agent.yaml:103`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cluster/addons/metadata-agent/stackdriver/metadata-agent.yaml:103 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 75. Pod may use the node network namespace. This gives the pod access to the loopback device, services listening on localhost, and could be used to snoop on network activity of other pods on the same node. Remove the 'hostNetwork' key to disable this functionality.

- Finding ID: `46fbcc02bb98`
- Category: CWE-406: Insufficient Control of Network Message Volume (Network Amplification)
- Severity: Medium
- Confidence: Medium
- Location: `cluster/addons/metadata-proxy/gce/metadata-proxy.yaml:37`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.hostnetwork-pod.hostnetwork-pod` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cluster/addons/metadata-proxy/gce/metadata-proxy.yaml:37 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.hostnetwork-pod.hostnetwork-pod` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 76. Container or pod is running in privileged mode. This grants the container the equivalent of root capabilities on the host machine. This can lead to container escapes, privilege escalation, and other security concerns. Remove the 'privileged' key to disable this capability.

- Finding ID: `ff9ffc137221`
- Category: CWE-250: Execution with Unnecessary Privileges
- Severity: Medium
- Confidence: Medium
- Location: `cluster/addons/metadata-proxy/gce/metadata-proxy.yaml:45`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.privileged-container.privileged-container` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cluster/addons/metadata-proxy/gce/metadata-proxy.yaml:45 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.privileged-container.privileged-container` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 77. In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding the `allowPrivilegeEscalation` parameter to your the `securityContext`, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks.

- Finding ID: `01e30d28f452`
- Category: CWE-732: Incorrect Permission Assignment for Critical Resource
- Severity: Medium
- Confidence: Medium
- Location: `cluster/addons/metadata-proxy/gce/metadata-proxy.yaml:48`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation.allow-privilege-escalation` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cluster/addons/metadata-proxy/gce/metadata-proxy.yaml:48 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation.allow-privilege-escalation` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 78. In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks.

- Finding ID: `9a1820b772ff`
- Category: CWE-732: Incorrect Permission Assignment for Critical Resource
- Severity: Medium
- Confidence: Medium
- Location: `cluster/addons/metadata-proxy/gce/metadata-proxy.yaml:59`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cluster/addons/metadata-proxy/gce/metadata-proxy.yaml:59 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 79. In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks.

- Finding ID: `fe49c3f58fab`
- Category: CWE-732: Incorrect Permission Assignment for Critical Resource
- Severity: Medium
- Confidence: Medium
- Location: `cluster/addons/metrics-server/metrics-server-deployment.yaml:52`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cluster/addons/metrics-server/metrics-server-deployment.yaml:52 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 80. In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks.

- Finding ID: `85b045da7aac`
- Category: CWE-732: Incorrect Permission Assignment for Critical Resource
- Severity: Medium
- Confidence: Medium
- Location: `cluster/addons/metrics-server/metrics-server-deployment.yaml:83`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cluster/addons/metrics-server/metrics-server-deployment.yaml:83 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 81. Container or pod is running in privileged mode. This grants the container the equivalent of root capabilities on the host machine. This can lead to container escapes, privilege escalation, and other security concerns. Remove the 'privileged' key to disable this capability.

- Finding ID: `463fce0a605c`
- Category: CWE-250: Execution with Unnecessary Privileges
- Severity: Medium
- Confidence: Medium
- Location: `cluster/addons/node-problem-detector/npd.yaml:49`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.privileged-container.privileged-container` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cluster/addons/node-problem-detector/npd.yaml:49 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.privileged-container.privileged-container` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 82. In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding the `allowPrivilegeEscalation` parameter to your the `securityContext`, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks.

- Finding ID: `07e1eb8a68ce`
- Category: CWE-732: Incorrect Permission Assignment for Critical Resource
- Severity: Medium
- Confidence: Medium
- Location: `cluster/addons/node-problem-detector/npd.yaml:55`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation.allow-privilege-escalation` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cluster/addons/node-problem-detector/npd.yaml:55 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation.allow-privilege-escalation` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 83. In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks.

- Finding ID: `3eaa94b6b532`
- Category: CWE-732: Incorrect Permission Assignment for Critical Resource
- Severity: Medium
- Confidence: Medium
- Location: `cluster/addons/volumesnapshots/volume-snapshot-controller/volume-snapshot-controller-deployment.yaml:24`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cluster/addons/volumesnapshots/volume-snapshot-controller/volume-snapshot-controller-deployment.yaml:24 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 84. The special variable IFS affects how splitting takes place when expanding unquoted variables. Don't set it globally. Prefer a dedicated utility such as 'cut' or 'awk' if you need to split input data. If you must use 'read', set IFS locally using e.g. 'IFS="," read -a my_array'.

- Finding ID: `200d576fdf36`
- Category: CWE-20: Improper Input Validation
- Severity: Medium
- Confidence: Medium
- Location: `cluster/common.sh:80`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `bash.lang.security.ifs-tampering.ifs-tampering` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cluster/common.sh:80 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `bash.lang.security.ifs-tampering.ifs-tampering` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 85. The special variable IFS affects how splitting takes place when expanding unquoted variables. Don't set it globally. Prefer a dedicated utility such as 'cut' or 'awk' if you need to split input data. If you must use 'read', set IFS locally using e.g. 'IFS="," read -a my_array'.

- Finding ID: `85b8f8d28a06`
- Category: CWE-20: Improper Input Validation
- Severity: Medium
- Confidence: Medium
- Location: `cluster/common.sh:87`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `bash.lang.security.ifs-tampering.ifs-tampering` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cluster/common.sh:87 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `bash.lang.security.ifs-tampering.ifs-tampering` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 86. Pod may use the node network namespace. This gives the pod access to the loopback device, services listening on localhost, and could be used to snoop on network activity of other pods on the same node. Remove the 'hostNetwork' key to disable this functionality.

- Finding ID: `2c4b11bbaee7`
- Category: CWE-406: Insufficient Control of Network Message Volume (Network Amplification)
- Severity: Medium
- Confidence: Medium
- Location: `cluster/gce/manifests/kube-addon-manager.yaml:16`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.hostnetwork-pod.hostnetwork-pod` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cluster/gce/manifests/kube-addon-manager.yaml:16 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.hostnetwork-pod.hostnetwork-pod` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 87. Pod may use the node network namespace. This gives the pod access to the loopback device, services listening on localhost, and could be used to snoop on network activity of other pods on the same node. Remove the 'hostNetwork' key to disable this functionality.

- Finding ID: `73695c6ec6c1`
- Category: CWE-406: Insufficient Control of Network Message Volume (Network Amplification)
- Severity: Medium
- Confidence: Medium
- Location: `cluster/images/etcd-version-monitor/etcd-version-monitor.yaml:7`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.hostnetwork-pod.hostnetwork-pod` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cluster/images/etcd-version-monitor/etcd-version-monitor.yaml:7 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.hostnetwork-pod.hostnetwork-pod` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 88. In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks.

- Finding ID: `c9f3d9eadcfd`
- Category: CWE-732: Incorrect Permission Assignment for Critical Resource
- Severity: Medium
- Confidence: Medium
- Location: `cluster/images/etcd-version-monitor/etcd-version-monitor.yaml:9`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cluster/images/etcd-version-monitor/etcd-version-monitor.yaml:9 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 89. In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks.

- Finding ID: `e08fec3ced29`
- Category: CWE-732: Incorrect Permission Assignment for Critical Resource
- Severity: Medium
- Confidence: Medium
- Location: `cluster/log-dump/logexporter-daemonset.yaml:38`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cluster/log-dump/logexporter-daemonset.yaml:38 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 90. When working with web applications that involve rendering user-generated  content, it's important to properly escape any HTML content to prevent  Cross-Site Scripting (XSS) attacks. In Go, the `text/template` package does  not automatically escape HTML content, which can leave your application  vulnerable to these types of attacks. To mitigate this risk, it's  recommended to use the `html/template` package instead, which provides  built-in functionality for HTML escaping. By using `html/template` to render  your HTML content, you can help to ensure that your web application is more  secure and less susceptible to XSS vulnerabilities.

- Finding ID: `88f02779af85`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `cmd/kubeadm/app/cmd/join.go:25`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.import-text-template.import-text-template` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cmd/kubeadm/app/cmd/join.go:25 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.import-text-template.import-text-template` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 91. When working with web applications that involve rendering user-generated  content, it's important to properly escape any HTML content to prevent  Cross-Site Scripting (XSS) attacks. In Go, the `text/template` package does  not automatically escape HTML content, which can leave your application  vulnerable to these types of attacks. To mitigate this risk, it's  recommended to use the `html/template` package instead, which provides  built-in functionality for HTML escaping. By using `html/template` to render  your HTML content, you can help to ensure that your web application is more  secure and less susceptible to XSS vulnerabilities.

- Finding ID: `33f8cfd68e37`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `cmd/kubeadm/app/cmd/phases/init/showjoincommand.go:21`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.import-text-template.import-text-template` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cmd/kubeadm/app/cmd/phases/init/showjoincommand.go:21 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.import-text-template.import-text-template` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 92. When working with web applications that involve rendering user-generated  content, it's important to properly escape any HTML content to prevent  Cross-Site Scripting (XSS) attacks. In Go, the `text/template` package does  not automatically escape HTML content, which can leave your application  vulnerable to these types of attacks. To mitigate this risk, it's  recommended to use the `html/template` package instead, which provides  built-in functionality for HTML escaping. By using `html/template` to render  your HTML content, you can help to ensure that your web application is more  secure and less susceptible to XSS vulnerabilities.

- Finding ID: `ea9eaea5993b`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `cmd/kubeadm/app/cmd/phases/init/waitcontrolplane.go:22`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.import-text-template.import-text-template` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cmd/kubeadm/app/cmd/phases/init/waitcontrolplane.go:22 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.import-text-template.import-text-template` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 93. When working with web applications that involve rendering user-generated  content, it's important to properly escape any HTML content to prevent  Cross-Site Scripting (XSS) attacks. In Go, the `text/template` package does  not automatically escape HTML content, which can leave your application  vulnerable to these types of attacks. To mitigate this risk, it's  recommended to use the `html/template` package instead, which provides  built-in functionality for HTML escaping. By using `html/template` to render  your HTML content, you can help to ensure that your web application is more  secure and less susceptible to XSS vulnerabilities.

- Finding ID: `1d9f276fca2a`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `cmd/kubeadm/app/cmd/phases/join/preflight.go:22`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.import-text-template.import-text-template` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cmd/kubeadm/app/cmd/phases/join/preflight.go:22 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.import-text-template.import-text-template` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 94. When working with web applications that involve rendering user-generated  content, it's important to properly escape any HTML content to prevent  Cross-Site Scripting (XSS) attacks. In Go, the `text/template` package does  not automatically escape HTML content, which can leave your application  vulnerable to these types of attacks. To mitigate this risk, it's  recommended to use the `html/template` package instead, which provides  built-in functionality for HTML escaping. By using `html/template` to render  your HTML content, you can help to ensure that your web application is more  secure and less susceptible to XSS vulnerabilities.

- Finding ID: `8c24301da542`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `cmd/kubeadm/app/util/template.go:21`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.import-text-template.import-text-template` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cmd/kubeadm/app/util/template.go:21 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.import-text-template.import-text-template` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 95. The special variable IFS affects how splitting takes place when expanding unquoted variables. Don't set it globally. Prefer a dedicated utility such as 'cut' or 'awk' if you need to split input data. If you must use 'read', set IFS locally using e.g. 'IFS="," read -a my_array'.

- Finding ID: `13167ce1d0f7`
- Category: CWE-20: Improper Input Validation
- Severity: Medium
- Confidence: Medium
- Location: `hack/cherry_pick_pull.sh:91`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `bash.lang.security.ifs-tampering.ifs-tampering` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | hack/cherry_pick_pull.sh:91 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `bash.lang.security.ifs-tampering.ifs-tampering` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 96. The special variable IFS affects how splitting takes place when expanding unquoted variables. Don't set it globally. Prefer a dedicated utility such as 'cut' or 'awk' if you need to split input data. If you must use 'read', set IFS locally using e.g. 'IFS="," read -a my_array'.

- Finding ID: `f2a13154092b`
- Category: CWE-20: Improper Input Validation
- Severity: Medium
- Confidence: Medium
- Location: `hack/lib/util.sh:657`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `bash.lang.security.ifs-tampering.ifs-tampering` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | hack/lib/util.sh:657 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `bash.lang.security.ifs-tampering.ifs-tampering` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 97. The special variable IFS affects how splitting takes place when expanding unquoted variables. Don't set it globally. Prefer a dedicated utility such as 'cut' or 'awk' if you need to split input data. If you must use 'read', set IFS locally using e.g. 'IFS="," read -a my_array'.

- Finding ID: `8b4458c34efc`
- Category: CWE-20: Improper Input Validation
- Severity: Medium
- Confidence: Medium
- Location: `hack/update-generated-protobuf-dockerized.sh:46`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `bash.lang.security.ifs-tampering.ifs-tampering` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | hack/update-generated-protobuf-dockerized.sh:46 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `bash.lang.security.ifs-tampering.ifs-tampering` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 98. The special variable IFS affects how splitting takes place when expanding unquoted variables. Don't set it globally. Prefer a dedicated utility such as 'cut' or 'awk' if you need to split input data. If you must use 'read', set IFS locally using e.g. 'IFS="," read -a my_array'.

- Finding ID: `9bef73cdcc69`
- Category: CWE-20: Improper Input Validation
- Severity: Medium
- Confidence: Medium
- Location: `hack/verify-import-boss.sh:46`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `bash.lang.security.ifs-tampering.ifs-tampering` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | hack/verify-import-boss.sh:46 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `bash.lang.security.ifs-tampering.ifs-tampering` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 99. The special variable IFS affects how splitting takes place when expanding unquoted variables. Don't set it globally. Prefer a dedicated utility such as 'cut' or 'awk' if you need to split input data. If you must use 'read', set IFS locally using e.g. 'IFS="," read -a my_array'.

- Finding ID: `3c88e7962b7c`
- Category: CWE-20: Improper Input Validation
- Severity: Medium
- Confidence: Medium
- Location: `hack/verify-no-vendor-cycles.sh:32`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `bash.lang.security.ifs-tampering.ifs-tampering` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | hack/verify-no-vendor-cycles.sh:32 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `bash.lang.security.ifs-tampering.ifs-tampering` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 100. The special variable IFS affects how splitting takes place when expanding unquoted variables. Don't set it globally. Prefer a dedicated utility such as 'cut' or 'awk' if you need to split input data. If you must use 'read', set IFS locally using e.g. 'IFS="," read -a my_array'.

- Finding ID: `aa6a15671734`
- Category: CWE-20: Improper Input Validation
- Severity: Medium
- Confidence: Medium
- Location: `hack/verify-shellcheck.sh:50`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `bash.lang.security.ifs-tampering.ifs-tampering` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | hack/verify-shellcheck.sh:50 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `bash.lang.security.ifs-tampering.ifs-tampering` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 101. If an attacker can supply values that the application then uses to determine which method or field to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner.

- Finding ID: `746bbee28b6f`
- Category: CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection')
- Severity: Medium
- Confidence: Medium
- Location: `pkg/apis/core/fuzzer/fuzzer.go:324`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.unsafe-reflect-by-name.unsafe-reflect-by-name` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | pkg/apis/core/fuzzer/fuzzer.go:324 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.unsafe-reflect-by-name.unsafe-reflect-by-name` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 102. Downcasting or changing sign of an integer with `int32` method

- Finding ID: `ae239f5f359d`
- Category: CWE-681: Incorrect Conversion between Numeric Types
- Severity: Medium
- Confidence: Medium
- Location: `pkg/controller/deployment/util/deployment_util.go:393`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.string-to-int-signedness-cast.string-to-int-signedness-cast` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | pkg/controller/deployment/util/deployment_util.go:393 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.string-to-int-signedness-cast.string-to-int-signedness-cast` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 103. Downcasting or changing sign of an integer with `int32` method

- Finding ID: `65271e0f280e`
- Category: CWE-681: Incorrect Conversion between Numeric Types
- Severity: Medium
- Confidence: Medium
- Location: `pkg/controller/deployment/util/deployment_util.go:820`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.string-to-int-signedness-cast.string-to-int-signedness-cast` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | pkg/controller/deployment/util/deployment_util.go:820 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.string-to-int-signedness-cast.string-to-int-signedness-cast` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 104. Detected directly writing or similar in 'http.ResponseWriter.write()'. This bypasses HTML escaping that prevents cross-site scripting vulnerabilities. Instead, use the 'html/template' package and render data using 'template.Execute()'.

- Finding ID: `7cca84d14945`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `pkg/controller/garbagecollector/dump.go:341`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.no-direct-write-to-responsewriter.no-direct-write-to-responsewriter` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | pkg/controller/garbagecollector/dump.go:341 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.no-direct-write-to-responsewriter.no-direct-write-to-responsewriter` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 105. Downcasting or changing sign of an integer with `$CAST_METHOD` method

- Finding ID: `654ccbf0ceda`
- Category: CWE-681: Incorrect Conversion between Numeric Types
- Severity: Medium
- Confidence: Medium
- Location: `pkg/controller/history/controller_history.go:119`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.string-to-int-signedness-cast.string-to-int-signedness-cast` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | pkg/controller/history/controller_history.go:119 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.string-to-int-signedness-cast.string-to-int-signedness-cast` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 106. Downcasting or changing sign of an integer with `$CAST_METHOD` method

- Finding ID: `8d01fea7d886`
- Category: CWE-681: Incorrect Conversion between Numeric Types
- Severity: Medium
- Confidence: Medium
- Location: `pkg/controller/history/controller_history.go:126`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.string-to-int-signedness-cast.string-to-int-signedness-cast` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | pkg/controller/history/controller_history.go:126 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.string-to-int-signedness-cast.string-to-int-signedness-cast` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 107. Downcasting or changing sign of an integer with `int32` method

- Finding ID: `f37ccd847a7f`
- Category: CWE-681: Incorrect Conversion between Numeric Types
- Severity: Medium
- Confidence: Medium
- Location: `pkg/controller/job/indexed_job_utils.go:444`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.string-to-int-signedness-cast.string-to-int-signedness-cast` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | pkg/controller/job/indexed_job_utils.go:444 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.string-to-int-signedness-cast.string-to-int-signedness-cast` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 108. Iteration over a possibly empty map `missingSetResourceToContainerNames`. This is likely a bug or redundant code

- Finding ID: `21086aad01f7`
- Category: CWE-665: Improper Initialization
- Severity: Medium
- Confidence: Medium
- Location: `pkg/quota/v1/evaluator/core/pods.go:130`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.iterate-over-empty-map.iterate-over-empty-map` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | pkg/quota/v1/evaluator/core/pods.go:130 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.iterate-over-empty-map.iterate-over-empty-map` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 109. Detected directly writing or similar in 'http.ResponseWriter.write()'. This bypasses HTML escaping that prevents cross-site scripting vulnerabilities. Instead, use the 'html/template' package and render data using 'template.Execute()'.

- Finding ID: `8ae54ffefea6`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `pkg/routes/openidmetadata.go:100`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.no-direct-write-to-responsewriter.no-direct-write-to-responsewriter` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | pkg/routes/openidmetadata.go:100 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.no-direct-write-to-responsewriter.no-direct-write-to-responsewriter` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 110. Detected directly writing or similar in 'http.ResponseWriter.write()'. This bypasses HTML escaping that prevents cross-site scripting vulnerabilities. Instead, use the 'html/template' package and render data using 'template.Execute()'.

- Finding ID: `42db5279e048`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `pkg/routes/openidmetadata.go:110`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.no-direct-write-to-responsewriter.no-direct-write-to-responsewriter` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | pkg/routes/openidmetadata.go:110 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.no-direct-write-to-responsewriter.no-direct-write-to-responsewriter` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 111. Downcasting or changing sign of an integer with `int32` method

- Finding ID: `318ac0ae638a`
- Category: CWE-681: Incorrect Conversion between Numeric Types
- Severity: Medium
- Confidence: Medium
- Location: `pkg/volume/fc/fc_util.go:177`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.string-to-int-signedness-cast.string-to-int-signedness-cast` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | pkg/volume/fc/fc_util.go:177 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.string-to-int-signedness-cast.string-to-int-signedness-cast` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 112. Deserializing into `interface{}` allows arbitrary data structures and types, which can lead to security vulnerabilities (CWE-502). Use a concrete struct type instead.

- Finding ID: `d5b20558b266`
- Category: CWE-502: Deserialization of Untrusted Data
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/apiextensions-apiserver/pkg/apis/apiextensions/v1/conversion.go:60`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.deserialization.unsafe-deserialization-interface.go-unsafe-deserialization-interface` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/apiextensions-apiserver/pkg/apis/apiextensions/v1/conversion.go:60 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.deserialization.unsafe-deserialization-interface.go-unsafe-deserialization-interface` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 113. Deserializing into `interface{}` allows arbitrary data structures and types, which can lead to security vulnerabilities (CWE-502). Use a concrete struct type instead.

- Finding ID: `c24e7ae4d432`
- Category: CWE-502: Deserialization of Untrusted Data
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/apiextensions-apiserver/pkg/apis/apiextensions/v1beta1/conversion.go:59`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.deserialization.unsafe-deserialization-interface.go-unsafe-deserialization-interface` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/apiextensions-apiserver/pkg/apis/apiextensions/v1beta1/conversion.go:59 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.deserialization.unsafe-deserialization-interface.go-unsafe-deserialization-interface` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 114. Downcasting or changing sign of an integer with `int32` method

- Finding ID: `3359b1dc08c8`
- Category: CWE-681: Incorrect Conversion between Numeric Types
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/apimachinery/pkg/api/resource/suffix.go:190`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.string-to-int-signedness-cast.string-to-int-signedness-cast` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/apimachinery/pkg/api/resource/suffix.go:190 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.string-to-int-signedness-cast.string-to-int-signedness-cast` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 115. If an attacker can supply values that the application then uses to determine which method or field to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner.

- Finding ID: `3f19e3437311`
- Category: CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection')
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/apimachinery/pkg/runtime/helper.go:52`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.unsafe-reflect-by-name.unsafe-reflect-by-name` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/apimachinery/pkg/runtime/helper.go:52 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.unsafe-reflect-by-name.unsafe-reflect-by-name` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 116. If an attacker can supply values that the application then uses to determine which method or field to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner.

- Finding ID: `6e496444f38b`
- Category: CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection')
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/apimachinery/pkg/runtime/helper.go:71`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.unsafe-reflect-by-name.unsafe-reflect-by-name` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/apimachinery/pkg/runtime/helper.go:71 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.unsafe-reflect-by-name.unsafe-reflect-by-name` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 117. If an attacker can supply values that the application then uses to determine which method or field to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner.

- Finding ID: `d1cfcc5a8b8f`
- Category: CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection')
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/apimachinery/pkg/runtime/helper.go:94`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.unsafe-reflect-by-name.unsafe-reflect-by-name` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/apimachinery/pkg/runtime/helper.go:94 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.unsafe-reflect-by-name.unsafe-reflect-by-name` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 118. In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks.

- Finding ID: `91f11061f025`
- Category: CWE-732: Incorrect Permission Assignment for Critical Resource
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/apimachinery/pkg/util/managedfields/pod.yaml:49`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/apimachinery/pkg/util/managedfields/pod.yaml:49 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 119. If an attacker can supply values that the application then uses to determine which method or field to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner.

- Finding ID: `2a575001927f`
- Category: CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection')
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/apiserver/pkg/cel/value.go:243`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.unsafe-reflect-by-name.unsafe-reflect-by-name` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/apiserver/pkg/cel/value.go:243 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.unsafe-reflect-by-name.unsafe-reflect-by-name` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 120. In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks.

- Finding ID: `aaebd21722af`
- Category: CWE-732: Incorrect Permission Assignment for Critical Resource
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/apiserver/pkg/endpoints/handlers/fieldmanager/pod.yaml:49`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/apiserver/pkg/endpoints/handlers/fieldmanager/pod.yaml:49 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 121. Detected directly writing or similar in 'http.ResponseWriter.write()'. This bypasses HTML escaping that prevents cross-site scripting vulnerabilities. Instead, use the 'html/template' package and render data using 'template.Execute()'.

- Finding ID: `a37bc7106bfe`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/apiserver/pkg/endpoints/handlers/responsewriters/writers.go:342`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.no-direct-write-to-responsewriter.no-direct-write-to-responsewriter` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/apiserver/pkg/endpoints/handlers/responsewriters/writers.go:342 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.no-direct-write-to-responsewriter.no-direct-write-to-responsewriter` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 122. If an attacker can supply values that the application then uses to determine which method or field to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner.

- Finding ID: `9896d48d3f6d`
- Category: CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection')
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/apiserver/pkg/endpoints/installer.go:1141`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.unsafe-reflect-by-name.unsafe-reflect-by-name` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/apiserver/pkg/endpoints/installer.go:1141 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.unsafe-reflect-by-name.unsafe-reflect-by-name` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 123. Downcasting or changing sign of an integer with `$CAST_METHOD` method

- Finding ID: `06555a1df3f7`
- Category: CWE-681: Incorrect Conversion between Numeric Types
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/apiserver/pkg/storage/cacher/cacher.go:1277`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.string-to-int-signedness-cast.string-to-int-signedness-cast` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/apiserver/pkg/storage/cacher/cacher.go:1277 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.string-to-int-signedness-cast.string-to-int-signedness-cast` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 124. In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks.

- Finding ID: `8bc120353224`
- Category: CWE-732: Incorrect Permission Assignment for Critical Resource
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/cli-runtime/artifacts/guestbook/frontend-controller.yaml:14`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/cli-runtime/artifacts/guestbook/frontend-controller.yaml:14 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 125. In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks.

- Finding ID: `7c955b3b058e`
- Category: CWE-732: Incorrect Permission Assignment for Critical Resource
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/cli-runtime/artifacts/guestbook/redis-master-controller.yaml:19`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/cli-runtime/artifacts/guestbook/redis-master-controller.yaml:19 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 126. In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks.

- Finding ID: `2ad5bdd00b6a`
- Category: CWE-732: Incorrect Permission Assignment for Critical Resource
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/cli-runtime/artifacts/guestbook/redis-slave-controller.yaml:19`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/cli-runtime/artifacts/guestbook/redis-slave-controller.yaml:19 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 127. In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks.

- Finding ID: `4eab9e2a3ac0`
- Category: CWE-732: Incorrect Permission Assignment for Critical Resource
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/cli-runtime/artifacts/kitten-rc.yaml:17`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/cli-runtime/artifacts/kitten-rc.yaml:17 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 128. In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks.

- Finding ID: `88f611e2213d`
- Category: CWE-732: Incorrect Permission Assignment for Critical Resource
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/cli-runtime/artifacts/kustomization/deployment.yaml:13`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/cli-runtime/artifacts/kustomization/deployment.yaml:13 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 129. In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks.

- Finding ID: `c82ffd13f4e8`
- Category: CWE-732: Incorrect Permission Assignment for Critical Resource
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/cli-runtime/artifacts/oddly-named-file[x].yaml:9`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/cli-runtime/artifacts/oddly-named-file[x].yaml:9 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 130. In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks.

- Finding ID: `4c53f8b5b47b`
- Category: CWE-732: Incorrect Permission Assignment for Critical Resource
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/cli-runtime/artifacts/pod.yaml:10`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/cli-runtime/artifacts/pod.yaml:10 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 131. In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks.

- Finding ID: `e54800828986`
- Category: CWE-732: Incorrect Permission Assignment for Critical Resource
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/cli-runtime/artifacts/redis-master-controller.yaml:19`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/cli-runtime/artifacts/redis-master-controller.yaml:19 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 132. When working with web applications that involve rendering user-generated  content, it's important to properly escape any HTML content to prevent  Cross-Site Scripting (XSS) attacks. In Go, the `text/template` package does  not automatically escape HTML content, which can leave your application  vulnerable to these types of attacks. To mitigate this risk, it's  recommended to use the `html/template` package instead, which provides  built-in functionality for HTML escaping. By using `html/template` to render  your HTML content, you can help to ensure that your web application is more  secure and less susceptible to XSS vulnerabilities.

- Finding ID: `33506c2e98cf`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/cli-runtime/pkg/printers/template.go:24`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.import-text-template.import-text-template` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/cli-runtime/pkg/printers/template.go:24 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.import-text-template.import-text-template` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 133. If an attacker can supply values that the application then uses to determine which method or field to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner.

- Finding ID: `e870a9641c90`
- Category: CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection')
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/client-go/util/jsonpath/jsonpath.go:389`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.unsafe-reflect-by-name.unsafe-reflect-by-name` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/client-go/util/jsonpath/jsonpath.go:389 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.unsafe-reflect-by-name.unsafe-reflect-by-name` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 134. The special variable IFS affects how splitting takes place when expanding unquoted variables. Don't set it globally. Prefer a dedicated utility such as 'cut' or 'awk' if you need to split input data. If you must use 'read', set IFS locally using e.g. 'IFS="," read -a my_array'.

- Finding ID: `144549c718be`
- Category: CWE-20: Improper Input Validation
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/code-generator/generate-internal-groups.sh:102`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `bash.lang.security.ifs-tampering.ifs-tampering` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/code-generator/generate-internal-groups.sh:102 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `bash.lang.security.ifs-tampering.ifs-tampering` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 135. Detected directly writing or similar in 'http.ResponseWriter.write()'. This bypasses HTML escaping that prevents cross-site scripting vulnerabilities. Instead, use the 'html/template' package and render data using 'template.Execute()'.

- Finding ID: `259076ef02a3`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/component-base/configz/configz.go:123`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.no-direct-write-to-responsewriter.no-direct-write-to-responsewriter` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/component-base/configz/configz.go:123 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.no-direct-write-to-responsewriter.no-direct-write-to-responsewriter` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 136. Downcasting or changing sign of an integer with `int32` method

- Finding ID: `f6458f436554`
- Category: CWE-681: Incorrect Conversion between Numeric Types
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/csi-translation-lib/plugins/aws_ebs.go:185`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.string-to-int-signedness-cast.string-to-int-signedness-cast` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/csi-translation-lib/plugins/aws_ebs.go:185 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.string-to-int-signedness-cast.string-to-int-signedness-cast` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 137. Downcasting or changing sign of an integer with `int32` method

- Finding ID: `0458051cd1bd`
- Category: CWE-681: Incorrect Conversion between Numeric Types
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/csi-translation-lib/plugins/gce_pd.go:287`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.string-to-int-signedness-cast.string-to-int-signedness-cast` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/csi-translation-lib/plugins/gce_pd.go:287 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.string-to-int-signedness-cast.string-to-int-signedness-cast` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 138. Variable `claim` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference

- Finding ID: `430c3be9d938`
- Category: CWE-665: Improper Initialization
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/dynamic-resource-allocation/controller/controller.go:592`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/dynamic-resource-allocation/controller/controller.go:592 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 139. Pod may use the node network namespace. This gives the pod access to the loopback device, services listening on localhost, and could be used to snoop on network activity of other pods on the same node. Remove the 'hostNetwork' key to disable this functionality.

- Finding ID: `0c233178dc2b`
- Category: CWE-406: Insufficient Control of Network Message Volume (Network Amplification)
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/kms/internal/plugins/mock/kms.yaml:10`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.hostnetwork-pod.hostnetwork-pod` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/kms/internal/plugins/mock/kms.yaml:10 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.hostnetwork-pod.hostnetwork-pod` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 140. In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks.

- Finding ID: `0b7d08fb79e1`
- Category: CWE-732: Incorrect Permission Assignment for Critical Resource
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/kms/internal/plugins/mock/kms.yaml:12`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/kms/internal/plugins/mock/kms.yaml:12 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 141. Pod may use the node network namespace. This gives the pod access to the loopback device, services listening on localhost, and could be used to snoop on network activity of other pods on the same node. Remove the 'hostNetwork' key to disable this functionality.

- Finding ID: `c66ed7fd6d00`
- Category: CWE-406: Insufficient Control of Network Message Volume (Network Amplification)
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/kube-aggregator/artifacts/hostpath-pods/insecure-etcd-pod.yaml:7`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.hostnetwork-pod.hostnetwork-pod` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/kube-aggregator/artifacts/hostpath-pods/insecure-etcd-pod.yaml:7 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.hostnetwork-pod.hostnetwork-pod` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 142. In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks.

- Finding ID: `3b9621c67648`
- Category: CWE-732: Incorrect Permission Assignment for Critical Resource
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/kube-aggregator/artifacts/hostpath-pods/insecure-etcd-pod.yaml:9`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/kube-aggregator/artifacts/hostpath-pods/insecure-etcd-pod.yaml:9 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 143. In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks.

- Finding ID: `a368de557513`
- Category: CWE-732: Incorrect Permission Assignment for Critical Resource
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/kube-aggregator/artifacts/self-contained/etcd-pod.yaml:17`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/kube-aggregator/artifacts/self-contained/etcd-pod.yaml:17 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 144. In Kubernetes, each pod runs in its own isolated environment with its own set of security policies. However, certain container images may contain `setuid` or `setgid` binaries that could allow an attacker to perform privilege escalation and gain access to sensitive resources. To mitigate this risk, it's recommended to add a `securityContext` to the container in the pod, with the parameter `allowPrivilegeEscalation` set to `false`. This will prevent the container from running any privileged processes and limit the impact of any potential attacks. By adding a `securityContext` to your Kubernetes pod, you can help to ensure that your containerized applications are more secure and less vulnerable to privilege escalation attacks.

- Finding ID: `285b5efdcfd3`
- Category: CWE-732: Incorrect Permission Assignment for Critical Resource
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/kube-aggregator/artifacts/self-contained/kubernetes-discover-pod.yaml:17`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/kube-aggregator/artifacts/self-contained/kubernetes-discover-pod.yaml:17 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.allow-privilege-escalation-no-securitycontext.allow-privilege-escalation-no-securitycontext` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 145. Detected a possible denial-of-service via a zip bomb attack. By limiting the max bytes read, you can mitigate this attack. `io.CopyN()` can specify a size. 

- Finding ID: `6e492c3e8935`
- Category: CWE-400: Uncontrolled Resource Consumption
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/kubectl/pkg/cmd/cp/cp.go:544`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.decompression_bomb.potential-dos-via-decompression-bomb` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/kubectl/pkg/cmd/cp/cp.go:544 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.decompression_bomb.potential-dos-via-decompression-bomb` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 146. Downcasting or changing sign of an integer with `int32` method

- Finding ID: `45346670647a`
- Category: CWE-681: Incorrect Conversion between Numeric Types
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/kubectl/pkg/cmd/create/create_service.go:400`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.string-to-int-signedness-cast.string-to-int-signedness-cast` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/kubectl/pkg/cmd/create/create_service.go:400 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.string-to-int-signedness-cast.string-to-int-signedness-cast` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 147. Downcasting or changing sign of an integer with `int32` method

- Finding ID: `6f18bdd76ce6`
- Category: CWE-681: Incorrect Conversion between Numeric Types
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/kubectl/pkg/cmd/portforward/portforward.go:167`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.string-to-int-signedness-cast.string-to-int-signedness-cast` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/kubectl/pkg/cmd/portforward/portforward.go:167 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.string-to-int-signedness-cast.string-to-int-signedness-cast` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 148. When working with web applications that involve rendering user-generated  content, it's important to properly escape any HTML content to prevent  Cross-Site Scripting (XSS) attacks. In Go, the `text/template` package does  not automatically escape HTML content, which can leave your application  vulnerable to these types of attacks. To mitigate this risk, it's  recommended to use the `html/template` package instead, which provides  built-in functionality for HTML escaping. By using `html/template` to render  your HTML content, you can help to ensure that your web application is more  secure and less susceptible to XSS vulnerabilities.

- Finding ID: `701b4ce25192`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/kubectl/pkg/explain/v2/funcs.go:26`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.import-text-template.import-text-template` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/kubectl/pkg/explain/v2/funcs.go:26 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.import-text-template.import-text-template` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 149. When working with web applications that involve rendering user-generated  content, it's important to properly escape any HTML content to prevent  Cross-Site Scripting (XSS) attacks. In Go, the `text/template` package does  not automatically escape HTML content, which can leave your application  vulnerable to these types of attacks. To mitigate this risk, it's  recommended to use the `html/template` package instead, which provides  built-in functionality for HTML escaping. By using `html/template` to render  your HTML content, you can help to ensure that your web application is more  secure and less susceptible to XSS vulnerabilities.

- Finding ID: `78582daec072`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/kubectl/pkg/explain/v2/generator.go:22`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.import-text-template.import-text-template` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/kubectl/pkg/explain/v2/generator.go:22 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.import-text-template.import-text-template` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 150. Detected template variable interpolation in an HTML tag. This is potentially vulnerable to cross-site scripting (XSS) attacks because a malicious actor has control over HTML but without the need to use escaped characters. Use explicit tags instead.

- Finding ID: `43a8347538eb`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/kubectl/pkg/explain/v2/templates/plaintext.tmpl:112`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.no-interpolation-in-tag.no-interpolation-in-tag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/kubectl/pkg/explain/v2/templates/plaintext.tmpl:112 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.no-interpolation-in-tag.no-interpolation-in-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 151. Detected template variable interpolation in an HTML tag. This is potentially vulnerable to cross-site scripting (XSS) attacks because a malicious actor has control over HTML but without the need to use escaped characters. Use explicit tags instead.

- Finding ID: `efe7ba83546f`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/kubectl/pkg/explain/v2/templates/plaintext.tmpl:204`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.no-interpolation-in-tag.no-interpolation-in-tag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/kubectl/pkg/explain/v2/templates/plaintext.tmpl:204 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.no-interpolation-in-tag.no-interpolation-in-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 152. When working with web applications that involve rendering user-generated  content, it's important to properly escape any HTML content to prevent  Cross-Site Scripting (XSS) attacks. In Go, the `text/template` package does  not automatically escape HTML content, which can leave your application  vulnerable to these types of attacks. To mitigate this risk, it's  recommended to use the `html/template` package instead, which provides  built-in functionality for HTML escaping. By using `html/template` to render  your HTML content, you can help to ensure that your web application is more  secure and less susceptible to XSS vulnerabilities.

- Finding ID: `fa12da13c5e4`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/kubectl/pkg/util/templates/templater.go:23`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.import-text-template.import-text-template` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/kubectl/pkg/util/templates/templater.go:23 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.import-text-template.import-text-template` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 153. Deserializing into `interface{}` allows arbitrary data structures and types, which can lead to security vulnerabilities (CWE-502). Use a concrete struct type instead.

- Finding ID: `99d17343ee17`
- Category: CWE-502: Deserialization of Untrusted Data
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/kubectl/pkg/validation/validation.go:94`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.deserialization.unsafe-deserialization-interface.go-unsafe-deserialization-interface` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/kubectl/pkg/validation/validation.go:94 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.deserialization.unsafe-deserialization-interface.go-unsafe-deserialization-interface` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 154. Detected directly writing or similar in 'http.ResponseWriter.write()'. This bypasses HTML escaping that prevents cross-site scripting vulnerabilities. Instead, use the 'html/template' package and render data using 'template.Execute()'.

- Finding ID: `68700ac005db`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/kubelet/pkg/cri/streaming/errors.go:49`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.no-direct-write-to-responsewriter.no-direct-write-to-responsewriter` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/kubelet/pkg/cri/streaming/errors.go:49 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.no-direct-write-to-responsewriter.no-direct-write-to-responsewriter` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 155. Downcasting or changing sign of an integer with `int32` method

- Finding ID: `916047f2e6c7`
- Category: CWE-681: Incorrect Conversion between Numeric Types
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/legacy-cloud-providers/azure/azure_loadbalancer.go:892`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.string-to-int-signedness-cast.string-to-int-signedness-cast` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/legacy-cloud-providers/azure/azure_loadbalancer.go:892 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.string-to-int-signedness-cast.string-to-int-signedness-cast` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 156. Variable `nodeInfo` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference

- Finding ID: `f0066be029ed`
- Category: CWE-665: Improper Initialization
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/legacy-cloud-providers/vsphere/vsphere.go:1159`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/legacy-cloud-providers/vsphere/vsphere.go:1159 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 157. Variable `nodeInfo` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference

- Finding ID: `0bc8ec6476a9`
- Category: CWE-665: Improper Initialization
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/legacy-cloud-providers/vsphere/vsphere_util.go:627`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/legacy-cloud-providers/vsphere/vsphere_util.go:627 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 158. When running containers in Kubernetes, it's important to ensure that they  are properly secured to prevent privilege escalation attacks.  One potential vulnerability is when a container is allowed to run  applications as the root user, which could allow an attacker to gain  access to sensitive resources. To mitigate this risk, it's recommended to  add a `securityContext` to the container, with the parameter `runAsNonRoot`  set to `true`. This will ensure that the container runs as a non-root user,  limiting the damage that could be caused by any potential attacks. By  adding a `securityContext` to the container in your Kubernetes pod, you can  help to ensure that your containerized applications are more secure and  less vulnerable to privilege escalation attacks.

- Finding ID: `fe29ff318f54`
- Category: CWE-250: Execution with Unnecessary Privileges
- Severity: Low
- Confidence: Medium
- Location: `cluster/addons/calico-policy-controller/calico-node-daemonset.yaml:19`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.run-as-non-root.run-as-non-root` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cluster/addons/calico-policy-controller/calico-node-daemonset.yaml:19 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.run-as-non-root.run-as-non-root` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 159. When running containers in Kubernetes, it's important to ensure that they  are properly secured to prevent privilege escalation attacks.  One potential vulnerability is when a container is allowed to run  applications as the root user, which could allow an attacker to gain  access to sensitive resources. To mitigate this risk, it's recommended to  add a `securityContext` to the container, with the parameter `runAsNonRoot`  set to `true`. This will ensure that the container runs as a non-root user,  limiting the damage that could be caused by any potential attacks. By  adding a `securityContext` to the container in your Kubernetes pod, you can  help to ensure that your containerized applications are more secure and  less vulnerable to privilege escalation attacks.

- Finding ID: `8efee5362ca9`
- Category: CWE-250: Execution with Unnecessary Privileges
- Severity: Low
- Confidence: Medium
- Location: `cluster/addons/calico-policy-controller/calico-node-vertical-autoscaler-deployment.yaml:18`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.run-as-non-root.run-as-non-root` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cluster/addons/calico-policy-controller/calico-node-vertical-autoscaler-deployment.yaml:18 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.run-as-non-root.run-as-non-root` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 160. When running containers in Kubernetes, it's important to ensure that they  are properly secured to prevent privilege escalation attacks.  One potential vulnerability is when a container is allowed to run  applications as the root user, which could allow an attacker to gain  access to sensitive resources. To mitigate this risk, it's recommended to  add a `securityContext` to the container, with the parameter `runAsNonRoot`  set to `true`. This will ensure that the container runs as a non-root user,  limiting the damage that could be caused by any potential attacks. By  adding a `securityContext` to the container in your Kubernetes pod, you can  help to ensure that your containerized applications are more secure and  less vulnerable to privilege escalation attacks.

- Finding ID: `4c8f78446137`
- Category: CWE-250: Execution with Unnecessary Privileges
- Severity: Low
- Confidence: Medium
- Location: `cluster/addons/calico-policy-controller/typha-deployment.yaml:18`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.run-as-non-root.run-as-non-root` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cluster/addons/calico-policy-controller/typha-deployment.yaml:18 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.run-as-non-root.run-as-non-root` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 161. When running containers in Kubernetes, it's important to ensure that they  are properly secured to prevent privilege escalation attacks.  One potential vulnerability is when a container is allowed to run  applications as the root user, which could allow an attacker to gain  access to sensitive resources. To mitigate this risk, it's recommended to  add a `securityContext` to the container, with the parameter `runAsNonRoot`  set to `true`. This will ensure that the container runs as a non-root user,  limiting the damage that could be caused by any potential attacks. By  adding a `securityContext` to the container in your Kubernetes pod, you can  help to ensure that your containerized applications are more secure and  less vulnerable to privilege escalation attacks.

- Finding ID: `73970f72ef26`
- Category: CWE-250: Execution with Unnecessary Privileges
- Severity: Low
- Confidence: Medium
- Location: `cluster/addons/calico-policy-controller/typha-vertical-autoscaler-deployment.yaml:18`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.run-as-non-root.run-as-non-root` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cluster/addons/calico-policy-controller/typha-vertical-autoscaler-deployment.yaml:18 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.run-as-non-root.run-as-non-root` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 162. When running containers in Kubernetes, it's important to ensure that they  are properly secured to prevent privilege escalation attacks.  One potential vulnerability is when a container is allowed to run  applications as the root user, which could allow an attacker to gain  access to sensitive resources. To mitigate this risk, it's recommended to  add a `securityContext` to the container, with the parameter `runAsNonRoot`  set to `true`. This will ensure that the container runs as a non-root user,  limiting the damage that could be caused by any potential attacks. By  adding a `securityContext` to the container in your Kubernetes pod, you can  help to ensure that your containerized applications are more secure and  less vulnerable to privilege escalation attacks.

- Finding ID: `ad71862f37dd`
- Category: CWE-250: Execution with Unnecessary Privileges
- Severity: Low
- Confidence: Medium
- Location: `cluster/addons/device-plugins/nvidia-gpu/daemonset.yaml:17`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.run-as-non-root.run-as-non-root` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cluster/addons/device-plugins/nvidia-gpu/daemonset.yaml:17 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.run-as-non-root.run-as-non-root` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 163. When running containers in Kubernetes, it's important to ensure that they  are properly secured to prevent privilege escalation attacks.  One potential vulnerability is when a container is allowed to run  applications as the root user, which could allow an attacker to gain  access to sensitive resources. To mitigate this risk, it's recommended to  add a `securityContext` to the container, with the parameter `runAsNonRoot`  set to `true`. This will ensure that the container runs as a non-root user,  limiting the damage that could be caused by any potential attacks. By  adding a `securityContext` to the container in your Kubernetes pod, you can  help to ensure that your containerized applications are more secure and  less vulnerable to privilege escalation attacks.

- Finding ID: `643e93967796`
- Category: CWE-250: Execution with Unnecessary Privileges
- Severity: Low
- Confidence: Medium
- Location: `cluster/addons/dns/nodelocaldns/nodelocaldns.yaml:127`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.run-as-non-root.run-as-non-root` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cluster/addons/dns/nodelocaldns/nodelocaldns.yaml:127 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.run-as-non-root.run-as-non-root` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 164. When running containers in Kubernetes, it's important to ensure that they  are properly secured to prevent privilege escalation attacks.  One potential vulnerability is when a container is allowed to run  applications as the root user, which could allow an attacker to gain  access to sensitive resources. To mitigate this risk, it's recommended to  add a `securityContext` to the container, with the parameter `runAsNonRoot`  set to `true`. This will ensure that the container runs as a non-root user,  limiting the damage that could be caused by any potential attacks. By  adding a `securityContext` to the container in your Kubernetes pod, you can  help to ensure that your containerized applications are more secure and  less vulnerable to privilege escalation attacks.

- Finding ID: `552f0883e23d`
- Category: CWE-250: Execution with Unnecessary Privileges
- Severity: Low
- Confidence: Medium
- Location: `cluster/addons/fluentd-gcp/event-exporter.yaml:50`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.run-as-non-root.run-as-non-root` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cluster/addons/fluentd-gcp/event-exporter.yaml:50 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.run-as-non-root.run-as-non-root` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 165. When running containers in Kubernetes, it's important to ensure that they  are properly secured to prevent privilege escalation attacks.  One potential vulnerability is when a container is allowed to run  applications as the root user, which could allow an attacker to gain  access to sensitive resources. To mitigate this risk, it's recommended to  add a `securityContext` to the container, with the parameter `runAsNonRoot`  set to `true`. This will ensure that the container runs as a non-root user,  limiting the damage that could be caused by any potential attacks. By  adding a `securityContext` to the container in your Kubernetes pod, you can  help to ensure that your containerized applications are more secure and  less vulnerable to privilege escalation attacks.

- Finding ID: `35c985cd24f9`
- Category: CWE-250: Execution with Unnecessary Privileges
- Severity: Low
- Confidence: Medium
- Location: `cluster/addons/fluentd-gcp/scaler-deployment.yaml:18`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.run-as-non-root.run-as-non-root` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cluster/addons/fluentd-gcp/scaler-deployment.yaml:18 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.run-as-non-root.run-as-non-root` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 166. When running containers in Kubernetes, it's important to ensure that they  are properly secured to prevent privilege escalation attacks.  One potential vulnerability is when a container is allowed to run  applications as the root user, which could allow an attacker to gain  access to sensitive resources. To mitigate this risk, it's recommended to  add a `securityContext` to the container, with the parameter `runAsNonRoot`  set to `true`. This will ensure that the container runs as a non-root user,  limiting the damage that could be caused by any potential attacks. By  adding a `securityContext` to the container in your Kubernetes pod, you can  help to ensure that your containerized applications are more secure and  less vulnerable to privilege escalation attacks.

- Finding ID: `3f28addc818a`
- Category: CWE-250: Execution with Unnecessary Privileges
- Severity: Low
- Confidence: Medium
- Location: `cluster/addons/ip-masq-agent/ip-masq-agent.yaml:26`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.run-as-non-root.run-as-non-root` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cluster/addons/ip-masq-agent/ip-masq-agent.yaml:26 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.run-as-non-root.run-as-non-root` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 167. When running containers in Kubernetes, it's important to ensure that they  are properly secured to prevent privilege escalation attacks.  One potential vulnerability is when a container is allowed to run  applications as the root user, which could allow an attacker to gain  access to sensitive resources. To mitigate this risk, it's recommended to  add a `securityContext` to the container, with the parameter `runAsNonRoot`  set to `true`. This will ensure that the container runs as a non-root user,  limiting the damage that could be caused by any potential attacks. By  adding a `securityContext` to the container in your Kubernetes pod, you can  help to ensure that your containerized applications are more secure and  less vulnerable to privilege escalation attacks.

- Finding ID: `ae09bbe10ce4`
- Category: CWE-250: Execution with Unnecessary Privileges
- Severity: Low
- Confidence: Medium
- Location: `cluster/addons/metadata-proxy/gce/metadata-proxy.yaml:34`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.run-as-non-root.run-as-non-root` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cluster/addons/metadata-proxy/gce/metadata-proxy.yaml:34 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.run-as-non-root.run-as-non-root` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 168. Service is disabling TLS certificate verification when communicating with the server. This makes your HTTPS connections insecure. Remove the 'insecureSkipTLSVerify: true' key to secure communication.

- Finding ID: `22959cf27f82`
- Category: CWE-319: Cleartext Transmission of Sensitive Information
- Severity: Medium
- Confidence: Medium
- Location: `cluster/addons/metrics-server/metrics-apiservice.yaml:8`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.skip-tls-verify-service.skip-tls-verify-service` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cluster/addons/metrics-server/metrics-apiservice.yaml:8 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.skip-tls-verify-service.skip-tls-verify-service` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 169. When running containers in Kubernetes, it's important to ensure that they  are properly secured to prevent privilege escalation attacks.  One potential vulnerability is when a container is allowed to run  applications as the root user, which could allow an attacker to gain  access to sensitive resources. To mitigate this risk, it's recommended to  add a `securityContext` to the container, with the parameter `runAsNonRoot`  set to `true`. This will ensure that the container runs as a non-root user,  limiting the damage that could be caused by any potential attacks. By  adding a `securityContext` to the container in your Kubernetes pod, you can  help to ensure that your containerized applications are more secure and  less vulnerable to privilege escalation attacks.

- Finding ID: `4f3aab9e9c7b`
- Category: CWE-250: Execution with Unnecessary Privileges
- Severity: Low
- Confidence: Medium
- Location: `cluster/addons/node-problem-detector/npd.yaml:47`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.run-as-non-root.run-as-non-root` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cluster/addons/node-problem-detector/npd.yaml:47 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.run-as-non-root.run-as-non-root` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 170. When running containers in Kubernetes, it's important to ensure that they  are properly secured to prevent privilege escalation attacks.  One potential vulnerability is when a container is allowed to run  applications as the root user, which could allow an attacker to gain  access to sensitive resources. To mitigate this risk, it's recommended to  add a `securityContext` to the container, with the parameter `runAsNonRoot`  set to `true`. This will ensure that the container runs as a non-root user,  limiting the damage that could be caused by any potential attacks. By  adding a `securityContext` to the container in your Kubernetes pod, you can  help to ensure that your containerized applications are more secure and  less vulnerable to privilege escalation attacks.

- Finding ID: `f3ec58ee7f71`
- Category: CWE-250: Execution with Unnecessary Privileges
- Severity: Low
- Confidence: Medium
- Location: `cluster/addons/volumesnapshots/volume-snapshot-controller/volume-snapshot-controller-deployment.yaml:21`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.run-as-non-root.run-as-non-root` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cluster/addons/volumesnapshots/volume-snapshot-controller/volume-snapshot-controller-deployment.yaml:21 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.run-as-non-root.run-as-non-root` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 171. Found an HTTP server without TLS. Use 'http.ListenAndServeTLS' instead. See https://golang.org/pkg/net/http/#ListenAndServeTLS for more information.

- Finding ID: `d715a3c60954`
- Category: CWE-319: Cleartext Transmission of Sensitive Information
- Severity: Medium
- Confidence: Medium
- Location: `cluster/images/etcd-version-monitor/etcd-version-monitor.go:403`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.net.use-tls.use-tls` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cluster/images/etcd-version-monitor/etcd-version-monitor.go:403 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.net.use-tls.use-tls` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 172. When running containers in Kubernetes, it's important to ensure that they  are properly secured to prevent privilege escalation attacks.  One potential vulnerability is when a container is allowed to run  applications as the root user, which could allow an attacker to gain  access to sensitive resources. To mitigate this risk, it's recommended to  add a `securityContext` to the container, with the parameter `runAsNonRoot`  set to `true`. This will ensure that the container runs as a non-root user,  limiting the damage that could be caused by any potential attacks. By  adding a `securityContext` to the container in your Kubernetes pod, you can  help to ensure that your containerized applications are more secure and  less vulnerable to privilege escalation attacks.

- Finding ID: `363abfb7d085`
- Category: CWE-250: Execution with Unnecessary Privileges
- Severity: Low
- Confidence: Medium
- Location: `cluster/images/etcd-version-monitor/etcd-version-monitor.yaml:6`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.run-as-non-root.run-as-non-root` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cluster/images/etcd-version-monitor/etcd-version-monitor.yaml:6 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.run-as-non-root.run-as-non-root` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 173. When running containers in Kubernetes, it's important to ensure that they  are properly secured to prevent privilege escalation attacks.  One potential vulnerability is when a container is allowed to run  applications as the root user, which could allow an attacker to gain  access to sensitive resources. To mitigate this risk, it's recommended to  add a `securityContext` to the container, with the parameter `runAsNonRoot`  set to `true`. This will ensure that the container runs as a non-root user,  limiting the damage that could be caused by any potential attacks. By  adding a `securityContext` to the container in your Kubernetes pod, you can  help to ensure that your containerized applications are more secure and  less vulnerable to privilege escalation attacks.

- Finding ID: `1713772756c2`
- Category: CWE-250: Execution with Unnecessary Privileges
- Severity: Low
- Confidence: Medium
- Location: `cluster/log-dump/logexporter-daemonset.yaml:36`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.run-as-non-root.run-as-non-root` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cluster/log-dump/logexporter-daemonset.yaml:36 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.run-as-non-root.run-as-non-root` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 174. `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3.

- Finding ID: `d65264c249f9`
- Category: CWE-327: Use of a Broken or Risky Cryptographic Algorithm
- Severity: Medium
- Confidence: Medium
- Location: `cmd/kube-apiserver/app/server.go:201`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cmd/kube-apiserver/app/server.go:201 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 175. Do not use `math/rand`. Use `crypto/rand` instead.

- Finding ID: `679fd65b3ffa`
- Category: CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG)
- Severity: Medium
- Confidence: Medium
- Location: `cmd/kube-controller-manager/app/controllermanager.go:25`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cmd/kube-controller-manager/app/controllermanager.go:25 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 176. Found an HTTP server without TLS. Use 'http.ListenAndServeTLS' instead. See https://golang.org/pkg/net/http/#ListenAndServeTLS for more information.

- Finding ID: `a462ab9d1b80`
- Category: CWE-319: Cleartext Transmission of Sensitive Information
- Severity: Medium
- Confidence: Medium
- Location: `cmd/kube-proxy/app/server.go:827`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.net.use-tls.use-tls` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cmd/kube-proxy/app/server.go:827 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.net.use-tls.use-tls` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 177. `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3.

- Finding ID: `b46d71311525`
- Category: CWE-327: Use of a Broken or Risky Cryptographic Algorithm
- Severity: Medium
- Confidence: Medium
- Location: `cmd/kubeadm/app/preflight/checks.go:745`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cmd/kubeadm/app/preflight/checks.go:745 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 178. `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3.

- Finding ID: `fa618c614185`
- Category: CWE-327: Use of a Broken or Risky Cryptographic Algorithm
- Severity: Medium
- Confidence: Medium
- Location: `cmd/kubeadm/app/preflight/checks.go:762`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cmd/kubeadm/app/preflight/checks.go:762 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 179. 使用弱加密算法或不安全哈希

- Finding ID: `3e93af66aebe`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `cmd/kubeadm/app/util/staticpod/utils.go:21`
- Scanner: rule-based-scanner

```text
"crypto/md5"
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | cmd/kubeadm/app/util/staticpod/utils.go:21 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 180. Detected MD5 hash algorithm which is considered insecure. MD5 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead.

- Finding ID: `6f74ee0a7ac3`
- Category: CWE-328: Use of Weak Hash
- Severity: Medium
- Confidence: Medium
- Location: `cmd/kubeadm/app/util/staticpod/utils.go:365`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-md5` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cmd/kubeadm/app/util/staticpod/utils.go:365 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-md5` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 181. Found an HTTP server without TLS. Use 'http.ListenAndServeTLS' instead. See https://golang.org/pkg/net/http/#ListenAndServeTLS for more information.

- Finding ID: `98a7c45975f2`
- Category: CWE-319: Cleartext Transmission of Sensitive Information
- Severity: Medium
- Confidence: Medium
- Location: `cmd/kubelet/app/server.go:850`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.net.use-tls.use-tls` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cmd/kubelet/app/server.go:850 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.net.use-tls.use-tls` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 182. 使用弱加密算法或不安全哈希

- Finding ID: `fea03589dee0`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `hack/lib/util.sh:824`
- Scanner: rule-based-scanner

```text
function kube::util::md5() {
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | hack/lib/util.sh:824 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 183. 使用弱加密算法或不安全哈希

- Finding ID: `cddccfdca664`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `pkg/api/v1/endpoints/util.go:21`
- Scanner: rule-based-scanner

```text
"crypto/md5"
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | pkg/api/v1/endpoints/util.go:21 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 184. Detected MD5 hash algorithm which is considered insecure. MD5 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead.

- Finding ID: `182131cdc914`
- Category: CWE-328: Use of Weak Hash
- Severity: Medium
- Confidence: Medium
- Location: `pkg/api/v1/endpoints/util.go:157`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-md5` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | pkg/api/v1/endpoints/util.go:157 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-md5` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 185. Detected MD5 hash algorithm which is considered insecure. MD5 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead.

- Finding ID: `41b2f2a40ddd`
- Category: CWE-328: Use of Weak Hash
- Severity: Medium
- Confidence: Medium
- Location: `pkg/api/v1/endpoints/util.go:213`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-md5` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | pkg/api/v1/endpoints/util.go:213 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-md5` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 186. Detected MD5 hash algorithm which is considered insecure. MD5 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead.

- Finding ID: `4ee03d8e84d8`
- Category: CWE-328: Use of Weak Hash
- Severity: Medium
- Confidence: Medium
- Location: `pkg/api/v1/endpoints/util.go:232`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-md5` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | pkg/api/v1/endpoints/util.go:232 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-md5` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 187. Do not use `math/rand`. Use `crypto/rand` instead.

- Finding ID: `54869b0765c9`
- Category: CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG)
- Severity: Medium
- Confidence: Medium
- Location: `pkg/controller/nodeipam/ipam/cloud_cidr_allocator.go:25`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | pkg/controller/nodeipam/ipam/cloud_cidr_allocator.go:25 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 188. Do not use `math/rand`. Use `crypto/rand` instead.

- Finding ID: `60780db11047`
- Category: CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG)
- Severity: Medium
- Confidence: Medium
- Location: `pkg/kubelet/apis/config/fuzzer/fuzzer.go:20`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | pkg/kubelet/apis/config/fuzzer/fuzzer.go:20 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 189. `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3.

- Finding ID: `a055b90f9ab9`
- Category: CWE-327: Use of a Broken or Risky Cryptographic Algorithm
- Severity: Medium
- Confidence: Medium
- Location: `pkg/kubelet/certificate/transport.go:88`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | pkg/kubelet/certificate/transport.go:88 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 190. 使用弱加密算法或不安全哈希

- Finding ID: `2a0820c708af`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `pkg/kubelet/config/common.go:20`
- Scanner: rule-based-scanner

```text
"crypto/md5"
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | pkg/kubelet/config/common.go:20 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 191. Detected MD5 hash algorithm which is considered insecure. MD5 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead.

- Finding ID: `0c9649588b41`
- Category: CWE-328: Use of Weak Hash
- Severity: Medium
- Confidence: Medium
- Location: `pkg/kubelet/config/common.go:58`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-md5` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | pkg/kubelet/config/common.go:58 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-md5` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 192. `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3.

- Finding ID: `38791823f936`
- Category: CWE-327: Use of a Broken or Risky Cryptographic Algorithm
- Severity: Medium
- Confidence: Medium
- Location: `pkg/kubelet/kubelet.go:499`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | pkg/kubelet/kubelet.go:499 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 193. Do not use `math/rand`. Use `crypto/rand` instead.

- Finding ID: `2be313dfd522`
- Category: CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG)
- Severity: Medium
- Confidence: Medium
- Location: `pkg/kubelet/kuberuntime/kuberuntime_container.go:24`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | pkg/kubelet/kuberuntime/kuberuntime_container.go:24 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 194. Do not use `math/rand`. Use `crypto/rand` instead.

- Finding ID: `02e13e6b46c4`
- Category: CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG)
- Severity: Medium
- Confidence: Medium
- Location: `pkg/kubelet/prober/worker.go:21`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | pkg/kubelet/prober/worker.go:21 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 195. Do not use `math/rand`. Use `crypto/rand` instead.

- Finding ID: `0baf23f6f349`
- Category: CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG)
- Severity: Medium
- Confidence: Medium
- Location: `pkg/kubelet/token/token_manager.go:25`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | pkg/kubelet/token/token_manager.go:25 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 196. Do not use `math/rand`. Use `crypto/rand` instead.

- Finding ID: `4a9788d6b536`
- Category: CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG)
- Severity: Medium
- Confidence: Medium
- Location: `pkg/kubemark/controller.go:22`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | pkg/kubemark/controller.go:22 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 197. `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3.

- Finding ID: `3ea46577b5d5`
- Category: CWE-327: Use of a Broken or Risky Cryptographic Algorithm
- Severity: Medium
- Confidence: Medium
- Location: `pkg/probe/http/http.go:41`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | pkg/probe/http/http.go:41 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 198. 使用弱加密算法或不安全哈希

- Finding ID: `725554c6416a`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `pkg/proxy/winkernel/hns.go:23`
- Scanner: rule-based-scanner

```text
"crypto/sha1"
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | pkg/proxy/winkernel/hns.go:23 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 199. Detected SHA1 hash algorithm which is considered insecure. SHA1 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead.

- Finding ID: `eda4c1c8decb`
- Category: CWE-328: Use of Weak Hash
- Severity: Medium
- Confidence: Medium
- Location: `pkg/proxy/winkernel/hns.go:446`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-sha1` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | pkg/proxy/winkernel/hns.go:446 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-sha1` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 200. `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3.

- Finding ID: `6dae0f36dc34`
- Category: CWE-327: Use of a Broken or Risky Cryptographic Algorithm
- Severity: Medium
- Confidence: Medium
- Location: `pkg/registry/core/rest/storage_core.go:462`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | pkg/registry/core/rest/storage_core.go:462 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 201. `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3.

- Finding ID: `7096b583fae6`
- Category: CWE-327: Use of a Broken or Risky Cryptographic Algorithm
- Severity: Medium
- Confidence: Medium
- Location: `pkg/registry/core/rest/storage_core.go:463`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | pkg/registry/core/rest/storage_core.go:463 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 202. Do not use `math/rand`. Use `crypto/rand` instead.

- Finding ID: `80cbbbd33045`
- Category: CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG)
- Severity: Medium
- Confidence: Medium
- Location: `pkg/registry/core/service/allocator/bitmap.go:23`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | pkg/registry/core/service/allocator/bitmap.go:23 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 203. Do not use `math/rand`. Use `crypto/rand` instead.

- Finding ID: `9fe62492bf00`
- Category: CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG)
- Severity: Medium
- Confidence: Medium
- Location: `pkg/registry/core/service/ipallocator/ipallocator.go:24`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | pkg/registry/core/service/ipallocator/ipallocator.go:24 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 204. Do not use `math/rand`. Use `crypto/rand` instead.

- Finding ID: `91bfff4db91d`
- Category: CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG)
- Severity: Medium
- Confidence: Medium
- Location: `pkg/registry/core/service/storage/storage.go:22`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | pkg/registry/core/service/storage/storage.go:22 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 205. Do not use `math/rand`. Use `crypto/rand` instead.

- Finding ID: `77bbd6c298b9`
- Category: CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG)
- Severity: Medium
- Confidence: Medium
- Location: `pkg/scheduler/framework/plugins/defaultpreemption/default_preemption.go:22`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | pkg/scheduler/framework/plugins/defaultpreemption/default_preemption.go:22 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 206. Do not use `math/rand`. Use `crypto/rand` instead.

- Finding ID: `cec331d436b6`
- Category: CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG)
- Severity: Medium
- Confidence: Medium
- Location: `pkg/scheduler/internal/queue/scheduling_queue.go:33`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | pkg/scheduler/internal/queue/scheduling_queue.go:33 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 207. Do not use `math/rand`. Use `crypto/rand` instead.

- Finding ID: `68fd2b547bcf`
- Category: CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG)
- Severity: Medium
- Confidence: Medium
- Location: `pkg/scheduler/schedule_one.go:24`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | pkg/scheduler/schedule_one.go:24 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 208. 使用弱加密算法或不安全哈希

- Finding ID: `d22f1611778b`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `pkg/volume/util/attach_limit.go:20`
- Scanner: rule-based-scanner

```text
"crypto/sha1"
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | pkg/volume/util/attach_limit.go:20 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 209. Detected SHA1 hash algorithm which is considered insecure. SHA1 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead.

- Finding ID: `a8e349f577a2`
- Category: CWE-328: Use of Weak Hash
- Severity: Medium
- Confidence: Medium
- Location: `pkg/volume/util/attach_limit.go:63`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-sha1` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | pkg/volume/util/attach_limit.go:63 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-sha1` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 210. Do not use `math/rand`. Use `crypto/rand` instead.

- Finding ID: `3c1acb290f85`
- Category: CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG)
- Severity: Medium
- Confidence: Medium
- Location: `plugin/pkg/admission/serviceaccount/admission.go:23`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | plugin/pkg/admission/serviceaccount/admission.go:23 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 211. Do not use `math/rand`. Use `crypto/rand` instead.

- Finding ID: `eec6b8d8e2d2`
- Category: CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG)
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/apimachinery/pkg/api/apitesting/fuzzer/fuzzer.go:20`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/apimachinery/pkg/api/apitesting/fuzzer/fuzzer.go:20 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 212. Do not use `math/rand`. Use `crypto/rand` instead.

- Finding ID: `4e834efc8dd4`
- Category: CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG)
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/apimachinery/pkg/api/apitesting/roundtrip/roundtrip.go:22`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/apimachinery/pkg/api/apitesting/roundtrip/roundtrip.go:22 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 213. Do not use `math/rand`. Use `crypto/rand` instead.

- Finding ID: `088ecbfcaa57`
- Category: CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG)
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/apimachinery/pkg/apis/meta/fuzzer/fuzzer.go:21`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/apimachinery/pkg/apis/meta/fuzzer/fuzzer.go:21 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 214. `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3.

- Finding ID: `61c793359d38`
- Category: CWE-327: Use of a Broken or Risky Cryptographic Algorithm
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/apimachinery/pkg/util/httpstream/spdy/roundtripper.go:260`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/apimachinery/pkg/util/httpstream/spdy/roundtripper.go:260 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 215. Do not use `math/rand`. Use `crypto/rand` instead.

- Finding ID: `2e63eb1675d8`
- Category: CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG)
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/apimachinery/pkg/util/managedfields/internal/skipnonapplied.go:21`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/apimachinery/pkg/util/managedfields/internal/skipnonapplied.go:21 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 216. `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3.

- Finding ID: `bbe925bef202`
- Category: CWE-327: Use of a Broken or Risky Cryptographic Algorithm
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/apimachinery/pkg/util/proxy/dial.go:70`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/apimachinery/pkg/util/proxy/dial.go:70 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 217. Do not use `math/rand`. Use `crypto/rand` instead.

- Finding ID: `90db42822254`
- Category: CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG)
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/apimachinery/pkg/util/rand/rand.go:21`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/apimachinery/pkg/util/rand/rand.go:21 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 218. Do not use `math/rand`. Use `crypto/rand` instead.

- Finding ID: `91c884c70917`
- Category: CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG)
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/apimachinery/pkg/util/wait/wait.go:21`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/apimachinery/pkg/util/wait/wait.go:21 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 219. Do not use `math/rand`. Use `crypto/rand` instead.

- Finding ID: `0a66552dbfb4`
- Category: CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG)
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/apiserver/pkg/endpoints/handlers/get.go:22`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/apiserver/pkg/endpoints/handlers/get.go:22 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 220. `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3.

- Finding ID: `ced118c9217c`
- Category: CWE-327: Use of a Broken or Risky Cryptographic Algorithm
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/apiserver/pkg/server/egressselector/egress_selector.go:292`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/apiserver/pkg/server/egressselector/egress_selector.go:292 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 221. Do not use `math/rand`. Use `crypto/rand` instead.

- Finding ID: `d1c736fbed5f`
- Category: CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG)
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/apiserver/pkg/server/filters/goaway.go:20`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/apiserver/pkg/server/filters/goaway.go:20 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 222. `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3.

- Finding ID: `7671246eaf6d`
- Category: CWE-327: Use of a Broken or Risky Cryptographic Algorithm
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/apiserver/pkg/server/storage/storage_factory.go:328`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/apiserver/pkg/server/storage/storage_factory.go:328 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 223. Do not use `math/rand`. Use `crypto/rand` instead.

- Finding ID: `2ccac0a71363`
- Category: CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG)
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/apiserver/pkg/storage/etcd3/preflight/checks.go:21`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/apiserver/pkg/storage/etcd3/preflight/checks.go:21 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 224. Detected a network listener listening on 0.0.0.0 or an empty string. This could unexpectedly expose the server publicly as it binds to all available interfaces. Instead, specify another IP address that is not 0.0.0.0 nor the empty string.

- Finding ID: `382858769293`
- Category: CWE-200: Exposure of Sensitive Information to an Unauthorized Actor
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/apiserver/pkg/storage/etcd3/testserver/test_server.go:39`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.net.bind_all.avoid-bind-to-all-interfaces` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/apiserver/pkg/storage/etcd3/testserver/test_server.go:39 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.net.bind_all.avoid-bind-to-all-interfaces` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 225. Do not use `math/rand`. Use `crypto/rand` instead.

- Finding ID: `6f7262c7ce7c`
- Category: CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG)
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/apiserver/pkg/storage/storagebackend/factory/etcd3.go:23`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/apiserver/pkg/storage/storagebackend/factory/etcd3.go:23 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 226. Do not use `math/rand`. Use `crypto/rand` instead.

- Finding ID: `eb41bbd20455`
- Category: CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG)
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/apiserver/pkg/util/flowcontrol/apf_controller.go:26`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/apiserver/pkg/util/flowcontrol/apf_controller.go:26 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 227. Do not use `math/rand`. Use `crypto/rand` instead.

- Finding ID: `fc585dd1fa8f`
- Category: CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG)
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/apiserver/pkg/util/peerproxy/peerproxy_handler.go:23`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/apiserver/pkg/util/peerproxy/peerproxy_handler.go:23 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 228. Do not use `math/rand`. Use `crypto/rand` instead.

- Finding ID: `241794939fbb`
- Category: CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG)
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/apiserver/pkg/util/proxy/proxy.go:22`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/apiserver/pkg/util/proxy/proxy.go:22 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 229. `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3.

- Finding ID: `d10f97fc3cc3`
- Category: CWE-327: Use of a Broken or Risky Cryptographic Algorithm
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/apiserver/plugin/pkg/authenticator/token/oidc/oidc.go:290`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/apiserver/plugin/pkg/authenticator/token/oidc/oidc.go:290 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 230. When running containers in Kubernetes, it's important to ensure that they  are properly secured to prevent privilege escalation attacks.  One potential vulnerability is when a container is allowed to run  applications as the root user, which could allow an attacker to gain  access to sensitive resources. To mitigate this risk, it's recommended to  add a `securityContext` to the container, with the parameter `runAsNonRoot`  set to `true`. This will ensure that the container runs as a non-root user,  limiting the damage that could be caused by any potential attacks. By  adding a `securityContext` to the container in your Kubernetes pod, you can  help to ensure that your containerized applications are more secure and  less vulnerable to privilege escalation attacks.

- Finding ID: `43adc1e10d38`
- Category: CWE-250: Execution with Unnecessary Privileges
- Severity: Low
- Confidence: Medium
- Location: `staging/src/k8s.io/cli-runtime/artifacts/guestbook/frontend-controller.yaml:12`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.run-as-non-root.run-as-non-root` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/cli-runtime/artifacts/guestbook/frontend-controller.yaml:12 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.run-as-non-root.run-as-non-root` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 231. When running containers in Kubernetes, it's important to ensure that they  are properly secured to prevent privilege escalation attacks.  One potential vulnerability is when a container is allowed to run  applications as the root user, which could allow an attacker to gain  access to sensitive resources. To mitigate this risk, it's recommended to  add a `securityContext` to the container, with the parameter `runAsNonRoot`  set to `true`. This will ensure that the container runs as a non-root user,  limiting the damage that could be caused by any potential attacks. By  adding a `securityContext` to the container in your Kubernetes pod, you can  help to ensure that your containerized applications are more secure and  less vulnerable to privilege escalation attacks.

- Finding ID: `ff951d42a6a2`
- Category: CWE-250: Execution with Unnecessary Privileges
- Severity: Low
- Confidence: Medium
- Location: `staging/src/k8s.io/cli-runtime/artifacts/guestbook/redis-master-controller.yaml:17`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.run-as-non-root.run-as-non-root` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/cli-runtime/artifacts/guestbook/redis-master-controller.yaml:17 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.run-as-non-root.run-as-non-root` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 232. When running containers in Kubernetes, it's important to ensure that they  are properly secured to prevent privilege escalation attacks.  One potential vulnerability is when a container is allowed to run  applications as the root user, which could allow an attacker to gain  access to sensitive resources. To mitigate this risk, it's recommended to  add a `securityContext` to the container, with the parameter `runAsNonRoot`  set to `true`. This will ensure that the container runs as a non-root user,  limiting the damage that could be caused by any potential attacks. By  adding a `securityContext` to the container in your Kubernetes pod, you can  help to ensure that your containerized applications are more secure and  less vulnerable to privilege escalation attacks.

- Finding ID: `a741e0652213`
- Category: CWE-250: Execution with Unnecessary Privileges
- Severity: Low
- Confidence: Medium
- Location: `staging/src/k8s.io/cli-runtime/artifacts/guestbook/redis-slave-controller.yaml:17`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.run-as-non-root.run-as-non-root` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/cli-runtime/artifacts/guestbook/redis-slave-controller.yaml:17 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.run-as-non-root.run-as-non-root` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 233. When running containers in Kubernetes, it's important to ensure that they  are properly secured to prevent privilege escalation attacks.  One potential vulnerability is when a container is allowed to run  applications as the root user, which could allow an attacker to gain  access to sensitive resources. To mitigate this risk, it's recommended to  add a `securityContext` to the container, with the parameter `runAsNonRoot`  set to `true`. This will ensure that the container runs as a non-root user,  limiting the damage that could be caused by any potential attacks. By  adding a `securityContext` to the container in your Kubernetes pod, you can  help to ensure that your containerized applications are more secure and  less vulnerable to privilege escalation attacks.

- Finding ID: `7ed5828bcdd7`
- Category: CWE-250: Execution with Unnecessary Privileges
- Severity: Low
- Confidence: Medium
- Location: `staging/src/k8s.io/cli-runtime/artifacts/kitten-rc.yaml:14`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.run-as-non-root.run-as-non-root` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/cli-runtime/artifacts/kitten-rc.yaml:14 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.run-as-non-root.run-as-non-root` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 234. When running containers in Kubernetes, it's important to ensure that they  are properly secured to prevent privilege escalation attacks.  One potential vulnerability is when a container is allowed to run  applications as the root user, which could allow an attacker to gain  access to sensitive resources. To mitigate this risk, it's recommended to  add a `securityContext` to the container, with the parameter `runAsNonRoot`  set to `true`. This will ensure that the container runs as a non-root user,  limiting the damage that could be caused by any potential attacks. By  adding a `securityContext` to the container in your Kubernetes pod, you can  help to ensure that your containerized applications are more secure and  less vulnerable to privilege escalation attacks.

- Finding ID: `2565f255b584`
- Category: CWE-250: Execution with Unnecessary Privileges
- Severity: Low
- Confidence: Medium
- Location: `staging/src/k8s.io/cli-runtime/artifacts/kustomization/deployment.yaml:11`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.run-as-non-root.run-as-non-root` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/cli-runtime/artifacts/kustomization/deployment.yaml:11 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.run-as-non-root.run-as-non-root` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 235. When running containers in Kubernetes, it's important to ensure that they  are properly secured to prevent privilege escalation attacks.  One potential vulnerability is when a container is allowed to run  applications as the root user, which could allow an attacker to gain  access to sensitive resources. To mitigate this risk, it's recommended to  add a `securityContext` to the container, with the parameter `runAsNonRoot`  set to `true`. This will ensure that the container runs as a non-root user,  limiting the damage that could be caused by any potential attacks. By  adding a `securityContext` to the container in your Kubernetes pod, you can  help to ensure that your containerized applications are more secure and  less vulnerable to privilege escalation attacks.

- Finding ID: `1a09596f7bb4`
- Category: CWE-250: Execution with Unnecessary Privileges
- Severity: Low
- Confidence: Medium
- Location: `staging/src/k8s.io/cli-runtime/artifacts/oddly-named-file[x].yaml:7`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.run-as-non-root.run-as-non-root` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/cli-runtime/artifacts/oddly-named-file[x].yaml:7 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.run-as-non-root.run-as-non-root` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 236. When running containers in Kubernetes, it's important to ensure that they  are properly secured to prevent privilege escalation attacks.  One potential vulnerability is when a container is allowed to run  applications as the root user, which could allow an attacker to gain  access to sensitive resources. To mitigate this risk, it's recommended to  add a `securityContext` to the container, with the parameter `runAsNonRoot`  set to `true`. This will ensure that the container runs as a non-root user,  limiting the damage that could be caused by any potential attacks. By  adding a `securityContext` to the container in your Kubernetes pod, you can  help to ensure that your containerized applications are more secure and  less vulnerable to privilege escalation attacks.

- Finding ID: `1d435afa5f5f`
- Category: CWE-250: Execution with Unnecessary Privileges
- Severity: Low
- Confidence: Medium
- Location: `staging/src/k8s.io/cli-runtime/artifacts/pod.yaml:8`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.run-as-non-root.run-as-non-root` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/cli-runtime/artifacts/pod.yaml:8 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.run-as-non-root.run-as-non-root` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 237. When running containers in Kubernetes, it's important to ensure that they  are properly secured to prevent privilege escalation attacks.  One potential vulnerability is when a container is allowed to run  applications as the root user, which could allow an attacker to gain  access to sensitive resources. To mitigate this risk, it's recommended to  add a `securityContext` to the container, with the parameter `runAsNonRoot`  set to `true`. This will ensure that the container runs as a non-root user,  limiting the damage that could be caused by any potential attacks. By  adding a `securityContext` to the container in your Kubernetes pod, you can  help to ensure that your containerized applications are more secure and  less vulnerable to privilege escalation attacks.

- Finding ID: `c6deefec78ba`
- Category: CWE-250: Execution with Unnecessary Privileges
- Severity: Low
- Confidence: Medium
- Location: `staging/src/k8s.io/cli-runtime/artifacts/redis-master-controller.yaml:17`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.run-as-non-root.run-as-non-root` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/cli-runtime/artifacts/redis-master-controller.yaml:17 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.run-as-non-root.run-as-non-root` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 238. Do not use `math/rand`. Use `crypto/rand` instead.

- Finding ID: `40eed6cac393`
- Category: CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG)
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/client-go/tools/cache/reflector.go:24`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/client-go/tools/cache/reflector.go:24 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 239. Do not use `math/rand`. Use `crypto/rand` instead.

- Finding ID: `abf5e2177c13`
- Category: CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG)
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/client-go/tools/record/event.go:22`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/client-go/tools/record/event.go:22 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 240. `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3.

- Finding ID: `37ad675aa9b7`
- Category: CWE-327: Use of a Broken or Risky Cryptographic Algorithm
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/client-go/util/cert/server_inspection.go:32`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/client-go/util/cert/server_inspection.go:32 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 241. `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3.

- Finding ID: `2e574f6410b6`
- Category: CWE-327: Use of a Broken or Risky Cryptographic Algorithm
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/client-go/util/cert/server_inspection.go:66`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/client-go/util/cert/server_inspection.go:66 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 242. Do not use `math/rand`. Use `crypto/rand` instead.

- Finding ID: `760c20c4087e`
- Category: CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG)
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/client-go/util/flowcontrol/backoff.go:20`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/client-go/util/flowcontrol/backoff.go:20 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 243. Do not use `math/rand`. Use `crypto/rand` instead.

- Finding ID: `ba92f30ba5fa`
- Category: CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG)
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/cloud-provider/app/controllermanager.go:23`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/cloud-provider/app/controllermanager.go:23 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 244. Do not use `math/rand`. Use `crypto/rand` instead.

- Finding ID: `4f70326fd0f2`
- Category: CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG)
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/cloud-provider/options/options.go:21`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/cloud-provider/options/options.go:21 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 245. Do not use `math/rand`. Use `crypto/rand` instead.

- Finding ID: `1f08f6465452`
- Category: CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG)
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/cloud-provider/volume/helpers/zones.go:22`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/cloud-provider/volume/helpers/zones.go:22 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 246. Do not use `math/rand`. Use `crypto/rand` instead.

- Finding ID: `cc8d73e07d6d`
- Category: CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG)
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/component-base/cli/run.go:21`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/component-base/cli/run.go:21 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 247. 使用弱加密算法或不安全哈希

- Finding ID: `859cebc55514`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/csi-translation-lib/plugins/rbd.go:20`
- Scanner: rule-based-scanner

```text
"crypto/md5"
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | staging/src/k8s.io/csi-translation-lib/plugins/rbd.go:20 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 248. Detected MD5 hash algorithm which is considered insecure. MD5 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead.

- Finding ID: `dcd1b21cca48`
- Category: CWE-328: Use of Weak Hash
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/csi-translation-lib/plugins/rbd.go:105`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-md5` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/csi-translation-lib/plugins/rbd.go:105 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-md5` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 249. Detected MD5 hash algorithm which is considered insecure. MD5 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead.

- Finding ID: `33c46af78ec4`
- Category: CWE-328: Use of Weak Hash
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/csi-translation-lib/plugins/rbd.go:139`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-md5` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/csi-translation-lib/plugins/rbd.go:139 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-md5` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 250. Detected MD5 hash algorithm which is considered insecure. MD5 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead.

- Finding ID: `7cbf7155ce59`
- Category: CWE-328: Use of Weak Hash
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/csi-translation-lib/plugins/rbd.go:184`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-md5` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/csi-translation-lib/plugins/rbd.go:184 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-md5` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 251. Detected MD5 hash algorithm which is considered insecure. MD5 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead.

- Finding ID: `aa5703413572`
- Category: CWE-328: Use of Weak Hash
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/csi-translation-lib/plugins/rbd.go:294`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-md5` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/csi-translation-lib/plugins/rbd.go:294 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-md5` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 252. 使用弱加密算法或不安全哈希

- Finding ID: `911bdf7ee7d4`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/endpointslice/util/controller_utils.go:20`
- Scanner: rule-based-scanner

```text
"crypto/md5"
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | staging/src/k8s.io/endpointslice/util/controller_utils.go:20 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 253. Detected MD5 hash algorithm which is considered insecure. MD5 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead.

- Finding ID: `b52c47487090`
- Category: CWE-328: Use of Weak Hash
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/endpointslice/util/controller_utils.go:86`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-md5` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/endpointslice/util/controller_utils.go:86 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-md5` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 254. When running containers in Kubernetes, it's important to ensure that they  are properly secured to prevent privilege escalation attacks.  One potential vulnerability is when a container is allowed to run  applications as the root user, which could allow an attacker to gain  access to sensitive resources. To mitigate this risk, it's recommended to  add a `securityContext` to the container, with the parameter `runAsNonRoot`  set to `true`. This will ensure that the container runs as a non-root user,  limiting the damage that could be caused by any potential attacks. By  adding a `securityContext` to the container in your Kubernetes pod, you can  help to ensure that your containerized applications are more secure and  less vulnerable to privilege escalation attacks.

- Finding ID: `0d368c232e83`
- Category: CWE-250: Execution with Unnecessary Privileges
- Severity: Low
- Confidence: Medium
- Location: `staging/src/k8s.io/kms/internal/plugins/mock/kms.yaml:9`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.run-as-non-root.run-as-non-root` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/kms/internal/plugins/mock/kms.yaml:9 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.run-as-non-root.run-as-non-root` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 255. When running containers in Kubernetes, it's important to ensure that they  are properly secured to prevent privilege escalation attacks.  One potential vulnerability is when a container is allowed to run  applications as the root user, which could allow an attacker to gain  access to sensitive resources. To mitigate this risk, it's recommended to  add a `securityContext` to the container, with the parameter `runAsNonRoot`  set to `true`. This will ensure that the container runs as a non-root user,  limiting the damage that could be caused by any potential attacks. By  adding a `securityContext` to the container in your Kubernetes pod, you can  help to ensure that your containerized applications are more secure and  less vulnerable to privilege escalation attacks.

- Finding ID: `ee77e68b217a`
- Category: CWE-250: Execution with Unnecessary Privileges
- Severity: Low
- Confidence: Medium
- Location: `staging/src/k8s.io/kube-aggregator/artifacts/hostpath-pods/insecure-etcd-pod.yaml:6`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.run-as-non-root.run-as-non-root` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/kube-aggregator/artifacts/hostpath-pods/insecure-etcd-pod.yaml:6 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.run-as-non-root.run-as-non-root` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 256. When running containers in Kubernetes, it's important to ensure that they  are properly secured to prevent privilege escalation attacks.  One potential vulnerability is when a container is allowed to run  applications as the root user, which could allow an attacker to gain  access to sensitive resources. To mitigate this risk, it's recommended to  add a `securityContext` to the container, with the parameter `runAsNonRoot`  set to `true`. This will ensure that the container runs as a non-root user,  limiting the damage that could be caused by any potential attacks. By  adding a `securityContext` to the container in your Kubernetes pod, you can  help to ensure that your containerized applications are more secure and  less vulnerable to privilege escalation attacks.

- Finding ID: `5b7b6012d941`
- Category: CWE-250: Execution with Unnecessary Privileges
- Severity: Low
- Confidence: Medium
- Location: `staging/src/k8s.io/kube-aggregator/artifacts/self-contained/etcd-pod.yaml:15`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.run-as-non-root.run-as-non-root` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/kube-aggregator/artifacts/self-contained/etcd-pod.yaml:15 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.run-as-non-root.run-as-non-root` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 257. When running containers in Kubernetes, it's important to ensure that they  are properly secured to prevent privilege escalation attacks.  One potential vulnerability is when a container is allowed to run  applications as the root user, which could allow an attacker to gain  access to sensitive resources. To mitigate this risk, it's recommended to  add a `securityContext` to the container, with the parameter `runAsNonRoot`  set to `true`. This will ensure that the container runs as a non-root user,  limiting the damage that could be caused by any potential attacks. By  adding a `securityContext` to the container in your Kubernetes pod, you can  help to ensure that your containerized applications are more secure and  less vulnerable to privilege escalation attacks.

- Finding ID: `e43ccea84be3`
- Category: CWE-250: Execution with Unnecessary Privileges
- Severity: Low
- Confidence: Medium
- Location: `staging/src/k8s.io/kube-aggregator/artifacts/self-contained/kubernetes-discover-pod.yaml:15`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.kubernetes.security.run-as-non-root.run-as-non-root` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/kube-aggregator/artifacts/self-contained/kubernetes-discover-pod.yaml:15 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.kubernetes.security.run-as-non-root.run-as-non-root` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 258. 使用弱加密算法或不安全哈希

- Finding ID: `f39089ef7032`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/kubectl/pkg/util/util.go:20`
- Scanner: rule-based-scanner

```text
"crypto/md5"
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | staging/src/k8s.io/kubectl/pkg/util/util.go:20 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 259. Detected MD5 hash algorithm which is considered insecure. MD5 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead.

- Finding ID: `7d2e1837ac7b`
- Category: CWE-328: Use of Weak Hash
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/kubectl/pkg/util/util.go:50`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-md5` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/kubectl/pkg/util/util.go:50 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-md5` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 260. Do not use `math/rand`. Use `crypto/rand` instead.

- Finding ID: `7500bcfd6da0`
- Category: CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG)
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/legacy-cloud-providers/azure/retry/azure_retry.go:23`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/legacy-cloud-providers/azure/retry/azure_retry.go:23 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 261. 使用弱加密算法或不安全哈希

- Finding ID: `27b4b86bc9aa`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/legacy-cloud-providers/gce/gce_loadbalancer_naming.go:23`
- Scanner: rule-based-scanner

```text
"crypto/sha1"
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | staging/src/k8s.io/legacy-cloud-providers/gce/gce_loadbalancer_naming.go:23 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 262. Detected SHA1 hash algorithm which is considered insecure. SHA1 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead.

- Finding ID: `558139b04b93`
- Category: CWE-328: Use of Weak Hash
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/legacy-cloud-providers/gce/gce_loadbalancer_naming.go:47`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-sha1` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/legacy-cloud-providers/gce/gce_loadbalancer_naming.go:47 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-sha1` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 263. Do not use `math/rand`. Use `crypto/rand` instead.

- Finding ID: `4de63416a5fd`
- Category: CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG)
- Severity: Medium
- Confidence: Medium
- Location: `staging/src/k8s.io/legacy-cloud-providers/vsphere/vsphere_util.go:26`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | staging/src/k8s.io/legacy-cloud-providers/vsphere/vsphere_util.go:26 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 264. 敏感数据可能写入日志或错误响应

- Finding ID: `0fd8109afb22`
- Category: Sensitive Data Exposure
- Severity: Medium
- Confidence: Low
- Location: `cluster/gce/gci/configure.sh:162`
- Scanner: rule-based-scanner

```text
| python3 -c 'import sys; import json; print(json.loads(sys.stdin.read())["access_token"])'
```

Scanner evidence: 规则 `sensitive-data-exposure-log` 命中了高风险代码模式。

Recommendation: 脱敏后再记录日志，禁止将密钥、Token、卡号等写入日志或错误响应。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | cluster/gce/gci/configure.sh:162 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `sensitive-data-exposure-log` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 265. 敏感数据可能写入日志或错误响应

- Finding ID: `195ece242995`
- Category: Sensitive Data Exposure
- Severity: Medium
- Confidence: Low
- Location: `pkg/volume/csi/csi_mounter.go:238`
- Scanner: rule-based-scanner

```text
return volumetypes.NewTransientOperationFailure(log("mounter.SetUpAt failed to get service accoount token attributes: %v", err))
```

Scanner evidence: 规则 `sensitive-data-exposure-log` 命中了高风险代码模式。

Recommendation: 脱敏后再记录日志，禁止将密钥、Token、卡号等写入日志或错误响应。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | pkg/volume/csi/csi_mounter.go:238 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `sensitive-data-exposure-log` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 266. 敏感数据可能写入日志或错误响应

- Finding ID: `62063227cca2`
- Category: Sensitive Data Exposure
- Severity: Medium
- Confidence: Low
- Location: `pkg/volume/csi/csi_mounter.go:359`
- Scanner: rule-based-scanner

```text
klog.V(5).Infof(log("CSIDriver %q not found, not adding service account token information", c.driverName))
```

Scanner evidence: 规则 `sensitive-data-exposure-log` 命中了高风险代码模式。

Recommendation: 脱敏后再记录日志，禁止将密钥、Token、卡号等写入日志或错误响应。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | pkg/volume/csi/csi_mounter.go:359 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `sensitive-data-exposure-log` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 267. 敏感数据可能写入日志或错误响应

- Finding ID: `e9a9d317d937`
- Category: Sensitive Data Exposure
- Severity: Medium
- Confidence: Low
- Location: `pkg/volume/csi/csi_mounter.go:395`
- Scanner: rule-based-scanner

```text
klog.V(4).Infof(log("Fetched service account token attrs for CSIDriver %q", c.driverName))
```

Scanner evidence: 规则 `sensitive-data-exposure-log` 命中了高风险代码模式。

Recommendation: 脱敏后再记录日志，禁止将密钥、Token、卡号等写入日志或错误响应。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | pkg/volume/csi/csi_mounter.go:395 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `sensitive-data-exposure-log` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 268. 敏感数据可能写入日志或错误响应

- Finding ID: `830c2f282812`
- Category: Sensitive Data Exposure
- Severity: Medium
- Confidence: Low
- Location: `pkg/volume/csi/csi_util.go:49`
- Scanner: rule-based-scanner

```text
return credentials, errors.New(log("failed to find the secret %s in the namespace %s with error: %v", secretRef.Name, secretRef.Namespace, err))
```

Scanner evidence: 规则 `sensitive-data-exposure-log` 命中了高风险代码模式。

Recommendation: 脱敏后再记录日志，禁止将密钥、Token、卡号等写入日志或错误响应。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | pkg/volume/csi/csi_util.go:49 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `sensitive-data-exposure-log` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 269. 敏感数据可能写入日志或错误响应

- Finding ID: `50579c9f1b13`
- Category: Sensitive Data Exposure
- Severity: Medium
- Confidence: Low
- Location: `staging/src/k8s.io/legacy-cloud-providers/azure/auth/azure_auth.go:157`
- Scanner: rule-based-scanner

```text
return nil, fmt.Errorf("got error(%v) in getting multi-tenant service principal token", err)
```

Scanner evidence: 规则 `sensitive-data-exposure-log` 命中了高风险代码模式。

Recommendation: 脱敏后再记录日志，禁止将密钥、Token、卡号等写入日志或错误响应。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | staging/src/k8s.io/legacy-cloud-providers/azure/auth/azure_auth.go:157 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `sensitive-data-exposure-log` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 270. 敏感数据可能写入日志或错误响应

- Finding ID: `04f0f7b16c9e`
- Category: Sensitive Data Exposure
- Severity: Medium
- Confidence: Low
- Location: `staging/src/k8s.io/legacy-cloud-providers/azure/auth/azure_auth.go:191`
- Scanner: rule-based-scanner

```text
return nil, fmt.Errorf("got error(%v) in getting network resources service principal token", err)
```

Scanner evidence: 规则 `sensitive-data-exposure-log` 命中了高风险代码模式。

Recommendation: 脱敏后再记录日志，禁止将密钥、Token、卡号等写入日志或错误响应。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | staging/src/k8s.io/legacy-cloud-providers/azure/auth/azure_auth.go:191 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `sensitive-data-exposure-log` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |
