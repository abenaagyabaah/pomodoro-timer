"""
Pomodoro Timer GUI
------------------
An offline desktop Pomodoro timer built with Python and Tkinter, featuring
customizable study/break durations, Mario-themed chime alerts, and daily/total
session tracking.

Author: Abenaa Gyabaah (GitHub: @abenaagyabaah)
"""

from tkinter import *
from tkinter import messagebox
from datetime import time, date
import chime
chime.theme('mario')


# TIME VARIABLES
study_duration = time(second=10)
break_duration = time(second=2)
time_string_format = '%H:%M:%S'

# SESSION AND TIMER TRACKERS
after_id = None
session_counter = 0
daily_counter = {}

# SWTICHES & CONDITIONAL VARIABLES
study_switch = True
automatic_switch = False
skipped_switch = False
phase_ended = False

# CONSTANTS
default_bg = "#000000"
default_fg = '#00ff00'


def start(): 
    # stops any current timer; starts the timer
    global after_id
    if after_id: window.after_cancel(after_id)
    update_timer()


def pause(): 
    # pauses a currently occuring timer
    global after_id
    if after_id: 
        window.after_cancel(after_id)
        after_id = None


def skip(): 
    # lets the user to skip to a break session if on a study session & vice versa
    global skipped_switch
    pause()

    skipped_switch = toggle(skipped_switch)
    switch_phase()
    skipped_switch = toggle(skipped_switch)

    update_label()


def customise(top_level_master): 
    # stops the current timer; sends user to the timer customisation page
    pause()
    customise_page(top_level_master)


def toggle(value): 
    # helper function; switches True to False & vice versa
    return not value


def record_session(): 
    # tracks the number of study phases completed and stores them in both a per session and per day manner
    global daily_counter, session_counter
    
    session_counter += 1
    if date.today() in daily_counter.keys(): 
        daily_counter[date.today()] += 1
    else: 
        daily_counter[date.today()] = 1


def switch_phase():
    # switches between study and break phases when called; 
    # calls the record_session function if a study phase was just completed (& not skipped)
    # plays the completion sound
    global _time, study_switch, daily_counter

    if study_switch: #checks that the current phase is the study phase 
        _time = break_duration
        study_switch = toggle(study_switch) #>>False
        if not skipped_switch: record_session()
    else: 
        _time = study_duration
        study_switch = toggle(study_switch) #>>True
    chime.success()                         # plays sound when a timer completes to the end


def update_label():
    # updates the string label (representing the phase & time left) to the latest change
    global string

    if study_switch: string = 'Study\n'
    else: string = 'Break\n'

    string = string + _time.strftime(time_string_format)
    label.config(text=string)


def update_timer():
    # updates the timer by calling itself recursively every second (1000 milliseconds) 
    # and subtracting a second from total time left while doing so
    global _time, label, after_id, phase_ended

    if phase_ended:
        phase_ended = toggle(phase_ended) #>> False
        switch_phase()
        update_label()
        if not automatic_switch: # ensures that the next phase does not start automatically
            after_id = None
            return

    update_label()

    if _time == time().min: 
        # checks that the ongoing timer has ended
        # & sets up for to run the above block of code if a phase has ended
        phase_ended = toggle(phase_ended) #>> True
        after_id = window.after(1000, update_timer)
        return   
    
    total_seconds = time_in_seconds(hours=_time.hour, minutes=_time.minute, seconds=_time.second)
    total_seconds -= 1
    hours, minutes, seconds = normalised_time(total_seconds)
    
    _time = _time.replace(hour=hours, minute=minutes,second=seconds)

    after_id = window.after(1000,update_timer) 


def timer_page(top_level_master):
    global labels_frame, buttons_frame, customise_frame
    global label, _time, string, study_switch

    labels_frame = Frame(top_level_master, bg="#03374E",)
    labels_frame.place(relwidth=0.5,relheight=0.5,relx=0.25,rely=0.2,)

    buttons_frame = Frame(top_level_master, bg="#280558",)
    buttons_frame.place(relwidth=0.35,relheight=0.13,relx=0.325,rely=0.7,)

    customise_frame = Frame(top_level_master)

    _time = study_duration if study_switch else break_duration
    string = 'Study\n' if study_switch else 'Break\n'

    string += _time.strftime(time_string_format)
    label = Label(labels_frame,
                        text=string,
                        font=('Comic Sans',40), 
                        bg=default_bg, 
                        fg=default_fg,
                        width=7,
                        ) 
    label.place(relheight=0.7,relwidth=0.7,relx=0.15,rely=0.15)


    start_button = Button(buttons_frame,
                        text='Start',
                        command=start,
                        bg=default_bg,
                        fg=default_fg,
                        )
    start_button.place(relwidth=0.2,relx=0.05,rely=0.05)

    pause_button = Button(buttons_frame,
                            text='Pause',
                            command=pause,
                            bg=default_bg,
                            fg=default_fg,
                            )
    pause_button.place(relwidth=0.2,relx=0.4,rely=0.05)

    skip_button = Button(buttons_frame, 
                         text='Skip',
                         command=skip,
                         bg =default_bg,
                         fg=default_fg,
                         )
    skip_button.place(relwidth=0.2,relx=0.75,rely=0.05)

    done_button = Button(buttons_frame,
                        text='Done',
                        command=lambda: ending_page(top_level_master),
                        bg=default_bg,
                        fg=default_fg,
                        )
    done_button.pack(side='right', anchor='sw', padx=30)

    customise_button = Button(buttons_frame,
                            text='Set custom pomodoro',
                            command=lambda: customise(top_level_master),
                            bg=default_bg,
                            fg=default_fg,
                            )
    customise_button.pack(side='bottom', anchor='center')


def time_in_seconds(hours=0, minutes=0, seconds=0):
    if not all(isinstance(unit, int) and not isinstance(unit, bool) for unit in (hours, minutes, seconds)):
        raise TypeError("time_in_seconds: Incorrect data type of arguments")
    if not all(unit >= 0 for unit in (hours, minutes, seconds)):
        raise ValueError("time_in_seconds: hours, minutes & seconds cannot be negative")
    return hours * 3600 + minutes * 60 + seconds


def normalised_time(value):
    if isinstance(value, int) and not isinstance(value, bool):
        if value < 0:
            raise ValueError("normalised_time: value cannot be negative")
        total_seconds = value
    elif isinstance(value, tuple):
        total_seconds = time_in_seconds(*reversed(value))
    else: 
        raise TypeError("normalised time: expected an int or tuple")

    hours, remainder = divmod(total_seconds, 3600)
    minutes, seconds = divmod(remainder, 60)
    return (hours, minutes, seconds)

def customise_submit(top_level_master):
    global study_duration, break_duration, study_frame, break_frame

    try:
    # a try block to ensure that the program still runs even if the user leaves an input blank or enters an invalid input (e.g. "a1b2c3", "j123")
    # however, this block does accept whitespaces, empty strings and/or singular integers surrounded by trailing whitespaces
        s_hours, s_minutes, s_seconds = [int(unit.get().strip() or 0) for unit in (study_frame.hours, study_frame.minutes, study_frame.seconds)]
        b_hours, b_minutes, b_seconds = [int(unit.get().strip() or 0) for unit in (break_frame.hours, break_frame.minutes, break_frame.seconds)]
    except ValueError:
        error_message = "Kindly enter an integer for each input. Note that: \n\n    Hours must be between 0...23 \n" \
            "    Minutes must be between 0...59 \n    Seconds must be between 0...59"
        messagebox.showerror(title="Invalid time input: Integers only",message=error_message)
        return

    try: 
    # a try block to ensure that the hour, minute & second inputs fall within their assigned ranges, 
    # (assuming that they are integers)
        study_duration = study_duration.replace(hour=s_hours,minute=s_minutes,second=s_seconds)
        break_duration = break_duration.replace(hour=b_hours,minute=b_minutes,second=b_seconds)
    except ValueError:
        error_message = ""
        if any(hours not in range(24) for hours in (s_hours, b_hours)): error_message += "Hours must be between 0...23 \n"
        if any(minutes not in range(60) for minutes in (s_minutes, b_minutes)): error_message += "Minutes must be between 0...59 \n"
        if any(seconds not in range(60) for seconds in (s_seconds, b_seconds)): error_message += "Seconds must be between 0...59"
        messagebox.showerror(title="Invalid time input", message=error_message)
        return
    
    # clear & empty all Entry instances
    for item in [study_frame.hours, study_frame.minutes, study_frame.seconds, break_frame.hours, break_frame.minutes, break_frame.seconds]:
        item.delete(0,END)

    customise_frame.destroy()
    timer_page(top_level_master)


def colon_setter(a_frame, a_column):
    # very specific function; 
    # set a colon -- ':' -- at location (1,x), where x is an int representing a column no.
    Label(a_frame,text='', bg=default_bg, fg=default_fg).grid(row=0,column=a_column)
    Label(a_frame,text=':', bg=default_bg, fg=default_fg).grid(row=1,column=a_column)


def customise_page(top_level_master):
    global labels_frame, buttons_frame, customise_frame
    global study_frame, break_frame
    labels_frame.destroy(); buttons_frame.destroy()

    customise_frame = Frame(top_level_master, bg=default_bg)
    customise_frame.place(relwidth=0.7,relheight=0.7,relx=0.15,rely=0.15)
    
    empty = Label(customise_frame,font=('Arial',20), bg=default_bg)
    empty.pack()

    text = Label(customise_frame,text='How long would you like the study and \nbreak periods to be?',font=('Arial',20), bg=default_bg, fg=default_fg)
    text.pack()


    # STUDY INPUT
    # All inputs regarding the study duration are grouped together in the study frame and with the prefix "study_"
    study_text = Label(customise_frame, text='Study', bg=default_bg, fg=default_fg)
    study_text.pack()

    study_frame = Frame(customise_frame, bg=default_bg)
    study_frame.pack()

    Label(study_frame,text='Hours', bg=default_bg, fg=default_fg).grid(row=0,column=0)
    study_hours = Entry(study_frame,width=10, bg=default_bg, fg=default_fg)
    study_hours.grid(row=1,column=0)

    colon_setter(study_frame,1)

    Label(study_frame,text='Minutes', bg=default_bg, fg=default_fg).grid(row=0,column=2)
    study_minutes = Entry(study_frame,width=10, bg=default_bg, fg=default_fg)
    study_minutes.grid(row=1,column=2)

    colon_setter(study_frame,3)

    Label(study_frame,text='Seconds', bg=default_bg, fg=default_fg).grid(row=0,column=4)
    study_seconds = Entry(study_frame,width=10, bg=default_bg, fg=default_fg)
    study_seconds.grid(row=1,column=4)


    # BREAK INPUT
    # All inputs regarding the break duration are grouped together in the break frame and with the prefix "break_"
    break_text = Label(customise_frame, text='Break', bg=default_bg, fg=default_fg)
    break_text.pack()

    break_frame = Frame(customise_frame, bg=default_bg)
    break_frame.pack()

    Label(break_frame,text='Hours', bg=default_bg, fg=default_fg).grid(row=0,column=0)
    break_hours = Entry(break_frame,width=10, bg=default_bg, fg=default_fg)
    break_hours.grid(row=1,column=0)

    colon_setter(break_frame,1)

    Label(break_frame,text='Minutes', bg=default_bg, fg=default_fg).grid(row=0,column=2)
    break_minutes = Entry(break_frame,width=10, bg=default_bg, fg=default_fg)
    break_minutes.grid(row=1,column=2)

    colon_setter(break_frame,3)

    Label(break_frame,text='Seconds', bg=default_bg, fg=default_fg).grid(row=0,column=4)
    break_seconds = Entry(break_frame,width=10, bg=default_bg, fg=default_fg)
    break_seconds.grid(row=1,column=4)

    for unit in [study_hours, study_minutes, study_seconds, break_hours, break_minutes, break_seconds]: 
        # sets each unit to a default of 0
        unit.insert(0, 0)

    submit_button = Button(customise_frame,
                           text='Submit',
                           command=lambda: customise_submit(top_level_master), 
                           bg=default_bg, 
                           fg=default_fg
                           )
    submit_button.pack()


    # assigning all entries to be attributes of the frames
    study_frame.hours = study_hours
    study_frame.minutes = study_minutes
    study_frame.seconds = study_seconds

    break_frame.hours = break_hours
    break_frame.minutes = break_minutes
    break_frame.seconds = break_seconds


def print_daily_sessions():
    for day in daily_counter.keys():
        print(f"On {day}, you completed {daily_counter[day]} sessions.")


def kill():
    # calls on print_daily_sessions() then closes the user interface
    print_daily_sessions()
    window.destroy()


def ending_page(top_level_master):
    global labels_frame, buttons_frame, customise_frame, done_frame
    labels_frame.destroy(); buttons_frame.destroy(); customise_frame.destroy()
    pause()

    done_frame = Frame(top_level_master,bg=default_bg,)
    done_frame.pack()

    empty = Label(done_frame,bg=default_bg,fg=default_fg,font=('Arial',40))
    empty.pack()

    text = Label(done_frame, text=f"You have completed {sum(daily_counter.values())} study sessions!", 
                  font=('Comic Sans',30),
                  fg="#bfff00",
                  bg="#656d4e",)
    text.pack()

    return_button = Button(done_frame,text='Return to timer page?', command=lambda: (done_frame.destroy(), timer_page(top_level_master)) )
    return_button.pack()

    exit_button = Button(done_frame,text='Exit?',command=kill)
    exit_button.pack()

# ______________Main_______________________

user_input = messagebox.askyesno(title="Welcome to the Study Pomodoro!", 
                                 message= "This is a pomodoro designed to help study efficiency. \nAs such, we wish you all the best in your studies! " \
                                    "\n\nWould you like to proceed? [Y/N]")
if not user_input: raise SystemExit

window = Tk()
window.geometry('900x500')
window.config(bg=default_bg)

timer_page(window)
window.mainloop()