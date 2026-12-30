%pip install ipywidgets

import pandas as pd
import ipywidgets as widgets
from IPython.display import display, clear_output

# 1. clock time per day
s_times = ["08:00","09:30","10:00","10:30","11:00","11:30","12:00"]

violation_dropdown = widgets.Dropdown(options=["No", "Yes"],value="No",description="Violation:")

# Time dropdown
time_dropdown = widgets.Dropdown(options=snap_times,description="Time:")

# Language dropdown
language_dropdown = widgets.Dropdown(options=[
        "Hindi - India","Marathi - India","Bengali - Bangladesh","Urdu - Pakistan","Nepali - Nepal","Sinhala - Sri Lanka","Tamil - Sri Lanka",
        "Thai - Thailand","Vietnamese - Vietnam","Indonesian - Indonesia","Malay - Malaysia","Korean - South Korea"
        ],description="Language:")

# Number of Years dropdown
years_dropdown = widgets.Dropdown(options=[1,2,3,4,5,6,7,8,9,10,11,12],description="No. of Years:")

add_button = widgets.Button(description="Add Violation",button_style="primary")
complete_button = widgets.Button(description="Complete Table")

table_output = widgets.Output() 
message_output = widgets.Output()

violations = []

def create_current_table():
            rows = []
            for time in s_times: 
                    time_violations = [v for v in violations if v["Time"] == time]                    
                    if time_violations:
                            rows.extend(time_violations)
            else:
                    rows.append({"Time": time,"Language": "-","No. of Years": "-","Violation": "No"})
            return pd.DataFrame(rows)

def show_table():
        with table_output:
                        clear_output()
                        current_table = create_current_table()
                        display(current_table)

def add_violation(button):
        with message_output:
                        clear_output()
                        if violation_dropdown.value != "Yes":
                                print("Select 'Yes' under Violation before adding a violation.")
                                return
                        # Get selected language
                        language = language_dropdown.value
                        
                        # Get selected number of years
                        years = years_dropdown.value
                        # Add violation
                        violations.append({"Time": time_dropdown.value,"Language": language,"No. of Years": years,"Violation": "Yes"})
                        print("Violation added successfully.")
        show_table()
def complete_table(button):
        global step_c_table
        step_c_table = create_current_table()
        with message_output:
                clear_output()
                print("STEP C TABLE COMPLETED SUCCESSFULLY.")
        with table_output:
                clear_output()
                display(step_c_table)

add_button.on_click(add_violation)
complete_button.on_click(complete_table)

print("STEP C - Violation Check")
print()

print("Select 'Yes' if there are violations.")

print("Add each violation separately.")

print("When finished, click 'Complete Table'.")

print()

display(violation_dropdown)

print()
