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
from datetime import *
import chime
chime.theme('mario')


study_time = time(second=10)
break_time = time(second=5)
time_string_format = '%H:%M:%S'

after_id = None
daily_counter = {}
session_counter = 0
automatic_switch = False
default_bg = "#424242"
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


def customise():
    # stops the current timer; sends user to the timer customisation page
    global after_id
    if after_id:
        window.after_cancel(after_id)
        after_id = None
    customise_page()


def switch_phase():
    global _time, study, daily_counter

    if study: #checks that the current phase is the study phase 
        _time = break_time
        study = False
        record_session()
    else: _time = study_time; study = True
    chime.success()                         # plays sound when a timer completes to the end


def record_session():
    global daily_counter, session_counter
    session_counter += 1
    if date.today() in daily_counter.keys(): 
        daily_counter[date.today()] += 1
    else: daily_counter[date.today()] = 1


def update_timer():
    global _time, string, label, after_id

    if study: string = 'Study\n'
    else: string = 'Break\n'

    string = string + _time.strftime(time_string_format)
    label.config(text=string)

    if _time == time().min: #checks that the timer has ended
        switch_phase()
        if automatic_switch != True: return     # ensures that the next phase does not start automatically
    
    minutes, seconds = _time.minute, _time.second
    if seconds > 0: seconds -= 1
    elif seconds == 0 and minutes >= 1: minutes -= 1; seconds += 59
    
    _time = _time.replace(minute=minutes,second=seconds)

    after_id = window.after(1000,update_timer)


def timer_page():
    global labels_frame, buttons_frame, customise_frame
    global label, _time, string, study

    labels_frame = Frame(window, bg="#044900",)
    labels_frame.place(relwidth=0.5,relheight=0.5,relx=0.25,rely=0.2,)

    buttons_frame = Frame(window, bg="#00473d",)
    buttons_frame.place(relwidth=0.35,relheight=0.13,relx=0.325,rely=0.7,)

    customise_frame = Frame(window)

    _time = study_time; study = True
    string = 'Study\n' + _time.strftime(time_string_format)
    label = Label(labels_frame,
                        text=string,
                        font=('Comic Sans',40),
                        fg="#ff0000",
                        bg="#454545",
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

    done_button = Button(buttons_frame,
                        text='Done',
                        command=done,
                        bg=default_bg,
                        fg=default_fg,
                        )
    done_button.place(relwidth=0.2,relx=0.75,rely=0.05)

    customise_button = Button(buttons_frame,
                            text='Set custom pomodoro',
                            command=customise,
                            bg=default_bg,
                            fg=default_fg,
                            )
    customise_button.pack(side='bottom')


def customise_submit():
    global study_time, break_time, study_entry, break_entry
    customise_frame.place_forget()
    
    study_time = study_time.replace(minute=int(study_entry.get()),second=0)
    break_time = break_time.replace(minute=int(break_entry.get()),second=0)

    study_entry.delete(0,END)
    break_entry.delete(0,END)

    timer_page()


def customise_page():
    global customise_frame, study_entry, break_entry
    labels_frame.place_forget(); buttons_frame.place_forget()

    customise_frame = Frame(window)
    customise_frame.place(relwidth=0.7,relheight=0.7,relx=0.15,rely=0.15)
    
    empty = Label(customise_frame,font=('Arial',20))
    empty.pack()

    text = Label(customise_frame,text='How long would you like the study and \nbreak periods to be (in minutes)?',font=('Arial',20))
    text.pack()

    study_entry = Entry(customise_frame,width=10)
    study_entry.pack()
    study_entry.insert(0,'Study')
    
    break_entry = Entry(customise_frame,width=10)
    break_entry.pack()
    break_entry.insert(0,'Break')
    
    submit_button = Button(customise_frame,text='Submit',command=customise_submit)
    submit_button.pack()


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