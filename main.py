# Account Creation
from pyscript import display, document

def signup(e):
    document.getElementById('output').innerHTML = " "

    uname = document.getElementById('un').value
    pword = document.getElementById('pw').value

# USERNAME REQS
    if not reqmts(uname, 7):
        display(f'Your username is too short. Must contain at least 7 or more character/s to proceed. Try again.', target ='output')

# PASSWORD REQS
    elif not reqmts(pword, 10):
        display(f'Your password is too short. Add at least 3 or more character/s to proceed. Try again.', target ='output')

    elif not any(char.isalpha() for char in pword):
        display(f'Your password must contain at least one letter to proceed. Try again.', target ='output')

    elif not any(char.isdigit() for char in pword):
        display(f'Your password must contain at least one number to proceed. Try again.', target ='output')
        
    else:
        display(f'Account created. Congratulations!', target='output')