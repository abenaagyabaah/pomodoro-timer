# A Pomodoro in Tkinter

A simple, offline desktop Pomodoro timer built with Python and Tkinter to boost study efficiency through an easy-to-use interface suitable for all ages.

## Description

This program provides an offline study timer for students looking to structure their study and break intervals. 
It includes customizable study and break durations, Mario-themed sound notifications, and automatic tracking of both daily and total completed study sessions.

## Getting Started

### Dependencies

To run this program, you would need:
* **Operating System:** Windows, macOS, or Linux (tested on Windows 11)
* **Python:** Version 3.11 or higher ([Download Python](https://www.python.org/))
* **Modules:** `chime` (third-party), `tkinter`, and `datetime`

> **Note:** `tkinter` and `datetime` come pre-installed with Python on Windows and macOS. On Linux, you may need to install Tkinter separately. <br>
> Use `sudo apt install python3-tk` to install tkinter on Linux

Install the required third-party sound module using `pip`:
```bash
pip install chime
```

### Installing

1. Clone the repository to your local machine:
   ```bash
   git clone https://github.com/abenaagyabaah/pomodoro-timer
   ```
2. Navigate into the project directory:
   ```bash
   cd pomodoro-timer
   ```

### Executing program

Run the main Python file from your terminal:
```bash
python main.py
```

## Help

Some common problems or issues include:
* **`ModuleNotFoundError: No module named 'chime'`:** Ensure you installed `chime` in the same Python environment you are using to run the script (**Try**: `python -m pip install chime`).
* **No sound playing:** Make sure your system volume is turned up and not muted, since `chime` uses your device's audio system.

## Authors

**Abenaa Gyabaah** 
* GitHub: [@abenaagyabaah](https://github.com/abenaagyabaah) 
* Gmail: abenaagyabaah@gmail.com 

## Version History

* **0.4** — *Dec 16, 2026* *(Current)*
  * Added full project documentation (`README.md`)
  * Replaced startup console `input()` prompt with a GUI `messagebox.askyesno()` confirmation dialog
  * Added a **Return to timer page** option on the summary (`Done`) screen and wrapped related widgets in a dedicated `done_frame`
  * Fixed `update_timer()` so `00:00:00` displays before it switches phases
  * Preserved active study/break phase state when returning to `timer_page()` from customization or summary views
  * Improved input handling and validation in `customise_submit()` to default blank/whitespace fields to `0`, catch non-numeric entries, and allow `0–59` for minutes and seconds
  * Refactored `timer_page()`, `customise_page()`, `customise_submit()`, and `done()` to accept the top-level Tkinter master and destroy old frames when switching views
  * Renamed `study` to `study_switch`, moved its initialization to the module level, and added a `toggle()` helper function
  * Simplified `time_in_seconds()` with default keyword parameters and added type/non-negative checks to `time_in_seconds()` and `normalised_time()`
* **0.3** — *Dec 8, 2026*
  * Fixed non-hour-counting bug in timer logic
  * Added input validation and error handling in `customise_submit`
  * See [commit `faa46c3`](https://github.com/abenaagyabaah/pomodoro-timer/commit/faa46c3961ba440911e73de9e9b9320d9b82a198)
* **0.2** — *Dec 4, 2026*
  * Added error handling for time overflow
  * Updated GUI layout and color consistency
  * See [commit `178456a`](https://github.com/abenaagyabaah/pomodoro-timer/commit/178456ae1fe880f7f42d3af9bc74aba6b39ed737)
* **0.1** — *Dec 4, 2026*
  * Initial release with core timer, custom durations, sound alerts, and session counters
  * See [commit `b382eb2`](https://github.com/abenaagyabaah/pomodoro-timer/commit/b382eb2e993d529dd8d7596ab5fcf8657f018f1c)

## License

This project is open source.
> Feel free to point out mistakes or more efficient ways to write some code blocks. 
> Always looking to improve 🫡🫡

## Acknowledgments
README structure inspired by: [*README-Template.md by DomPizzie*](https://gist.github.com/DomPizzie/7a5ff55ffa9081f2de27c315f5018afc)
