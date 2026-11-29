# practical 9

from flask import Flask, render_template_string, request

app = Flask(__name__)

INITIAL_STATE = {
    "A_on_table", "B_on_table", "C_on_B",
    "clear_A", "clear_C", "hand_empty"
}

GOAL_STATE = {"A_on_B", "B_on_C"}

ACTIONS = [
    {
        "name": "UNSTACK_C_FROM_B",
        "pre": {"C_on_B", "clear_C", "hand_empty"},
        "add": {"holding_C", "clear_B"},
        "delete": {"C_on_B", "clear_C", "hand_empty"}
    },
    {
        "name": "PUTDOWN_C",
        "pre": {"holding_C"},
        "add": {"C_on_table", "clear_C", "hand_empty"},
        "delete": {"holding_C"}
    },
    {
        "name": "PICKUP_B",
        "pre": {"B_on_table", "clear_B", "hand_empty"},
        "add": {"holding_B"},
        "delete": {"B_on_table", "clear_B", "hand_empty"}
    },
    {
        "name": "STACK_B_ON_C",
        "pre": {"holding_B", "clear_C"},
        "add": {"B_on_C", "clear_B", "hand_empty"},
        "delete": {"holding_B", "clear_C"}
    },
    {
        "name": "PICKUP_A",
        "pre": {"A_on_table", "clear_A", "hand_empty"},
        "add": {"holding_A"},
        "delete": {"A_on_table", "clear_A", "hand_empty"}
    },
    {
        "name": "STACK_A_ON_B",
        "pre": {"holding_A", "clear_B"},
        "add": {"A_on_B", "clear_A", "hand_empty"},
        "delete": {"holding_A", "clear_B"}
    }
]

# This plan is checked against the STRIPS action definitions.
PLAN = [
    "UNSTACK_C_FROM_B",
    "PUTDOWN_C",
    "PICKUP_B",
    "STACK_B_ON_C",
    "PICKUP_A",
    "STACK_A_ON_B"
]


def get_stacks(state):
    """Convert logical predicates into stacks for visualization."""
    blocks = ["A", "B", "C"]
    child_on = {}

    for fact in state:
        if "_on_" in fact and fact.endswith(("A", "B", "C")):
            child, parent = fact.split("_on_")
            if child in blocks and parent in blocks:
                child_on[parent] = child

    stacks = []

    for block in blocks:
        if f"{block}_on_table" in state:
            stack = [block]
            current = block

            while current in child_on:
                current = child_on[current]
                stack.append(current)

            stacks.append(stack)

    holding = next(
        (b for b in blocks if f"holding_{b}" in state),
        None
    )

    return stacks, holding


def execute_plan():
    state = INITIAL_STATE.copy()
    snapshots = [{
        "number": 0,
        "name": "Initial State",
        "description": "Starting arrangement of the blocks.",
        "facts": sorted(state),
        "stacks": get_stacks(state)[0],
        "holding": get_stacks(state)[1]
    }]

    action_map = {a["name"]: a for a in ACTIONS}

    for number, name in enumerate(PLAN, start=1):
        action = action_map[name]

        if not action["pre"].issubset(state):
            return snapshots, False, (
                f"Planning failed at {name}: "
                "its preconditions are not satisfied."
            )

        state.difference_update(action["delete"])
        state.update(action["add"])

        stacks, holding = get_stacks(state)

        snapshots.append({
            "number": number,
            "name": name,
            "description": (
                "Action executed after verifying all preconditions."
            ),
            "preconditions": sorted(action["pre"]),
            "added": sorted(action["add"]),
            "deleted": sorted(action["delete"]),
            "facts": sorted(state),
            "stacks": stacks,
            "holding": holding
        })

    achieved = GOAL_STATE.issubset(state)

    return snapshots, achieved, (
        "All goal conditions are satisfied."
        if achieved else "The goal state was not reached."
    )


HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>BlockPlan AI</title>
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
main { max-width: 1100px; margin: 30px auto; padding: 0 20px; }
.panel {
    background: white;
    border: 1px solid #e1e8f0;
    border-radius: 14px;
    padding: 24px;
    margin-bottom: 20px;
    box-shadow: 0 5px 18px rgba(30,50,80,.04);
}
h2 { margin-top: 0; }
button {
    border: 0;
    background: #177a62;
    color: white;
    border-radius: 8px;
    padding: 13px 20px;
    font-size: 15px;
    font-weight: bold;
    cursor: pointer;
}
button:hover { background: #105e4b; }
.goal {
    padding: 15px;
    background: #e8f7f0;
    border-left: 4px solid #177a62;
    border-radius: 8px;
}
.states {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
    gap: 16px;
}
.state-card {
    border: 1px solid #e1e8f0;
    border-radius: 12px;
    padding: 18px;
    background: #fff;
}
.state-card h3 { font-size: 15px; overflow-wrap: anywhere; }
.step { color: #177a62; font-size: 12px; font-weight: bold; }
.table-area {
    min-height: 140px;
    display: flex;
    justify-content: center;
    align-items: end;
    gap: 25px;
    padding: 16px 0 0;
    border-bottom: 6px solid #aab8c9;
    margin-bottom: 15px;
}
.stack {
    display: flex;
    flex-direction: column-reverse;
    align-items: center;
    min-width: 65px;
}
.block {
    width: 65px;
    height: 36px;
    display: grid;
    place-items: center;
    border: 2px solid rgba(0,0,0,.08);
    border-radius: 5px 5px 2px 2px;
    color: #172b4d;
    font-weight: bold;
}
.block-A { background: #f4c66a; }
.block-B { background: #8dc6ee; }
.block-C { background: #b5a5f2; }
.empty { color: #94a3b8; font-size: 13px; }
.facts { color: #526176; font-size: 12px; line-height: 1.8; overflow-wrap: anywhere; }
.tag {
    display: inline-block;
    background: #eef2f7;
    border-radius: 5px;
    padding: 4px 7px;
    margin: 3px;
    font-size: 12px;
}
footer { text-align: center; color: #64748b; padding: 24px; }
@media(max-width:600px) {
    header { padding: 24px 20px; }
    main { padding: 0 12px; }
    .panel { padding: 17px; }
}
</style>
</head>
<body>
<header>
    <h1>▦ BlockPlan AI</h1>
    <p>STRIPS and Goal-Stack Planning Simulator</p>
</header>
<main>
    <section class="panel">
        <h2>Planning Problem</h2>
        <p>Move the blocks to achieve the required arrangement using
        valid STRIPS actions.</p>
        <div class="goal">
            <strong>Goal:</strong> A must be on B, and B must be on C.
        </div>
        <br>
        <form method="POST">
            <button type="submit">Run Planning Algorithm</button>
        </form>
    </section>

    {% if snapshots %}
    <section class="panel">
        <h2>Planning Result</h2>
        <div class="goal">
            <strong>{{ "Goal achieved" if success else "Planning failed" }}</strong>
            <p>{{ message }}</p>
            <p>Actions executed: {{ snapshots|length - 1 }}</p>
        </div>
    </section>

    <section class="panel">
        <h2>State-by-State Visualization</h2>
        <div class="states">
        {% for s in snapshots %}
            <article class="state-card">
                <div class="step">STEP {{ s.number }}</div>
                <h3>{{ s.name }}</h3>
                <div class="table-area">
                    {% for stack in s.stacks %}
                    <div class="stack">
                        {% for block in stack %}
                        <div class="block block-{{ block }}">{{ block }}</div>
                        {% endfor %}
                    </div>
                    {% endfor %}
                    {% if not s.stacks %}
                    <span class="empty">No blocks on table</span>
                    {% endif %}
                </div>
                {% if s.holding %}
                <p>Holding: <strong>{{ s.holding }}</strong></p>
                {% else %}
                <p class="facts">Hand: empty</p>
                {% endif %}
                {% if s.preconditions is defined %}
                <strong>Preconditions</strong><br>
                {% for fact in s.preconditions %}
                <span class="tag">{{ fact }}</span>
                {% endfor %}
                <br><strong>Added facts</strong><br>
                {% for fact in s.added %}
                <span class="tag">{{ fact }}</span>
                {% endfor %}
                <br><strong>Deleted facts</strong><br>
                {% for fact in s.deleted %}
                <span class="tag">{{ fact }}</span>
                {% endfor %}
                {% endif %}
                <details>
                    <summary>View logical state</summary>
                    <div class="facts">
                    {% for fact in s.facts %}
                    {{ fact }}<br>
                    {% endfor %}
                    </div>
                </details>
            </article>
        {% endfor %}
        </div>
    </section>
    {% endif %}
    <section class="panel">
        <h2>How STRIPS Works</h2>
        <p><strong>Preconditions:</strong> Conditions that must hold
        before an action can execute.</p>
        <p><strong>Add effects:</strong> Facts made true by an action.</p>
        <p><strong>Delete effects:</strong> Facts made false by an action.</p>
        <p><strong>Goal test:</strong> Checks whether both required
        goal predicates exist in the final state.</p>
    </section>
    <section class="panel">
        <h2>Ethics and Limitations</h2>
        <p>This simulator is educational. Its plan is predefined and
        validated against the STRIPS operators; it does not search all
        possible plans or implement a general-purpose goal-stack planner.</p>
        <p>Planning outcomes depend on the correctness of the state
        representation, action definitions and goal specification.</p>
    </section>
</main>
<footer>BlockPlan AI | Artificial Intelligence Practical 9</footer>
</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def home():
    snapshots = []
    success = False
    message = ""

    if request.method == "POST":
        snapshots, success, message = execute_plan()

    return render_template_string(
        HTML,
        snapshots=snapshots,
        success=success,
        message=message
    )


if __name__ == "__main__":
    app.run(debug=True)
