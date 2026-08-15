# Basic Keylogger Demonstration

## Task Description

This project demonstrates the basic concept of **keystroke logging** using Python and Tkinter. It provides a simple graphical interface where keyboard input entered into the text box is captured and stored in a local text file.

## Objective

The objective is to understand how keyboard events can be detected and handled programmatically using Python's Tkinter library.

## Features

* Provides a simple graphical user interface.
* Detects key presses within the text input box.
* Displays the most recently detected key.
* Saves detected keystrokes to a local `keylog.txt` file.
* Displays the absolute location of the log file.

## Technologies Used

* **Python**
* **Tkinter**

## How It Works

When a key is pressed inside the text box, the program obtains the key's identifier using the keyboard event and appends it to `keylog.txt`. The detected key is also displayed in the application window.

The program uses Tkinter to create the graphical interface and binds the `<KeyPress>` event to the key-logging function.

## How to Run

1. Make sure Python is installed.
2. Save the program as `keylogger.py`.
3. Open a terminal in the project folder.
4. Run:

```bash
python keylogger.py
```

5. The application window will open.
6. Click inside the text box and type some text.
7. The detected keystrokes will be displayed and saved to `keylog.txt`.

## Output

The program displays the location of the generated log file:

```text
Keylog file location: <file path>
```

The application also displays the most recently detected keystroke.

## Important Note

This project is intended as an **educational demonstration** of keyboard event handling. It should only be used with the knowledge and consent of the person using the application. It is not intended for covert monitoring or unauthorized collection of keystrokes.

## What I Learned

Through this task, I learned how keyboard events can be handled in Python using Tkinter, how event callbacks work, and how data can be written to a local text file.

## Author

**P. Jayadeep**
