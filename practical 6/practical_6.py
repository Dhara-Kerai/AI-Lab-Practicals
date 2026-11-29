
from flask import Flask, render_template_string, request

app = Flask(__name__)

# ---------------- CSP DATA ----------------

REGIONS = ["A", "B", "C", "D", "E"]

NEIGHBOURS = {
    "A": ["B", "C"],
    "B": ["A", "C", "D"],
    "C": ["A", "B", "D", "E"],
    "D": ["B", "C", "E"],
    "E": ["C", "D"],
}

COLOURS = ["Red", "Green", "Blue"]

COLOUR_CODES = {
    "Red": "#ef6461",
    "Green": "#48a878",
    "Blue": "#5386e4",
}


# ---------------- MAP COLOURING ----------------

def colour_ok(region, colour, assign):
    for other in NEIGHBOURS[region]:
        if assign.get(other) == colour:
            return False
    return True


def colour_map():
    assign = {}

    def backtrack():
        if len(assign) == len(REGIONS):
            return True

        region = next(r for r in REGIONS if r not in assign)

        for colour in COLOURS:
            if colour_ok(region, colour, assign):
                assign[region] = colour

                if backtrack():
                    return True

                del assign[region]

        return False

    solved = backtrack()
    return solved, assign


# ---------------- 8-QUEENS ----------------

def queens_ok(cols, row, col):
    for r, c in enumerate(cols):
        if c == col or abs(c - col) == abs(r - row):
            return False
    return True


def nqueens(n=8):
    cols = []

    def backtrack(row):
        if row == n:
            return True

        for col in range(n):
            if queens_ok(cols, row, col):
                cols.append(col)

                if backtrack(row + 1):
                    return True

                cols.pop()

        return False

    backtrack(0)
    return cols


# ---------------- PAGE ----------------

PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>CSP Lab | Practical 06</title>

<style>
:root {
    --ink: #20283a;
    --muted: #70798c;
    --paper: #f5f7fb;
    --line: #e4e8f0;
    --purple: #6c59d9;
    --purple-light: #eeeaff;
    --green: #20855b;
}

* { box-sizing: border-box; }

body {
    margin: 0;
    font-family: "Segoe UI", Arial, sans-serif;
    background: var(--paper);
    color: var(--ink);
}

header {
    background: #ffffff;
    border-bottom: 1px solid var(--line);
    padding: 19px 6%;
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 12px;
}

.brand {
    font-size: 19px;
    font-weight: 750;
    letter-spacing: -0.5px;
}

.brand span { color: var(--purple); }

.lab-tag {
    background: var(--purple-light);
    color: var(--purple);
    padding: 8px 12px;
    border-radius: 9px;
    font-size: 12px;
    font-weight: 700;
}

main {
    max-width: 1120px;
    margin: 36px auto;
    padding: 0 22px;
}

.hero {
    background: #29283f;
    color: white;
    border-radius: 20px;
    padding: 32px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 24px;
    overflow: hidden;
}

.eyebrow {
    color: #c9c0ff;
    text-transform: uppercase;
    letter-spacing: 2px;
    font-size: 11px;
    font-weight: 800;
}

h1 {
    font-size: clamp(27px, 4vw, 39px);
    line-height: 1.15;
    margin: 12px 0;
}

.hero p {
    color: #d4d4e2;
    line-height: 1.7;
    max-width: 600px;
    margin-bottom: 0;
}

.hero-mark {
    font-size: 65px;
    color: #c9c0ff;
    font-weight: 800;
    opacity: 0.9;
}

.section-heading {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin: 30px 0 15px;
    gap: 12px;
}

.section-heading h2 {
    margin: 0;
    font-size: 21px;
}

.section-heading p {
    color: var(--muted);
    margin: 6px 0 0;
    font-size: 13px;
}

.cards {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 20px;
}

.panel {
    background: white;
    border: 1px solid var(--line);
    border-radius: 17px;
    padding: 22px;
    min-width: 0;
}

.panel-top {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
}

.panel h3 { margin: 0; font-size: 18px; }

.number {
    font-size: 12px;
    font-weight: 750;
    color: var(--purple);
    background: var(--purple-light);
    border-radius: 8px;
    padding: 7px 10px;
}

.description {
    color: var(--muted);
    font-size: 13px;
    line-height: 1.6;
    min-height: 42px;
}

.map-wrap {
    background: #f8f9fd;
    border: 1px solid var(--line);
    border-radius: 13px;
    padding: 8px;
}

.map-svg {
    width: 100%;
    height: auto;
    display: block;
}

.edge {
    stroke: #a9afc0;
    stroke-width: 3;
    stroke-linecap: round;
}

.region {
    stroke: white;
    stroke-width: 4;
}

.region-label {
    font-size: 17px;
    font-weight: 800;
    text-anchor: middle;
    dominant-baseline: central;
    fill: white;
}

.legend {
    display: flex;
    flex-wrap: wrap;
    gap: 12px;
    margin: 15px 0;
}

.legend-item {
    display: flex;
    align-items: center;
    gap: 6px;
    font-size: 12px;
    color: var(--muted);
}

.dot {
    height: 10px;
    width: 10px;
    border-radius: 3px;
}

button {
    width: 100%;
    border: 0;
    border-radius: 10px;
    padding: 12px 15px;
    color: white;
    background: var(--purple);
    font-size: 14px;
    font-weight: 700;
    cursor: pointer;
    margin-top: 10px;
}

button:hover { background: #5543bf; }

.chessboard {
    display: grid;
    grid-template-columns: repeat(8, minmax(0, 1fr));
    border: 5px solid #dce0ec;
    border-radius: 7px;
    overflow: hidden;
    aspect-ratio: 1;
}

.square {
    aspect-ratio: 1;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: clamp(17px, 3.2vw, 31px);
}

.light { background: #f0eee7; }
.dark { background: #929bb0; }

.queen {
    color: #5c46c9;
    text-shadow: 0 1px 1px white;
    line-height: 1;
}

.chess-legend {
    display: flex;
    justify-content: space-between;
    color: var(--muted);
    font-size: 12px;
    margin-top: 10px;
}

.result {
    margin-top: 16px;
    padding: 14px;
    border-radius: 11px;
    background: #edf8f1;
    color: #216c4c;
    font-size: 13px;
    line-height: 1.6;
}

.result strong { display: block; margin-bottom: 4px; }

.result.neutral {
    background: #f3f4f8;
    color: #555e70;
}

.details {
    margin-top: 20px;
    background: white;
    border: 1px solid var(--line);
    border-radius: 17px;
    padding: 22px;
}

.details h3 { margin-top: 0; }

.steps {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 13px;
}

.step {
    background: #f7f7fc;
    border-radius: 12px;
    padding: 15px;
}

.step b { font-size: 13px; }
.step p {
    color: var(--muted);
    font-size: 12px;
    line-height: 1.6;
    margin-bottom: 0;
}

footer {
    text-align: center;
    padding: 28px 15px;
    color: var(--muted);
    font-size: 12px;
}

@media (max-width: 760px) {
    .cards { grid-template-columns: 1fr; }
    .hero-mark { display: none; }
    .hero { padding: 25px; }
    .steps { grid-template-columns: 1fr; }
}
</style>
</head>

<body>
<header>
    <div class="brand">CSP<span>.</span> LAB</div>
    <div class="lab-tag">PRACTICAL 06</div>
</header>

<main>
    <section class="hero">
        <div>
            <div class="eyebrow">Artificial Intelligence · Lab Work</div>
            <h1>Constraint Satisfaction<br>Problems</h1>
            <p>
                Explore how backtracking solves two classic AI problems:
                map colouring and the Eight Queens puzzle. Each solution
                must satisfy a set of constraints.
            </p>
        </div>
        <div class="hero-mark">CSP</div>
    </section>

    <div class="section-heading">
        <div>
            <h2>Problem workspace</h2>
            <p>Choose a problem and generate a valid solution.</p>
        </div>
    </div>

    <div class="cards">
        <!-- MAP COLOURING -->
        <section class="panel">
            <div class="panel-top">
                <h3>01 / Map Colouring</h3>
                <span class="number">5 REGIONS</span>
            </div>
            <p class="description">
                Connected regions cannot share the same colour.
                The solver tries colours and backtracks when needed.
            </p>

            <div class="map-wrap">
                <svg class="map-svg" viewBox="0 0 340 250"
                     role="img" aria-label="Five connected map regions">
                    <line class="edge" x1="78" y1="58" x2="170" y2="45"/>
                    <line class="edge" x1="78" y1="58" x2="112" y2="137"/>
                    <line class="edge" x1="170" y1="45" x2="112" y2="137"/>
                    <line class="edge" x1="170" y1="45" x2="245" y2="112"/>
                    <line class="edge" x1="112" y1="137" x2="245" y2="112"/>
                    <line class="edge" x1="112" y1="137" x2="205" y2="205"/>
                    <line class="edge" x1="245" y1="112" x2="205" y2="205"/>

                    <circle class="region" cx="78" cy="58" r="27"
                        fill="{{ colours.get('A', '#d7dbe5') }}"/>
                    <circle class="region" cx="170" cy="45" r="27"
                        fill="{{ colours.get('B', '#d7dbe5') }}"/>
                    <circle class="region" cx="112" cy="137" r="27"
                        fill="{{ colours.get('C', '#d7dbe5') }}"/>
                    <circle class="region" cx="245" cy="112" r="27"
                        fill="{{ colours.get('D', '#d7dbe5') }}"/>
                    <circle class="region" cx="205" cy="205" r="27"
                        fill="{{ colours.get('E', '#d7dbe5') }}"/>

                    <text class="region-label" x="78" y="58">A</text>
                    <text class="region-label" x="170" y="45">B</text>
                    <text class="region-label" x="112" y="137">C</text>
                    <text class="region-label" x="245" y="112">D</text>
                    <text class="region-label" x="205" y="205">E</text>
                </svg>
            </div>

            <div class="legend">
                {% for colour, code in colour_codes.items() %}
                <div class="legend-item">
                    <span class="dot" style="background: {{ code }}"></span>
                    {{ colour }}
                </div>
                {% endfor %}
            </div>

            {% if map_solved %}
            <div class="result">
                <strong>✓ Valid colouring found</strong>
                {% for region, colour in assignment.items() %}
                    {{ region }} → {{ colour }}{% if not loop.last %} · {% endif %}
                {% endfor %}
            </div>
            {% else %}
            <div class="result neutral">
                Run the solver to assign colours to all five regions.
            </div>
            {% endif %}

            <form method="POST">
                <button type="submit" name="problem" value="map">
                    Solve Map Colouring →
                </button>
            </form>
        </section>

        <!-- EIGHT QUEENS -->
        <section class="panel">
            <div class="panel-top">
                <h3>02 / Eight Queens</h3>
                <span class="number">8 × 8 BOARD</span>
            </div>
            <p class="description">
                Place one queen in each row so that no two queens
                share a column or a diagonal.
            </p>

            <div class="chessboard">
                {% for r in range(8) %}
                    {% for c in range(8) %}
                        <div class="square
                            {% if (r + c) % 2 == 0 %}light{% else %}dark{% endif %}">
                            {% if queen_solution and queen_solution[r] == c %}
                                <span class="queen">♛</span>
                            {% endif %}
                        </div>
                    {% endfor %}
                {% endfor %}
            </div>

            <div class="chess-legend">
                <span>♛ Queen</span>
                <span>One queen per row</span>
            </div>

            {% if queen_solution %}
            <div class="result">
                <strong>✓ Valid arrangement found</strong>
                {% for col in queen_solution %}
                    R{{ loop.index }} → C{{ col + 1 }}{% if not loop.last %} · {% endif %}
                {% endfor %}
            </div>
            {% else %}
            <div class="result neutral">
                Run the solver to find a valid queen arrangement.
            </div>
            {% endif %}

            <form method="POST">
                <button type="submit" name="problem" value="queens">
                    Solve Eight Queens →
                </button>
            </form>
        </section>
    </div>

    <section class="details">
        <h3>How the solver works</h3>
        <div class="steps">
            <div class="step">
                <b>01 — Assign</b>
                <p>Select an unassigned region or the next chessboard row,
                   then try a possible value.</p>
            </div>
            <div class="step">
                <b>02 — Check constraints</b>
                <p>Reject a colour conflict, shared queen column,
                   or shared diagonal.</p>
            </div>
            <div class="step">
                <b>03 — Backtrack</b>
                <p>If no valid choice remains, undo the previous assignment
                   and try another option.</p>
            </div>
        </div>
    </section>
</main>

<footer>
    AI Laboratory · Practical 06 · Constraint Satisfaction and Backtracking
</footer>
</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def home():
    assignment = {}
    map_solved = False
    queen_solution = []

    if request.method == "POST":
        problem = request.form.get("problem")

        if problem == "map":
            map_solved, assignment = colour_map()

        elif problem == "queens":
            queen_solution = nqueens(8)

    colours = {
        region: COLOUR_CODES[colour]
        for region, colour in assignment.items()
    }

    return render_template_string(
        PAGE,
        assignment=assignment,
        map_solved=map_solved,
        queen_solution=queen_solution,
        colours=colours,
        colour_codes=COLOUR_CODES,
    )


if __name__ == "__main__":
    app.run(debug=True)
