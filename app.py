
import streamlit as st
import streamlit.components.v1 as components
import html

# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title="Software Engineer Roadmap",
    page_icon="💻",
    layout="wide"
)

# ==========================================
# HEADER
# ==========================================

st.title("Computer Science Roadmap for Đỗ Trần Quý Hải")

st.subheader("2027–2028 | Computer Science in the AI Era")
st.divider()

# ==========================================
# ROADMAP DATA
# ==========================================

roadmap = [
    (
        "Month 1–3",
        "Programming Fundamentals",
        "Python, OOP, Logic, Error Handling, Git & GitHub",
        3
    ),
    (
        "Month 4–6",
        "Data Structures & Algorithms",
        "Arrays, Hash Maps, Trees, Graphs, Recursion, Big O, LeetCode",
        3
    ),
    (
        "Month 7–9",
        "Mathematics for Computer Science",
        "Discrete Mathematics, Linear Algebra, Calculus, Probability & Statistics",
        3
    ),
    (
        "Month 10–12",
        "Computer Systems & Theory",
        "Computer Architecture, Operating Systems, Linux, Networking, Theory of Computation",
        3
    ),
    (
        "Month 13–14",
        "Database & Software Development",
        "SQL, Backend, Frontend, REST API, Testing, System Design",
        2
    ),
    (
        "Month 15–17",
        "Artificial Intelligence & Machine Learning",
        "NumPy, Pandas, Machine Learning, Neural Networks, LLMs, AI-Assisted Coding",
        3
    ),
    (
        "Month 18–19",
        "Projects & Career Preparation",
        "Portfolio, GitHub, Cloud Deployment, LeetCode, Mock Interview",
        2
    )
]

# ==========================================
# GENERATE ROADMAP CARDS
# ==========================================

cards = ""

for index, (month, title, content, duration) in enumerate(roadmap):

    cards += f"""
    <label class="stage">
        <input
            type="checkbox"
            id="stage-{index}"
            data-months="{duration}"
        >

        <div class="stage-content">
            <span class="month">{html.escape(month)}</span>
            <h3>{html.escape(title)}</h3>
            <p>{html.escape(content)}</p>
        </div>
    </label>
    """

# ==========================================
# USER INTERFACE
# ==========================================

components.html(
    """
    <style>

        * {
            box-sizing: border-box;
        }

        body {
            font-family: Arial, sans-serif;
            background: transparent;
            color: #808080;
            margin: 0;
            padding: 5px;
        }

        .dashboard {
            border: 1px solid #88888844;
            border-radius: 14px;
            padding: 24px;
            margin-bottom: 24px;
        }

        .stats {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 15px;
            margin-bottom: 24px;
        }

        .stat {
            padding: 18px;
            border: 1px solid #88888844;
            border-radius: 10px;
        }

        .stat-name {
            font-size: 13px;
        }

        .stat-value {
            font-size: 30px;
            font-weight: bold;
            margin-top: 10px;
        }

        .progress-background {
            background: #88888833;
            height: 12px;
            border-radius: 20px;
            overflow: hidden;
        }

        #progress-bar {
            height: 100%;
            width: 0%;
            background: #22c55e;
            transition: width 0.4s ease;
            border-radius: 20px;
        }

        .stage {
            display: flex;
            align-items: center;
            gap: 20px;
            padding: 22px;
            margin-bottom: 12px;
            border: 1px solid #88888844;
            border-radius: 12px;
            cursor: pointer;
            transition: 0.2s;
        }

        .stage:hover {
            background: #8888880d;
        }

        .stage.completed {
            border-color: #22c55e;
            background: #22c55e0d;
        }

        .stage.completed h3 {
            color: #22c55e;
        }

        input[type="checkbox"] {
            width: 22px;
            height: 22px;
            flex-shrink: 0;
            accent-color: #22c55e;
            cursor: pointer;
        }

        .month {
            font-size: 12px;
            font-weight: bold;
            letter-spacing: 1px;
        }

        h3 {
            font-size: 18px;
            margin: 8px 0;
        }

        p {
            font-size: 14px;
            margin: 0;
            line-height: 1.6;
        }

        .save-status {
            font-size: 12px;
            margin-top: 14px;
        }

        @media (max-width: 600px) {
            .stats {
                grid-template-columns: 1fr;
            }

            .stage {
                padding: 15px;
            }
        }

    </style>

    <div class="dashboard">

        <h2>My Learning Progress</h2>

        <div class="stats">

            <div class="stat">
                <div class="stat-name">Overall Progress</div>
                <div class="stat-value" id="percentage">0%</div>
            </div>

            <div class="stat">
                <div class="stat-name">Completed Months</div>
                <div class="stat-value" id="months">0/19</div>
            </div>

            <div class="stat">
                <div class="stat-name">Completed Stages</div>
                <div class="stat-value" id="stages">0/7</div>
            </div>

        </div>

        <div class="progress-background">
            <div id="progress-bar"></div>
        </div>

        <div class="save-status" id="save-status">
            Loading saved progress...
        </div>

    </div>

    <h2>19-Month Software Engineer Roadmap</h2>

    """

    + cards +

    """

    <script>

        const boxes = document.querySelectorAll(
            'input[type="checkbox"]'
        );

        const storageKey = "hai-se-roadmap-2027-2028";
        const status = document.getElementById("save-status");

        let savedProgress = {};

        // LOAD SAVED PROGRESS

        try {
            savedProgress = JSON.parse(
                localStorage.getItem(storageKey) || "{}"
            ) || {};

            status.textContent = "Progress loaded";
        } catch (error) {
            status.textContent = "Unable to load saved progress";
        }

        // UPDATE PROGRESS

        function updateProgress() {

            let completedMonths = 0;
            let completedStages = 0;

            boxes.forEach(box => {

                if (box.checked) {
                    completedStages++;
                    completedMonths += Number(box.dataset.months);
                }

                box.closest(".stage").classList.toggle(
                    "completed",
                    box.checked
                );

            });

            const percentage = Math.round(
                completedMonths / 19 * 100
            );

            document.getElementById("percentage").textContent =
                percentage + "%";

            document.getElementById("months").textContent =
                completedMonths + "/19";

            document.getElementById("stages").textContent =
                completedStages + "/7";

            document.getElementById("progress-bar").style.width =
                percentage + "%";

        }

        // SAVE PROGRESS

        function saveProgress() {

            const progress = {};

            boxes.forEach(box => {
                progress[box.id] = box.checked;
            });

            try {
                localStorage.setItem(
                    storageKey,
                    JSON.stringify(progress)
                );

                status.textContent = "✓ Progress automatically saved";

            } catch (error) {
                status.textContent = "Unable to save progress";
            }

        }

        // CHECKBOX EVENTS

        boxes.forEach(box => {

            box.checked = savedProgress[box.id] === true;

            box.addEventListener("change", () => {
                saveProgress();
                updateProgress();
            });

        });

        updateProgress();

    </script>

    """,

    height=1350,
    scrolling=True
)

# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "Built by Đỗ Trần Quý Hải | Road to Software Engineering 2028"
)
