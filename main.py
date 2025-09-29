# String showcase
from pyscript import when, display, document

@when("click", "#submit-btn")
def show_message(event):
    name = document.querySelector("#name").value
    age = document.querySelector("#age").value
    school = document.querySelector("#school").value

    # clear previous output
    document.querySelector("#output").innerText = ""

    # intro and notes with emojis
    intro = "👤 Student Profile"
    notes = "✏️ Notes:"

    # escape characters (\t, \", \\)
    message = f"""{intro}
    Name   : {name} 
    Age    : {age}
    School : {school}

    {notes}
    Hi, \"{name}\"!\tYou are currently {age} years old and studying at {school}.
    Keep up the great work! \\ Best wishes!
    
    This information was gathered through input fields and displayed using
    a multiline string in Python via PyScript.
    """

    display(message, target="output")
