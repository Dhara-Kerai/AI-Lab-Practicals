
from flask import Flask, request, render_template_string

app = Flask(__name__)

# Propositional logic rules:
# IF smoke_detected THEN fire_alarm
# IF fire_alarm THEN emergency_alert
# IF smoke_detected THEN fire_risk

RULES = [
    ("Smoke detected", "Fire alarm activated",
     "IF smoke_detected THEN fire_alarm"),
    ("Fire alarm activated", "Emergency alert required",
     "IF fire_alarm THEN emergency_alert"),
    ("Smoke detected", "Fire risk suspected",
     "IF smoke_detected THEN fire_risk"),
    ("High temperature detected", "Fire risk suspected",
     "IF high_temperature THEN fire_risk"),
]

FACT_NAMES = {
    "smoke_detected": "Smoke detected",
    "high_temperature": "High temperature detected",
}

CONCLUSION_NAMES = {
    "fire_alarm": "Fire alarm activated",
    "emergency_alert": "Emergency alert required",
    "fire_risk": "Fire risk suspected",
}


def forward_chaining(initial_facts):
    facts = set(initial_facts)
    explanation = []
    changed = True

    while changed:
        changed = False

        for condition, conclusion, rule_text in RULES:
            if condition == "Smoke detected":
                premise = "smoke_detected"
            else:
                premise = "high_temperature"

            # Match the logical rule to its actual premise.
            if "IF fire_alarm" in rule_text:
                premise = "fire_alarm"
            elif "IF smoke_detected" in rule_text:
                premise = "smoke_detected"
            elif "IF high_temperature" in rule_text:
                premise = "high_temperature"

            target = {
                "Fire alarm activated": "fire_alarm",
                "Emergency alert required": "emergency_alert",
                "Fire risk suspected": "fire_risk",
            }[conclusion]

            if premise in facts and target not in facts:
                facts.add(target)
                explanation.append({
                    "rule": rule_text,
                    "result": conclusion,
                    "reason": f"{FACT_NAMES.get(premise, CONCLUSION_NAMES.get(premise, premise))} is known."
                })
                changed = True

    return facts, explanation


PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>AI Logic Reasoner - Practical 11</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
        body {
            font-family: Arial, sans-serif;
            margin: 0;
            padding: 24px;
            color: #243047;
            background: #f2f5fa;
        }
        .container { max-width: 900px; margin: auto; }
        header {
            background: #243047;
            color: white;
            padding: 26px;
            border-radius: 14px;
            margin-bottom: 20px;
        }
        header p { color: #d4dced; line-height: 1.6; }
        .card {
            background: white;
            border: 1px solid #e0e6ef;
            border-radius: 13px;
            padding: 22px;
            margin-bottom: 18px;
        }
        h2 { font-size: 19px; margin-top: 0; }
        .facts {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 12px;
        }
        label {
            display: flex;
            align-items: center;
            gap: 10px;
            padding: 15px;
            background: #f5f7fc;
            border-radius: 9px;
            cursor: pointer;
        }
        input { accent-color: #6555d9; width: 17px; height: 17px; }
        button {
            border: none;
            border-radius: 8px;
            padding: 12px 18px;
            background: #6555d9;
            color: white;
            font-size: 14px;
            font-weight: bold;
            cursor: pointer;
            margin-top: 16px;
        }
        .rule {
            padding: 12px;
            margin: 9px 0;
            background: #f4f5fb;
            border-left: 4px solid #8a7de3;
            border-radius: 5px;
            font-size: 14px;
        }
        .conclusion {
            padding: 13px;
            background: #e7f8ee;
            border-radius: 8px;
            margin: 9px 0;
            color: #206a48;
        }
        .step {
            border: 1px solid #e1e6ef;
            border-radius: 9px;
            padding: 14px;
            margin: 10px 0;
        }
        .step p, .muted {
            color: #6d778b;
            font-size: 13px;
            line-height: 1.6;
        }
        .tag {
            display: inline-block;
            padding: 5px 8px;
            background: #eeeaff;
            color: #5140bb;
            border-radius: 5px;
            font-size: 12px;
        }
        @media (max-width: 600px) {
            .facts { grid-template-columns: 1fr; }
            body { padding: 12px; }
        }
    </style>
</head>
<body>
<div class="container">
    <header>
        <p>ARTIFICIAL INTELLIGENCE · PRACTICAL 11</p>
        <h1>AI Logic Reasoning System</h1>
        <p>Select known facts and let the inference engine derive
        new conclusions using propositional logic and forward chaining.</p>
    </header>

    <section class="card">
        <h2>1. Select the known facts</h2>
        <form method="post">
            <div class="facts">
                {% for key, name in fact_names.items() %}
                <label>
                    <input type="checkbox" name="facts" value="{{ key }}"
                    {% if key in selected %}checked{% endif %}>
                    {{ name }}
                </label>
                {% endfor %}
            </div>
            <button type="submit">Run Logical Inference →</button>
        </form>
        <p class="muted">Select one or both facts. You can change them and run the inference again.</p>
    </section>

    <section class="card">
        <h2>2. Knowledge base — logical rules</h2>
        <div class="rule">R1: Smoke → Fire alarm</div>
        <div class="rule">R2: Fire alarm → Emergency alert</div>
        <div class="rule">R3: Smoke → Fire risk</div>
        <div class="rule">R4: High temperature → Fire risk</div>
        <p class="muted">The arrow means “implies”. Each rule represents a logical relationship.</p>
    </section>

    {% if submitted %}
    <section class="card">
        <h2>3. Inference results</h2>
        <p><b>Initial facts:</b></p>
        {% if selected %}
            {% for key in selected %}
                <span class="tag">{{ fact_names[key] }}</span>
            {% endfor %}
        {% else %}
            <p class="muted">No initial facts were selected.</p>
        {% endif %}

        <h3>Rules fired</h3>
        {% if steps %}
            {% for step in steps %}
            <div class="step">
                <b>{{ loop.index }}. {{ step.result }}</b>
                <p>Rule applied: {{ step.rule }}</p>
                <p>Reason: {{ step.reason }}</p>
            </div>
            {% endfor %}
        {% else %}
            <p class="muted">No rules fired because none of the selected facts matched a rule.</p>
        {% endif %}

        <h3>Derived conclusions</h3>
        {% if conclusions %}
            {% for conclusion in conclusions %}
                <div class="conclusion">✓ {{ conclusion }}</div>
            {% endfor %}
        {% else %}
            <p class="muted">No new conclusions could be derived.</p>
        {% endif %}
    </section>
    {% endif %}

    <section class="card">
        <h2>How the inference works</h2>
        <p class="muted">
            Forward chaining starts with known facts, checks rules whose
            conditions are satisfied, adds their conclusions, and repeats
            until no new conclusions can be derived.
        </p>
    </section>
</div>
</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def home():
    selected = request.form.getlist("facts") if request.method == "POST" else []
    submitted = request.method == "POST"

    facts, steps = forward_chaining(selected)

    conclusions = [
        CONCLUSION_NAMES[key]
        for key in ("fire_alarm", "emergency_alert", "fire_risk")
        if key in facts and key not in selected
    ]

    return render_template_string(
        PAGE,
        fact_names=FACT_NAMES,
        selected=selected,
        submitted=submitted,
        steps=steps,
        conclusions=conclusions,
    )


if __name__ == "__main__":
    app.run(debug=True)
