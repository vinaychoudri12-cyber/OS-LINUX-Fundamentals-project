# Runtime Enforcement for DevSecOps Pipelines
### Evaluating SELinux Mandatory Access Control with Trust-Gated Execution

## 📌 Project Overview

This project focuses on improving security in DevSecOps pipelines by combining **SELinux Mandatory Access Control (MAC)** with a trust-based execution mechanism.

Traditional security scanning tools such as Bandit, Hadolint, and Trivy identify vulnerabilities but do not directly enforce restrictions on running processes.

This project explores how SELinux can provide an additional layer of runtime security by controlling access to files, sensitive data, and system resources based on security policies.

A trust-scoring mechanism is also designed to classify execution requests into different security levels and determine whether an operation should be permitted or denied.

## 🎯 Objectives

- Understand and implement SELinux Mandatory Access Control.
- Evaluate the difference between Discretionary Access Control (DAC) and Mandatory Access Control (MAC).
- Develop a trust-scoring mechanism for execution requests.
- Restrict unauthorized file access and code execution.
- Monitor SELinux Access Vector Cache (AVC) denial messages.
- Evaluate runtime enforcement in a controlled Linux environment.

## ⚙️ Technologies Used

| Technology | Purpose |
|---|---|
| AlmaLinux 9.8 | Linux testing environment |
| SELinux | Mandatory Access Control |
| Python 3 | Trust-scoring and automation |
| Flask | Web-based monitoring interface |
| Git & GitHub | Version control |
| CSV | Security event logging |
| Linux Terminal | System administration |

## 🏗️ System Architecture

The proposed system follows this workflow:

1. **Identity Verification:** Collect identity-related information.
2. **Trust Evaluation:** Calculate a trust score based on identity, platform, behaviour, and context.
3. **Execution Classification:** Assign a security domain based on the calculated score.
4. **DAC Evaluation:** Check conventional Linux file permissions.
5. **SELinux Enforcement:** Apply mandatory access control policies.
6. **Final Decision:** Allow or deny the requested operation.
7. **Logging:** Record execution decisions and security events.

## 🔐 Trust Classification

The system uses three execution domains:

| Trust Score | Execution Domain |
|---|---|
| 80–100 | High Trust |
| 50–79 | Restricted |
| Below 50 | Blocked |

The trust score is calculated using four factors:

- Identity
- Platform
- Behaviour
- Context

## 🛡️ SELinux Implementation

SELinux is configured in **Enforcing Mode** in the AlmaLinux environment.

The implementation focuses on:

- Understanding SELinux security contexts.
- Examining SELinux policies.
- Monitoring AVC denial logs.
- Testing restricted file and process access.
- Evaluating policy-based access control.

The project aims to demonstrate how SELinux can enforce restrictions beyond ordinary Linux file permissions.

## 💻 Development Environment

- Host Machine: MacBook Air (Apple Silicon)
- Virtualization: UTM
- Virtual Machine: QEMU ARM64
- Guest Operating System: AlmaLinux 9.8
- SELinux Status: Enforcing
- Python Version: Python 3

## 🚀 Project Setup

### 1. Clone the repository

```bash
git clone <YOUR-GITHUB-REPOSITORY-URL>
```

### 2. Navigate to the project directory

```bash
cd selinux-project
```

### 3. Install required packages

```bash
sudo dnf install -y python3 git nano policycoreutils policycoreutils-python-utils
```

### 4. Verify SELinux status

```bash
getenforce
```

Expected output:

```text
Enforcing
```

## 📊 Expected Outcomes

- Demonstration of SELinux Mandatory Access Control.
- Comparison between DAC and MAC.
- Trust-based execution classification.
- Identification of unauthorized access attempts.
- Analysis of SELinux access denials.
- Improved understanding of runtime security enforcement.

## 📁 Project Status

**Currently in Development**

The AlmaLinux 9.8 virtual machine has been installed successfully, and SELinux has been verified in Enforcing mode.

The next development stages include implementing trust-based execution, configuring SELinux policies, integrating monitoring, and evaluating the results.

## 👨‍💻 Project Team

- Sachin S
- Vinay

## 🎓 Academic Information

**Course:** Operating Systems Mini Project

**Department:** Electronics and Communication Engineering

**Institution:** Nitte Meenakshi Institute of Technology

## 📜 Conclusion

This project demonstrates an approach to strengthening DevSecOps runtime security through the combination of trust-based execution decisions and SELinux Mandatory Access Control.

By evaluating both traditional Linux permissions and SELinux policies, the project aims to demonstrate how unauthorized operations can be restricted at runtime.
