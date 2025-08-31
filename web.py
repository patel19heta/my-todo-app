import streamlit as st
import functions

todos = functions.get_todos()


def add_todo():
    todo = st.session_state["new_todo"] + "\n"
    todos.append(todo)
    functions.write_todos(todos)


st.title("My to-do app")
st.write("This app will help you to increase your productivity")

for index, todo in enumerate(todos):
    # give each checkbox a unique key
    checked = st.checkbox(todo, key=f"todo_{index}")
    if checked:
        todos.pop(index)
        functions.write_todos(todos)
        st.rerun()  # refresh UI after deletion

st.text_input(
    label=" ",
    placeholder="Enter a Todo here:) ",
    on_change=add_todo,
    key='new_todo'
)

