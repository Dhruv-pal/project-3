import streamlit as st
from recommendation_engine import recommend, trending_roles

st.set_page_config(page_title="Tech Stack Recommender", page_icon="🧭", layout="wide")
st.title("🧭 AI-Based Tech Stack Recommender")
st.caption("A content-based recommendation demo using TF-IDF and cosine similarity")

st.markdown("""
Enter at least **three skills or interests**. The engine compares your profile with
technology skills associated with different career roles and returns the three closest matches.
""")

examples = ["Python", "SQL", "Machine Learning", "Cloud", "Java", "Linux",
            "Networking", "Docker", "AWS", "HTML", "JavaScript", "Cybersecurity",
            "Data Analysis", "Statistics", "React", "Generative AI", "Power BI"]

with st.sidebar:
    st.header("About this project")
    st.write("**Method:** Content-Based Filtering")
    st.write("**Features:** TF-IDF")
    st.write("**Similarity:** Cosine Similarity")
    st.write("**Output:** Top 3 career roles")
    st.divider()
    st.write("Dataset: `data/raw_skills.csv`")

selected = st.multiselect("Choose skills/interests (you can also type your own):", examples)
custom = st.text_input("Add other skills (comma-separated)", placeholder="e.g. TensorFlow, PostgreSQL, Git")
skills = selected + [x.strip() for x in custom.split(",") if x.strip()]

if st.button("Find my best career matches", type="primary"):
    try:
        results = recommend(skills, top_n=3)
        st.subheader("Your Top 3 Recommendations")
        for idx, item in enumerate(results, start=1):
            with st.container(border=True):
                left, right = st.columns([3, 1])
                left.markdown(f"### {idx}. {item['job_role']}")
                left.write(item["description"])
                left.caption("Relevant skills: " + ", ".join(item["skills"]))
                right.metric("Similarity match", f"{item['match_percent']}%")
        st.info("Match percentage is a cosine-similarity score for this dataset, not a guarantee of job suitability.")
    except ValueError as exc:
        st.error(str(exc))
        st.caption("Select or enter at least three distinct skills/interests.")

st.divider()
with st.expander("New user? Explore starter career paths"):
    st.write("When a new user has not supplied a profile, the system can show a clearly labelled starter list.")
    for item in trending_roles(3):
        st.markdown(f"**{item['job_role']}** — {item['description']}")
