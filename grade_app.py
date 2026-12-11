
import streamlit as st
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="Student Grade Manager",
    page_icon="🎓",
    layout="wide"
)

# Initialize session state
if "students" not in st.session_state:
    st.session_state.students = []


# Grade calculation
def get_grade(mark):
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "E"


# Application heading
st.title("🎓 Student Grade Manager")
st.write("Add students and manage their academic performance.")

st.divider()

# Two-column layout
col1, col2 = st.columns([1, 2])

# Add student section
with col1:
    st.subheader("➕ Add Student")

    with st.form("student_form"):
        name = st.text_input("Student Name")

        mark = st.number_input(
            "Student Mark",
            min_value=0.0,
            max_value=100.0,
            step=1.0
        )

        submitted = st.form_submit_button("Add Student")

        if submitted:
            name = name.strip()

            if not name:
                st.error("Please enter student name.")

            else:
                st.session_state.students.append({
                    "name": name,
                    "mark": mark,
                    "grade": get_grade(mark)
                })

                st.success(f"{name} added successfully!")

# Results section
with col2:
    st.subheader("📊 Student Results")

    if st.session_state.students:

        df = pd.DataFrame(st.session_state.students)

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        marks = [s["mark"] for s in st.session_state.students]

        st.write("### Performance Summary")

        c1, c2, c3, c4 = st.columns(4)

        c1.metric("Students", len(marks))
        c2.metric("Average", f"{sum(marks)/len(marks):.1f}")
        c3.metric("Highest", max(marks))
        c4.metric("Lowest", min(marks))

    else:
        st.info("No students added yet.")

st.divider()

# Clear records
if st.session_state.students:
    if st.button("🗑️ Clear All Students"):
        st.session_state.students = []
        st.rerun()

st.caption("Built with Python and Streamlit ❤️")
