import json
import random

#load data function
def load_data():
    with open("data.json","r") as f:
        return json.load(f)
    
#save_data function
def save_data(data):
    with open("data.json" , "w") as f:
        json.dump(data , f, indent = 2)
    
#choosing the subject Menu
from simple_term_menu import TerminalMenu
def choose_subject():
    data = load_data()
    subjects = list(data.keys())
    subjects.append("Exit")
    terminal_menu = TerminalMenu(subjects, title="Choose a subject")
    menu_entry_index = terminal_menu.show()
    if subjects[menu_entry_index] == "Exit":
        exit()
    return subjects[menu_entry_index]

#defining the subject menu
from simple_term_menu import TerminalMenu
def subject_menu(subject):
    options = [
        "Add Mistake",
        "View Mistake Summary",
        "Add Concept",
        "Practice Concepts",
        "Add imp_points",
        "Read notes",
        "Back"
    ]
    while True:
        menu = TerminalMenu(options, title=f"{subject} Menu")
        choice = menu.show()
        if choice == 0:
            add_mistake(subject)
        elif choice == 1:
            mistake_summary(subject)
        elif choice == 2:
            add_concept(subject)
        elif choice == 3:
            concept_practice(subject)
        elif choice == 4:
            add_notes(subject)
        elif choice == 5:
            read_notes(subject)
        elif choice == 6:
            break

def main():
    while True:
        subject = choose_subject()
        subject_menu(subject)

# function to add attempt
def add_mistake(subject):
    data = load_data()
    topic = input("Enter topic: ")
    mistake = input("Enter mistake: ")
    notes = input("Enter notes: ")

    attempt = {
        "Topic": topic,
        "mistake": mistake,
        "notes": notes
    }
    data[subject]["attempts"].append(attempt)
    save_data(data)

#Mistake Summary
def mistake_summary(subject):   
    data = load_data()
    counts = {}
    for attempt in data[subject]["attempts"]:
        m = attempt["mistake"]
        counts[m] = counts.get(m,0)+1
    print("\nMistake Summary:")
    for mistake , count in counts.items():
        print(f'{mistake} : {count}')

#function to add concept
def add_concept(subject):
    data = load_data()
    concept = {
        "name":input("Concept name : "),
        "definition":input("Definition : "),
        "example":input("Example : "),
        "counterexample":input("Counterexample : ")
    }
    data[subject]["concepts"].append(concept)
    save_data(data)
#concept practice quiz
def concept_practice(subject):
    data = load_data()
    concepts = data[subject]["concepts"]
    if not concepts:
        print("No concepts available. Please add concepts first.")
        return
    concept = random.choice(concepts)

    answer = input(f"What is the definition of {concept['name']}? : ")
    print("Correct definition: ", concept["definition"])
    print("Example: ", concept["example"])
    print("Counterexample:", concept["counterexample"])

#add imortant points
def add_notes(subject):
    data = load_data()
    topic = input("Enter the topic name: ")
    print("Write the important points (press Enter on empty line to finish):")
    lines = []
    while True:
        line = input()
        if line == "":
            break
        lines.append(line)
    new_points = "\n".join(lines)
    # check if topic already exists
    topic_found = False
    for note in data[subject]["notes"]:
        if note["topic"].lower() == topic.lower():
            note["imp_points"] += "\n" + new_points
            topic_found = True
            break
    # if topic does not exist, create new entry
    if not topic_found:
        notes_data = {
            "topic": topic,
            "imp_points": new_points
        }
        data[subject]["notes"].append(notes_data)
    save_data(data)
    print("Notes updated.")

#read notes of a specific topic
def read_notes(subject):
    data = load_data() 
    topic = input("Enter the topic name: ")
    topic_found = False
    for note in data[subject]["notes"]:
        if note["topic"].lower()==topic.lower():
            print(f'\n{topic}: ')
            print(note["imp_points"])
            topic_found = True
            break
    if topic_found == False:
        print(f'{topic} not found. Try adding notes first.')

main()