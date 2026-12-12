import streamlit as st

st.set_page_config(
    page_title="Software Engineer Roadmap",
    layout="wide"
)

st.title("Software Engineer Roadmap for ĐHẢi")
st.subheader("19 Months follow AI roadmap to become professional software engineer:]")
st.success("Website is running successfully!")

roadmap = {
    1: "Python Fundamentals",
    2: "Loops and Data Structures",
    3: "Functions and Python Projects",
    4: "Object-Oriented Programming",
    5: "Data Structures and Algorithms",
    6: "Git, GitHub and SQL",
    7: "HTML, CSS and JavaScript",
    8: "TypeScript",
    9: "React Development",
    10: "Backend Development",
    11: "REST APIs and PostgreSQL",
    12: "Full-stack Development",
    13: "Docker and Linux",
    14: "Cloud Computing and CI/CD",
    15: "Testing and Cybersecurity",
    16: "LLMs and AI Integration",
    17: "RAG and AI Agents",
    18: "System Design",
    19: "Interview and Career Preparation"
}

st.divider()

st.header("My 19 Months Roadmap")

completed = 0

for month, topic in roadmap.items():
    if st.checkbox(f"Month {month:02d} — {topic}"):
        completed += 1

st.divider()

st.subheader("My Learning Progress")
st.progress(completed / 19)
st.write(f"Completed: {completed}/19 months")