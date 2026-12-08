"""
INSTRUCTIONS
    Build a simple pomodoro with a default of [25 minutes study] + [5 minutes break]
    The user should be able to:
        create custom timers 
        see the number of completed sessions
        get sound notifications
        have a daily session counter
Skills required/trained: programming logic, time, UI
"""

from tkinter import *
from tkinter import messagebox
from datetime import time, date
import chime
chime.theme('mario')


study_duration = time(second=10)
break_duration = time(second=2)
time_string_format = '%H:%M:%S'

after_id = None
daily_counter = {}
session_counter = 0
automatic_switch = False
skipped_switch = False
default_bg = "#000000"
default_fg = '#00ff00'

def start(): 
    # stops the current timer; starts the timer
    global after_id
    if after_id: window.after_cancel(after_id)
    update_timer()


def pause(): 
    # pauses the currently occuring timer
    global after_id
    if after_id: 
        window.after_cancel(after_id)
        after_id = None

def skip():
    global skipped_switch
    pause()
    skipped_switch = True; switch_phase(); skipped_switch = False
    update_label()


def customise():
    # stops the current timer; sends user to the timer customisation page
    pause()
    customise_page()


def switch_phase():
    global _time, study, daily_counter

    if study: #checks that the current phase is the study phase 
        _time = break_duration
        study = False
        if not skipped_switch: record_session()
    else: _time = study_duration; study = True
    chime.success()                         # plays sound when a timer completes to the end


def record_session():
    global daily_counter, session_counter
    session_counter += 1
    if date.today() in daily_counter.keys(): 
        daily_counter[date.today()] += 1
    else: daily_counter[date.today()] = 1

def update_label():
    global string

    if study: string = 'Study\n'
    else: string = 'Break\n'

    string = string + _time.strftime(time_string_format)
    label.config(text=string)

def update_timer():
    global _time, label, after_id

    update_label()

    if _time == time().min: #checks that the timer has ended
        switch_phase()
        if automatic_switch == True: pass
        else: return     # ensures that the next phase does not start automatically
    
    total_seconds = time_in_seconds((_time.hour, _time.minute, _time.second)); total_seconds -= 1
    hours, minutes, seconds = normalised_time(total_seconds)
    
    _time = _time.replace(hour=hours, minute=minutes,second=seconds)

    after_id = window.after(1000,update_timer)


def timer_page():
    global labels_frame, buttons_frame, customise_frame
    global label, _time, string, study

    labels_frame = Frame(window, bg="#03374E",)
    labels_frame.place(relwidth=0.5,relheight=0.5,relx=0.25,rely=0.2,)

    buttons_frame = Frame(window, bg="#280558",)
    buttons_frame.place(relwidth=0.35,relheight=0.13,relx=0.325,rely=0.7,)

    customise_frame = Frame(window)

    _time = study_duration; study = True
    string = 'Study\n' + _time.strftime(time_string_format)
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
                        command=done,
                        bg=default_bg,
                        fg=default_fg,
                        )
    done_button.pack(side='right', anchor='sw', padx=30)

    customise_button = Button(buttons_frame,
                            text='Set custom pomodoro',
                            command=customise,
                            bg=default_bg,
                            fg=default_fg,
                            )
    customise_button.pack(side='bottom', anchor='center')

def time_in_seconds(time_tuple):
    hours, minutes, seconds = time_tuple
    return int(hours)*3600 + int(minutes)*60 + int(seconds)

def normalised_time(_total_seconds):
    temp = divmod(_total_seconds, 3600); hours = temp[0]; total_time = temp[1]
    temp = divmod(total_time, 60); minutes = temp[0]; total_time = temp[1]
    temp = divmod(total_time, 1); seconds = temp[0]

    hours = _total_seconds // 3600; total_time -= hours * 3600
    minutes = total_time // 60; total_time -= minutes * 60
    seconds = total_time // 1
    return (hours, minutes, seconds)

def customise_submit():
    global study_duration, break_duration, study_frame, break_frame

    s_hours, s_minutes, s_seconds = study_frame.hours.get(),study_frame.minutes.get(),study_frame.seconds.get()
    b_hours, b_minutes, b_seconds = break_frame.hours.get(),break_frame.minutes.get(),break_frame.seconds.get()

    raws = [s_hours, s_minutes, s_seconds, b_hours, b_minutes, b_seconds]
    edited = []

    for item in raws: edited.append(int(item))

    s_hours, s_minutes, s_seconds, b_hours, b_minutes, b_seconds = edited

    try:
        study_duration = study_duration.replace(hour=s_hours,minute=s_minutes,second=s_seconds)
        break_duration = break_duration.replace(hour=b_hours,minute=s_minutes,second=b_seconds)
    except ValueError as v:
        error_message = ""
        if s_hours not in range(24) or b_hours not in range(24): error_message += "Hours must be between 0...23 \n"
        if s_minutes not in range(24) or b_minutes not in range(24): error_message += "Minutes must be between 0...59 \n"
        if s_seconds not in range(24) or b_seconds not in range(24): error_message += "Seconds must be between 0...59"
        messagebox.showerror(title="Invalid time input", message=error_message)
        return
    except TypeError as t:
        print('Study Time:', s_hours + ':' + s_minutes + ':' + s_seconds)
        print('Break Time:', b_hours + ':' + b_minutes + ':' + b_seconds)

    #clear entries
    for item in [study_frame.hours, study_frame.minutes, study_frame.seconds, break_frame.hours, break_frame.minutes, break_frame.seconds]:
        item.delete(0,END)

    customise_frame.destroy()
    timer_page()


def colon_setter(a_frame, a_column):
    # very specific function; 
    # set a colon -- ':' -- at location (1,x), where x is an int representing a column no.
    Label(a_frame,text='', bg=default_bg, fg=default_fg).grid(row=0,column=a_column)
    Label(a_frame,text=':', bg=default_bg, fg=default_fg).grid(row=1,column=a_column)


def customise_page():
    global customise_frame, study_frame, break_frame
    labels_frame.place_forget(); buttons_frame.place_forget()

    customise_frame = Frame(window, bg=default_bg)
    customise_frame.place(relwidth=0.7,relheight=0.7,relx=0.15,rely=0.15)
    
    empty = Label(customise_frame,font=('Arial',20), bg=default_bg)
    empty.pack()

    text = Label(customise_frame,text='How long would you like the study and \nbreak periods to be (in minutes)?',font=('Arial',20), bg=default_bg, fg=default_fg)
    text.pack()


    # STUDY INPUT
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

    for item in [study_hours, study_minutes, study_seconds, break_hours, break_minutes, break_seconds]: #inserts a '0' in each entry
        item.insert(0, 0)

    submit_button = Button(customise_frame,
                           text='Submit',
                           command=customise_submit, 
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
    print_daily_sessions()
    window.destroy()


def done():
    global labels_frame, buttons_frame, customise_frame
    labels_frame.place_forget(); buttons_frame.place_forget(); customise_frame.place_forget()
    pause()

    empty = Label(window,bg=default_bg,fg=default_fg,font=('Arial',40))
    empty.pack()

    text = Label(window, text=f"You have completed {sum(daily_counter.values())} study sessions!", 
                  font=('Comic Sans',30),
                  fg='#00ff00',
                  bg='beige',)
    text.pack()

    exit_button = Button(window,text='Exit?',command=kill)
    exit_button.pack()


user = input("Welcome to the demo Study Timer!\n" + 
             "Click enter to start. Otherwise, enter 'e' to exit.\n")
if user == 'e': raise SystemExit

window = Tk()
window.geometry('900x500')
window.config(bg=default_bg)

timer_page()

window.mainloop()