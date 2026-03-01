Overview
--------

This is a minimal keylogger built with Python using the pynput library.It records keyboard input along with timestamps and stores them in a plain text log file.

The goal of this project is to demonstrate:

*   How keyboard listeners work in Python
    
*   Basic file logging
    
*   Handling special keys (Shift, Enter, etc.)
    
*   Working with timestamps
    

Requirements
------------

*   Python 3.7+
    
*   pynput library
    

Install dependency:

pip install pynput

How It Works
------------

1.  The program starts a keyboard listener.
    
2.  Every key press triggers a function that:
    
    *   Detects whether it's a normal character or special key
        
    *   Adds a timestamp
        
    *   Writes the entry to a file
        
3.  Pressing ESC stops the listener and exits the program.
    

Output
------

*   Log file name: keystrokes.log
    
*   Location: Current working directory
    
*   Format example:
    

2026-03-01 14:22:08 a2026-03-01 14:22:09 \[enter\]2026-03-01 14:22:10 b

Each line contains:

Plain textANTLR4BashCC#CSSCoffeeScriptCMakeDartDjangoDockerEJSErlangGitGoGraphQLGroovyHTMLJavaJavaScriptJSONJSXKotlinLaTeXLessLuaMakefileMarkdownMATLABMarkupObjective-CPerlPHPPowerShell.propertiesProtocol BuffersPythonRRubySass (Sass)Sass (Scss)SchemeSQLShellSwiftSVGTSXTypeScriptWebAssemblyYAMLXML`   YYYY-MM-DD HH:MM:SS  key_pressed   `

Running the Program
-------------------

From your terminal:

python your\_script\_name.py

You will see:

Keylogger started. Keystrokes are being saved to: keystrokes.logPress ESC to stop.

Press ESC at any time to safely stop logging.

Ethical & Legal Reminder
------------------------

This software should only be used:

*   On your own machine
    
*   In controlled lab environments
    
*   For learning about input monitoring
    
*   For cybersecurity research with authorization
    

Using keyloggers without permission can violate:

*   Privacy laws
    
*   Company policies
    
*   Criminal statutes in many countries
    

Always obtain written consent before monitoring any device.

Educational Purpose
-------------------

This project can help learners understand:

*   Event-driven programming
    
*   Keyboard hooks
    
*   Logging mechanisms
    
*   Security risks of keylogging malware
    
*   Why endpoint protection tools exist
    

Disclaimer
----------

The author assumes no responsibility for misuse of this software.You are responsible for complying with all applicable laws.