
from flask import Flask, request, render_template_string
import pandas as pd
from scipy.stats import ttest_ind
from pgmpy.models import DiscreteBayesianNetwork
from pgmpy.factors.discrete import TabularCPD
from pgmpy.inference import VariableElimination

app = Flask(__name__)

# ---------------- DATASET ----------------

data = {
    "StudyHours": [
        "Low", "Low", "Low", "Medium", "Medium",
        "Medium", "High", "High", "High", "High"
    ],
    "Pass": [
        "No", "No", "Yes", "Yes", "Yes",
        "Yes", "Yes", "Yes", "Yes", "Yes"
    ]
}

df = pd.DataFrame(data)

# ---------------- BAYESIAN NETWORK ----------------

model = DiscreteBayesianNetwork([
    ("StudyHours", "Pass")
])

cpd_study = TabularCPD(
    variable="StudyHours",
    variable_card=3,
    values=[[0.3], [0.3], [0.4]],
    state_names={
        "StudyHours": ["Low", "Medium", "High"]
    }
)

cpd_pass = TabularCPD(
    variable="Pass",
    variable_card=2,
    values=[
        [0.8, 0.3, 0.1],
        [0.2, 0.7, 0.9]
    ],
    evidence=["StudyHours"],
    evidence_card=[3],
    state_names={
        "Pass": ["No", "Yes"],
        "StudyHours": ["Low", "Medium", "High"]
    }
)

model.add_cpds(cpd_study, cpd_pass)

if not model.check_model():
    raise ValueError("Invalid Bayesian Network")

inference = VariableElimination(model)

# ---------------- HYPOTHESIS TESTING ----------------

passed_students = [6, 7, 8, 8, 9, 10]
failed_students = [2, 3, 3, 4, 4, 5]

t_statistic, p_value = ttest_ind(
    passed_students,
    failed_students
)

alpha = 0.05

# ---------------- USER INTERFACE ----------------

HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>StudyInsight AI</title>

<style>
* { box-sizing: border-box; }

body {
    margin: 0;
    font-family: Arial, sans-serif;
    background: #f3f6fb;
    color: #1e293b;
}

header {
    background: #172b4d;
    color: white;
    padding: 28px 7%;
}

header h1 { margin: 0 0 8px; }
header p { margin: 0; color: #d5dfef; }

main {
    max-width: 1100px;
    margin: 30px auto;
    padding: 0 20px;
}

.cards {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(230px, 1fr));
    gap: 18px;
    margin-bottom: 22px;
}

.card, section {
    background: white;
    border: 1px solid #e1e8f0;
    border-radius: 14px;
    padding: 24px;
    box-shadow: 0 5px 18px rgba(30, 50, 80, 0.04);
}

.eyebrow {
    color: #64748b;
    font-size: 13px;
    text-transform: uppercase;
    letter-spacing: 1px;
}

.metric {
    font-size: 30px;
    font-weight: bold;
    color: #177a62;
    margin: 12px 0;
}

h2 { margin-top: 0; font-size: 21px; }

label {
    display: block;
    font-weight: bold;
    margin: 16px 0 8px;
}

select, button {
    width: 100%;
    padding: 12px;
    border-radius: 8px;
    font-size: 15px;
}

select {
    border: 1px solid #cbd5e1;
    background: white;
}

button {
    margin-top: 16px;
    background: #177a62;
    color: white;
    border: none;
    font-weight: bold;
    cursor: pointer;
}

button:hover { background: #105e4b; }

.result {
    margin-top: 20px;
    background: #e8f7f0;
    border-left: 4px solid #177a62;
    border-radius: 8px;
    padding: 16px;
}

.result h3 { margin-top: 0; }

.data-table {
    width: 100%;
    border-collapse: collapse;
    margin-top: 14px;
}

.data-table th, .data-table td {
    text-align: left;
    padding: 12px;
    border-bottom: 1px solid #e5eaf1;
}

.data-table th {
    background: #f1f5f9;
}

.note {
    color: #64748b;
    font-size: 13px;
    line-height: 1.6;
}

footer {
    text-align: center;
    padding: 25px;
    color: #64748b;
}

@media (max-width: 600px) {
    header { padding: 24px 20px; }
    main { padding: 0 12px; }
    .card, section { padding: 18px; }
}
</style>
</head>

<body>
<header>
    <h1>StudyInsight AI</h1>
    <p>Bayesian inference and statistical hypothesis testing</p>
</header>

<main>
    <div class="cards">
        <div class="card">
            <div class="eyebrow">AI Module</div>
            <h2>Bayesian Network</h2>
            <p>Estimate passing probability from study-hour categories.</p>
            <div class="metric">90%</div>
            <div class="note">Passing probability for High study hours,
            using the configured conditional probability table.</div>
        </div>

        <div class="card">
            <div class="eyebrow">Statistics Module</div>
            <h2>Independent t-test</h2>
            <p>Compare numerical study-hour samples from two groups.</p>
            <div class="metric">{{ "%.4f"|format(p_value) }}</div>
            <div class="note">Calculated p-value for the supplied samples.</div>
        </div>
    </div>

    <section>
        <h2>01. Bayesian Probability Analysis</h2>
        <p>Select a study-hour category to calculate the probability
        of passing according to the Bayesian Network.</p>

        <form method="POST">
            <label for="study_hours">Study-hour category</label>
            <select name="study_hours" id="study_hours">
                {% for level in levels %}
                <option value="{{ level }}"
                    {% if level == selected %}selected{% endif %}>
                    {{ level }}
                </option>
                {% endfor %}
            </select>
            <button type="submit">Calculate Probability</button>
        </form>

        {% if probability is not none %}
        <div class="result">
            <h3>Inference Result</h3>
            <p><strong>Study hours:</strong> {{ selected }}</p>
            <p><strong>Probability of passing:</strong>
                {{ "%.1f"|format(probability * 100) }}%</p>
            <p><strong>Probability of not passing:</strong>
                {{ "%.1f"|format((1 - probability) * 100) }}%</p>
            <p class="note">This result follows the probabilities
            configured in the Bayesian Network. It is not a guarantee
            of an individual student's outcome.</p>
        </div>
        {% endif %}
    </section>

    <br>

    <section>
        <h2>02. Hypothesis Testing</h2>
        <p><strong>Null hypothesis (H0):</strong> The two population
        means are equal.</p>
        <p><strong>Alternative hypothesis (H1):</strong> The population
        means differ.</p>

        <div class="cards">
            <div class="card">
                <div class="eyebrow">T-statistic</div>
                <div class="metric">{{ "%.4f"|format(t_statistic) }}</div>
            </div>
            <div class="card">
                <div class="eyebrow">P-value</div>
                <div class="metric">{{ "%.6f"|format(p_value) }}</div>
            </div>
        </div>

        <p><strong>Significance level:</strong> 0.05</p>

        <div class="result">
            <h3>{{ decision }}</h3>
            <p>{{ interpretation }}</p>
        </div>

        <p class="note">The t-test uses the two numerical samples
        specified in the Python program. These are illustrative data,
        separate from the categorical dataset displayed below.</p>
    </section>

    <br>

    <section>
        <h2>03. Student Dataset</h2>
        <p>Sample records used to illustrate the relationship
        between study hours and passing outcomes.</p>
        {{ table_html | safe }}
    </section>

    <br>

    <section>
        <h2>04. Ethics and Limitations</h2>
        <ul>
            <li><strong>Privacy:</strong> Student information should
            be handled confidentially.</li>
            <li><strong>Bias:</strong> The small illustrative dataset
            does not represent all students.</li>
            <li><strong>Explainability:</strong> The Bayesian result
            follows the specified probability tables, which should
            be disclosed to users.</li>
            <li><strong>Responsible use:</strong> These estimates
            should not be used alone to make academic decisions.</li>
            <li><strong>Statistical caution:</strong> A t-test result
            does not establish causation and depends on assumptions
            about the data.</li>
        </ul>
    </section>
</main>

<footer>StudyInsight AI | Educational Prototype</footer>
</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def home():
    levels = ["Low", "Medium", "High"]
    selected = request.form.get("study_hours", "High")

    if selected not in levels:
        selected = "High"

    result = inference.query(
        variables=["Pass"],
        evidence={"StudyHours": selected}
    )

    probability = float(result.get_value(Pass="Yes"))

    if p_value < alpha:
        decision = "Reject the Null Hypothesis (H0)"
        interpretation = (
            "The sample provides statistically significant evidence "
            "of a difference between the two group means at the 0.05 level."
        )
    else:
        decision = "Fail to Reject the Null Hypothesis (H0)"
        interpretation = (
            "The sample does not provide sufficient evidence of a "
            "difference between the two group means at the 0.05 level."
        )

    return render_template_string(
        HTML,
        levels=levels,
        selected=selected,
        probability=probability,
        t_statistic=float(t_statistic),
        p_value=float(p_value),
        decision=decision,
        interpretation=interpretation,
        table_html=df.to_html(
            index=False,
            classes="data-table",
            border=0
        )
    )


if __name__ == "__main__":
    app.run(debug=True)
