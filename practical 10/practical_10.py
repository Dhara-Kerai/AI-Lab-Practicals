
from flask import Flask, request, render_template_string, redirect, url_for
import copy

app = Flask(__name__)

SIZE = 4
GOAL = (3, 3)
WALL = (1, 1)
GAMMA = 0.9
THETA = 0.01

ACTIONS = {
    "↑": (-1, 0),
    "↓": (1, 0),
    "←": (0, -1),
    "→": (0, 1)
}

# One shared simulation for this simple lab application
values = [[0.0] * SIZE for _ in range(SIZE)]
iteration = 0
converged = False
history = []


def next_state(r, c, dr, dc):
    nr, nc = r + dr, c + dc

    if not (0 <= nr < SIZE and 0 <= nc < SIZE):
        return r, c

    if (nr, nc) == WALL:
        return r, c

    return nr, nc


def perform_iteration():
    global values, iteration, converged, history

    new_values = copy.deepcopy(values)
    largest_change = 0

    for r in range(SIZE):
        for c in range(SIZE):
            if (r, c) == GOAL or (r, c) == WALL:
                continue

            best = float("-inf")

            for arrow, (dr, dc) in ACTIONS.items():
                nr, nc = next_state(r, c, dr, dc)

                # Reward for entering the goal; otherwise each move costs 1
                reward = 10 if (nr, nc) == GOAL else -1
                score = reward + GAMMA * values[nr][nc]
                best = max(best, score)

            new_values[r][c] = best
            largest_change = max(
                largest_change,
                abs(new_values[r][c] - values[r][c])
            )

    values = new_values
    iteration += 1
    converged = largest_change < THETA
    history.append([row[:] for row in values])


def get_policy():
    policy = {}

    for r in range(SIZE):
        for c in range(SIZE):
            state = (r, c)

            if state == GOAL:
                policy[state] = "G"
                continue

            if state == WALL:
                policy[state] = "■"
                continue

            best_action = "↑"
            best_score = float("-inf")

            for arrow, (dr, dc) in ACTIONS.items():
                nr, nc = next_state(r, c, dr, dc)
                reward = 10 if (nr, nc) == GOAL else -1
                score = reward + GAMMA * values[nr][nc]

                if score > best_score:
                    best_score = score
                    best_action = arrow

            policy[state] = best_action

    return policy


def reset_simulation():
    global values, iteration, converged, history
    values = [[0.0] * SIZE for _ in range(SIZE)]
    iteration = 0
    converged = False
    history = []


HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Value Iteration Simulator</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
        body {
            margin: 0;
            padding: 25px;
            font-family: Arial, sans-serif;
            background: #f3f5fa;
            color: #202840;
        }
        .container {
            max-width: 1000px;
            margin: auto;
        }
        header {
            background: #242747;
            color: white;
            padding: 25px;
            border-radius: 14px;
            margin-bottom: 20px;
        }
        header p { color: #d7d9ee; line-height: 1.6; }
        .layout {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 18px;
        }
        .card {
            background: white;
            padding: 20px;
            border-radius: 14px;
            border: 1px solid #e1e5ef;
            margin-bottom: 18px;
        }
        h2 { font-size: 19px; }
        .grid {
            display: grid;
            grid-template-columns: repeat(4, minmax(0, 1fr));
            gap: 5px;
            margin: 18px 0;
        }
        .cell {
            aspect-ratio: 1;
            border-radius: 7px;
            display: flex;
            align-items: center;
            justify-content: center;
            flex-direction: column;
            background: #e4edff;
            font-weight: bold;
            font-size: 22px;
        }
        .cell small {
            font-size: 11px;
            font-weight: normal;
            margin-top: 4px;
        }
        .goal { background: #b8f2ce; }
        .wall { background: #444b5e; color: white; }
        .start { outline: 3px solid #8d7af0; outline-offset: -3px; }
        button {
            border: 0;
            padding: 11px 14px;
            border-radius: 8px;
            background: #6254d9;
            color: white;
            font-weight: bold;
            cursor: pointer;
            margin: 4px 3px 4px 0;
        }
        button.secondary { background: #e9e7ff; color: #4436a7; }
        button:disabled { opacity: .45; cursor: not-allowed; }
        .stat {
            display: inline-block;
            padding: 10px 14px;
            background: #f0efff;
            border-radius: 9px;
            margin: 4px;
        }
        .note { color: #68738a; font-size: 13px; line-height: 1.6; }
        .success { background: #e2f8eb; padding: 12px; border-radius: 8px; }
        code { background: #f0f2f8; padding: 3px 5px; border-radius: 4px; }
        @media (max-width: 700px) {
            .layout { grid-template-columns: 1fr; }
            body { padding: 12px; }
        }
    </style>
</head>
<body>
<div class="container">
    <header>
        <p>ARTIFICIAL INTELLIGENCE · PRACTICAL 10</p>
        <h1>Value Iteration Simulator</h1>
        <p>Observe how an agent calculates state values and derives a policy
        to reach the goal while avoiding an obstacle.</p>
    </header>

    <div class="card">
        <h2>Simulation controls</h2>
        <div class="stat">Iteration: <b>{{ iteration }}</b></div>
        <div class="stat">Discount factor: <b>{{ gamma }}</b></div>
        <div class="stat">Convergence: <b>{{ "Reached" if converged else "Not yet reached" }}</b></div>
        <br>
        <form method="post" action="/step" style="display:inline">
            <button {% if converged %}disabled{% endif %}>Next Iteration</button>
        </form>
        <form method="post" action="/run" style="display:inline">
            <button class="secondary">Run Until Converged</button>
        </form>
        <form method="post" action="/reset" style="display:inline">
            <button class="secondary">Reset</button>
        </form>
        {% if converged %}
            <p class="success">State values have converged within the chosen tolerance.</p>
        {% endif %}
    </div>

    <div class="layout">
        <section class="card">
            <h2>1. State-value grid</h2>
            <p class="note">Numbers estimate future reward. Values update after each iteration.</p>
            <div class="grid">
                {% for r in range(4) %}
                    {% for c in range(4) %}
                        {% if (r,c) == goal %}
                            <div class="cell goal">G<small>Goal +10</small></div>
                        {% elif (r,c) == wall %}
                            <div class="cell wall">■<small>Obstacle</small></div>
                        {% else %}
                            <div class="cell {% if (r,c) == (0,0) %}start{% endif %}">
                                {{ "%.2f"|format(values[r][c]) }}
                                <small>{% if (r,c) == (0,0) %}Start{% else %}State{% endif %}</small>
                            </div>
                        {% endif %}
                    {% endfor %}
                {% endfor %}
            </div>
        </section>

        <section class="card">
            <h2>2. Derived policy</h2>
            <p class="note">Arrows indicate the best action based on current values.</p>
            <div class="grid">
                {% for r in range(4) %}
                    {% for c in range(4) %}
                        {% if (r,c) == goal %}
                            <div class="cell goal">G<small>Goal</small></div>
                        {% elif (r,c) == wall %}
                            <div class="cell wall">■<small>Blocked</small></div>
                        {% else %}
                            <div class="cell {% if (r,c) == (0,0) %}start{% endif %}">
                                {{ policy[(r,c)] }}
                                <small>Action</small>
                            </div>
                        {% endif %}
                    {% endfor %}
                {% endfor %}
            </div>
            <p class="note">Start = top-left · Goal = bottom-right · Dark cell = obstacle.</p>
        </section>
    </div>

    <section class="card">
        <h2>3. Value Iteration rule</h2>
        <p>For every non-terminal state, the algorithm chooses the action
        with the highest estimated return:</p>
        <p><code>V(s) = max [ reward + γ × V(next state) ]</code></p>
        <p class="note">
            Reward: +10 when a move enters the goal, otherwise −1.
            γ = 0.9 discounts future rewards. Moves outside the grid or into
            the obstacle leave the agent in its current position.
            The process stops when the largest value change is below 0.01.
        </p>
    </section>
</div>
</body>
</html>
"""


@app.route("/")
def home():
    return render_template_string(
        HTML,
        values=values,
        policy=get_policy(),
        iteration=iteration,
        converged=converged,
        gamma=GAMMA,
        goal=GOAL,
        wall=WALL,
    )


@app.route("/step", methods=["POST"])
def step():
    if not converged:
        perform_iteration()
    return redirect(url_for("home"))


@app.route("/run", methods=["POST"])
def run_all():
    count = 0
    while not converged and count < 1000:
        perform_iteration()
        count += 1
    return redirect(url_for("home"))


@app.route("/reset", methods=["POST"])
def reset():
    reset_simulation()
    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)
