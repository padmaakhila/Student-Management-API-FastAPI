import streamlit as st
import requests


API = "http://127.0.0.1:8000"


st.title("Student Management")


option = st.sidebar.selectbox(
    "Select",
    ["Create", "View", "Update", "Delete"]
)


# ---------------- CREATE ----------------

if option == "Create":

    st.header("Create Student")

    id = st.number_input(
        "ID",
        min_value=1
    )

    name = st.text_input("Name")

    age = st.number_input(
        "Age",
        min_value=18,
        max_value=60
    )

    email = st.text_input("Email")

    course = st.text_input("Course")

    phone = st.text_input("Phone")


    st.subheader("Address")

    city = st.text_input("City")
    state = st.text_input("State")
    pincode = st.text_input("Pincode")


    st.subheader("Marks")

    python = st.number_input(
        "Python",
        min_value=0.0,
        max_value=100.0
    )

    sql = st.number_input(
        "SQL",
        min_value=0.0,
        max_value=100.0
    )

    maths = st.number_input(
        "Maths",
        min_value=0.0,
        max_value=100.0
    )


    if st.button("Create"):

        data = {

            "id": id,
            "name": name,
            "age": age,
            "email": email,
            "course": course,
            "phone": phone,

            "address": {
                "city": city,
                "state": state,
                "pincode": pincode
            },

            "marks": {
                "python": python,
                "sql": sql,
                "maths": maths
            }
        }


        try:

            response = requests.post(
                f"{API}/students",
                json=data
            )

            if response.status_code == 200:

                st.success("Student created!")

            else:

                st.error(response.text)

        except requests.exceptions.ConnectionError:

            st.error(
                "FastAPI is not running. "
                "Start uvicorn first."
            )


# ---------------- VIEW ----------------

elif option == "View":

    st.header("All Students")

    try:

        response = requests.get(
            f"{API}/students"
        )

        if response.status_code == 200:

            students = response.json()

            st.json(students)

    except requests.exceptions.ConnectionError:

        st.error("FastAPI is not running.")


# ---------------- UPDATE ----------------

elif option == "Update":

    st.header("Update Student")

    id = st.number_input(
        "Student ID",
        min_value=1
    )

    name = st.text_input("Name")
    age = st.number_input(
        "Age",
        min_value=18,
        max_value=60
    )

    email = st.text_input("Email")
    course = st.text_input("Course")
    phone = st.text_input("Phone")

    city = st.text_input("City")
    state = st.text_input("State")
    pincode = st.text_input("Pincode")

    python = st.number_input(
        "Python",
        min_value=0.0,
        max_value=100.0
    )

    sql = st.number_input(
        "SQL",
        min_value=0.0,
        max_value=100.0
    )

    maths = st.number_input(
        "Maths",
        min_value=0.0,
        max_value=100.0
    )


    if st.button("Update"):

        data = {

            "id": id,
            "name": name,
            "age": age,
            "email": email,
            "course": course,
            "phone": phone,

            "address": {
                "city": city,
                "state": state,
                "pincode": pincode
            },

            "marks": {
                "python": python,
                "sql": sql,
                "maths": maths
            }
        }


        try:

            response = requests.put(
                f"{API}/students/{id}",
                json=data
            )

            if response.status_code == 200:

                st.success("Student updated!")

            else:

                st.error(response.text)

        except requests.exceptions.ConnectionError:

            st.error("FastAPI is not running.")


# ---------------- DELETE ----------------

elif option == "Delete":

    st.header("Delete Student")

    id = st.number_input(
        "Student ID",
        min_value=1
    )


    if st.button("Delete"):

        try:

            response = requests.delete(
                f"{API}/students/{id}"
            )

            if response.status_code == 200:

                st.success("Student deleted!")

            else:

                st.error(response.text)

        except requests.exceptions.ConnectionError:

            st.error("FastAPI is not running.")