
# Runtime Enforcement for DevSecOps Pipelines
# Simulated DAC and SELinux Security Engine
# Attack Simulation Module

def calculate_trust_score(identity, platform, behaviour, context):
    score = (
        identity * 0.25 +
        platform * 0.25 +
        behaviour * 0.25 +
        context * 0.25
    )
    return round(score, 2)


def get_execution_domain(score):
    if score >= 80:
        return "high_trust"
    elif score >= 50:
        return "restricted"
    else:
        return "blocked"


# Simulated Linux DAC permissions
def check_dac(operation):
    dac_permissions = {
        "file_write": True,
        "sensitive_read": True,
        "privileged_port": False,
        "unauthorized_exec": True
    }

    return dac_permissions.get(operation, False)


# Simulated SELinux mandatory access policies
def check_selinux(domain, operation):
    policies = {
        "high_trust": [
            "file_write",
            "sensitive_read"
        ],

        "restricted": [
            "file_write"
        ],

        "blocked": []
    }

    return operation in policies.get(domain, [])


# Attack scenarios used by the simulation
ATTACK_SCENARIOS = {
    "file_write": {
        "name": "Unauthorized File Modification",
        "description": "Attempts to modify a protected file."
    },

    "sensitive_read": {
        "name": "Sensitive Data Access",
        "description": "Attempts to read sensitive information."
    },

    "privileged_port": {
        "name": "Privileged Port Access",
        "description": "Attempts to access a restricted network port."
    },

    "unauthorized_exec": {
        "name": "Unauthorized Code Execution",
        "description": "Attempts to execute an unauthorized program."
    }
}


def evaluate_security(score, operation):

    domain = get_execution_domain(score)

    # DAC and SELinux are evaluated independently
    dac_result = check_dac(operation)
    selinux_result = check_selinux(domain, operation)

    dac_status = "ALLOWED" if dac_result else "DENIED"

    selinux_status = (
        "ALLOWED" if selinux_result else "DENIED"
    )

    # Final decision requires both permissions
    final_status = (
        "ALLOWED"
        if dac_result and selinux_result
        else "DENIED"
    )

    return {
        "trust_score": score,
        "domain": domain,
        "dac": dac_status,
        "selinux": selinux_status,
        "final_result": final_status
    }


def simulate_attack(score, operation):

    result = evaluate_security(score, operation)

    scenario = ATTACK_SCENARIOS.get(
        operation,
        {
            "name": operation,
            "description": "Unknown operation"
        }
    )

    result["attack_name"] = scenario["name"]
    result["description"] = scenario["description"]

    return result


if __name__ == "__main__":

    score = calculate_trust_score(90, 90, 90, 90)

    print("\nRUNTIME SECURITY - ATTACK SIMULATION")
    print("------------------------------------")
    print("Trust Score:", score)
    print("Execution Domain:", get_execution_domain(score))

    for operation in ATTACK_SCENARIOS:

        result = simulate_attack(score, operation)

        print("\nAttack:", result["attack_name"])
        print("DAC:", result["dac"])
        print("SELinux:", result["selinux"])
        print("Final Decision:", result["final_result"])
