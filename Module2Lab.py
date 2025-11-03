"""
Stephen Littman
Module2Lab.py
11/3/2025

A Python app that will accept student names and GPAs and test if the student qualifies for either the Dean's List or the Honor Roll. 
This app will:
ask for and accept a student's last name.
quit processing student records if the last name entered is 'ZZZ'.
ask for and accept a student's first name.
ask for and accept the student's GPA as a float.
test if the student's GPA is 3.5 or greater and, if so, print a message saying that the student has made the Dean's List.
test if the student's GPA is 3.25 or greater and, if so, print a message saying that the studnet has made the Honor Roll.

Variables:
l_name - a string containing the student's last name
f_name - a string containing the student's first name
gpa - a float containing the student's GPA

"""



# Ask for student's last name
l_name = input("Please enter the student's last name or 'ZZZ' to quit: ")

# Process students GPA until 'ZZZ' is entered
while l_name != 'ZZZ':
    # Ask for the student's first name
    f_name = input("Please enter the student's first name: ")
    # Ask for the student's GPA
    gpa = float(input("Please enter the student's GPA: "))
    # Check if the student made Dean's List
    if gpa >= 3.5:
        # Print student made Dean's List 
        print(f"{f_name} {l_name} has made the Dean's List.")
    # Check if the student made Honor Roll
    elif gpa >= 3.25:
        # Print student made Honor Roll
        print(f"{f_name} {l_name} has made the Honor Roll.")
    # Ask for student's last name again and repeat loop
    l_name = input("Please enter the student's last name or 'ZZZ' to quit: ")



"""
#1
Example Input:
Please enter the student's last name or 'ZZZ' to quit: ZZZ

Example Output:
(exited program)



#2
Example Input:
Please enter the student's last name or 'ZZZ' to quit: Kirk
Please enter the student's first name: James
Please enter the student's GPA: 2.5

Example Output:
Please enter the student's last name or 'ZZZ' to quit: 



#3
Example Input:
Please enter the student's last name or 'ZZZ' to quit: McCoy
Please enter the student's first name: Leonard 
Please enter the student's GPA: 3.49999

Example Output:
Leonard McCoy has made the Honor Roll.



#4
Example Input:
Please enter the student's last name or 'ZZZ' to quit: Picard  
Please enter the student's first name: Jean-Luc
Please enter the student's GPA: 3.5 

Example Output:
Jean-Luc Picard has made the Dean's List.



#5
Example Input:
Please enter the student's last name or 'ZZZ' to quit: Crusher
Please enter the student's first name: Wesley
Please enter the student's GPA: -3.5

Example Output:
Please enter the student's last name or 'ZZZ' to quit: 



#6
Example Input:
Please enter the student's last name or 'ZZZ' to quit: Spock
Please enter the student's first name: S'chn T'gai
Please enter the student's GPA: Four

Example Output:
ValueError: could not convert string to float: 'Four'    (This could be solved with a try: and a except ValueError:)

"""