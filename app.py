
from flask import Flask, render_template, request
from security import (
    evaluate_security,
    calculate_trust_score,
    simulate_attack,
    ATTACK_SCENARIOS
)
from datetime import datetime
import csv
import os

app = Flask(__name__)

LOG_FILE = "security_logs.csv"

# Initialize CSV log file
if not os.path.exists(LOG_FILE):
    with open(LOG_FILE, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            "Timestamp",
            "Trust Score",
            "Execution Domain",
            "Operation",
            "DAC",
            "SELinux Simulation",
            "Final Result"
        ])


def save_log(result):
    with open(LOG_FILE, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            result["trust_score"],
            result["domain"],
            result["operation"],
            result["dac"],
            result["selinux"],
            result["final_result"]
        ])


def read_logs():
    with open(LOG_FILE, "r", newline="") as file:
        reader = list(csv.DictReader(file))
        return reader[-10:][::-1]


@app.route("/", methods=["GET", "POST"])
def dashboard():

    results = []
    score = None
    domain = None
    attack_result = None
    error = None

    if request.method == "POST":

        try:
            values = [
                int(request.form[name])
                for name in [
                    "identity",
                    "platform",
                    "behaviour",
                    "context"
                ]
            ]

            if any(value < 0 or value > 100 for value in values):
                raise ValueError

            score = calculate_trust_score(*values)
            domain = (
                "high_trust" if score >= 80
                else "restricted" if score >= 50
                else "blocked"
            )

            action = request.form.get("action", "evaluate_all")

            # Evaluate all security operations
            if action == "evaluate_all":

                for operation in ATTACK_SCENARIOS:

                    result = evaluate_security(score, operation)

                    result["operation"] = operation.replace(
                        "_", " "
                    ).title()

                    results.append(result)
                    save_log(result)

            # Run an individual attack simulation
            elif action == "simulate_attack":

                operation = request.form.get("operation")

                if operation not in ATTACK_SCENARIOS:
                    raise ValueError

                result = simulate_attack(score, operation)

                result["operation"] = result["attack_name"]

                attack_result = result
                save_log(result)

            else:
                raise ValueError

        except (ValueError, KeyError):
            error = "Invalid input. Enter scores between 0 and 100 and select a valid operation."

    logs = read_logs()

    return render_template(
        "index.html",
        results=results,
        score=score,
        domain=domain,
        logs=logs,
        attack_result=attack_result,
        attack_scenarios=ATTACK_SCENARIOS,
        error=error
    )


if __name__ == "__main__":
    app.run(debug=True)
