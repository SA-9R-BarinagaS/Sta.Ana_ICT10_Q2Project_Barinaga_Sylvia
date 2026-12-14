
from pyscript import document

owner = {
    "name": "",
    "description": "",
    "details": "",
    "about_me": "",
    "background": "",
    "interests": "",
    "fun_facts": "",
    "message": ""
}


def display_owner():
    document.getElementById("owner_name").innerHTML = owner["name"]
    document.getElementById("owner_description").innerHTML = owner["description"]
    document.getElementById("owner_details").innerHTML = owner["details"]

    document.getElementById("about_me").innerHTML = owner["about_me"]
    document.getElementById("background").innerHTML = owner["background"]
    document.getElementById("interests").innerHTML = owner["interests"]
    document.getElementById("fun_facts").innerHTML = owner["fun_facts"]
    document.getElementById("message").innerHTML = owner["message"]


def update_owner(section, new_information):
    if section in owner:
        owner[section] = new_information
        display_owner()


def clear_owner_information():
    for section in owner:
        owner[section] = ""

    display_owner()


display_owner()
