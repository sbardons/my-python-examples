"""What are Python Exit Commands?
Exit commands in Python refer to methods or statements used to terminate the execution of a Python program 
or exit the Python interpreter. The commonly used exit commands include `sys.exit()`, `exit()`, and `quit()`.
 These commands halt the program or interpreter, allowing the user to gracefully terminate the execution. 
 There are some commands in Python for exit here we are discussing these commands in brief the commands are the
 following.
 SystemExit is an exception in Python that is raised by the sys.exit() function. When not caught, 
 this exception will cause the Python interpreter to exit. Handling this exception can be particularly 
 useful in larger applications where a graceful shutdown procedure might be needed 
 (e.g., saving data, closing connections).

quit() in Python
exit() in Python
sys.exit() using Python
os._exit() in Python

https://www.geeksforgeeks.org/python-exit-commands-quit-exit-sys-exit-and-os-_exit/
"""



for i in range(10):
    if i == 5:
        print(quit)
        quit()
    print(i)

####

for i in range(10):
    if i == 5:
        print(exit)
        exit()
    print(i)

###sys.exit() is preferred mostly because the exit() and quit() functions cannot
#  be used in production code while os._exit() is for special cases only when the immediate exit is required

import sys
age = 17
if age < 18:    
    sys.exit("Age less than 18")    
else:
    print("Age is not less than 18")