# Student Management System

A Python based system for storing information and marks about students. It can perform calculations and stores data in a text file.

Item Information
Student Mahmoud Ahmed Fahmy Mohamed
Student ID 202501244
University Coventry University at The Knowledge Hub Universities (TKH)
Programme Electrical and Electronics Engineering, Level 4
Module Engineering Programming and Applications
Milestone 10: GitHub Documentation

## Table of Contents

1. [Description](#system-description)
2. [Structure](#project-structure)
3. [Architecture](#system-architecture)
4. [Code](#code-breakdown)
5. [Installation and requirements](#installation-and-requirements)
6. [Usage](#usage-instructions)
7. [Testing](#testing-and-verification)
8. [Deployment](#deployment-instructions)
9. [Limitations and improvements](#limitations-and-future-improvements)
10. [Conclusion](#conclusion)

Description

This system enables a teacher to manage a small student database. Students’ data and marks can be stored. Calculations of an average are made and then data is retained even when the system shuts down.

It is able to:

- store information for general, undergraduate and postgraduate students;
- take marks in the range 0-100;
- calculate an average and letter mark;
- sort students by average using Selection Sort;
- store and re-open data.

The system does not include a menu. Script execution initiates a sample and runs unit tests. Teachers can manually input data into the Python shell. See [Usage](#usage-instructions) for further detail.

The main objectives of this project are to:

- Apply object-oriented programming concepts to develop a structured student management system.
- Implement inheritance and polymorphism to represent different student categories.
- Validate student marks within the range of 0–100.
- Calculate student averages and assign corresponding letter grades.
- Implement the Selection Sort algorithm to arrange students according to their average marks.
- Apply file handling techniques to save and retrieve student records.
- Use automated unit testing to verify the correctness of important functions and file operations.

Structure

When data is stored, a file called ‘students.txt’ is generated in the current working directory.

Architecture

### Class Diagram

```text
.
├── README.md

└── student_management_system.py   # classes, functions, demonstration and tests
```
Execution Flow

Below is an execution flow for ‘python3 student_management_system.py’.
```mermaid
classDiagram
class Student {
+name
+student_id
-__grades
+get_grades()
+add_grades(grade)
+calculate_average()
+calculate_grade()
+display_info()
}
class UndergraduateStudent {
+major
+display_info()
}
class GraduateStudent {
+program_title
+display_info()
}
Student <|-- UndergraduateStudent
Student <|-- GraduateStudent
```
Code

All code is in ‘student_management_system.py’. Only ‘os’, ‘tempfile’ and ‘unittest’ modules are imported.
Student Class
This is the super class and includes common properties and behaviours for students.
Property Definition
name - Public - Student name.
student_id - Public - The student ID, as provided.
__grades - Private (name mangling) - List of marks.
Behaviour Parameters Returned Action
__init__( ) name, student_id - Assigns these and generates an empty list for marks.
get_grades( ) - A copy of the marks list.
add_grades( ) grade - If between 0 and 100 inclusive, appends the mark. Otherwise, displays a message.
calculate_average( ) - The mean of the marks. If there are no marks then 0 is returned.
calculate_grade( ) - Corresponding letter for the average. If no marks, ‘N/A’ is returned.
display_info( ) - Outputs student name, ID, marks, average (to 2 d.p.) and letter.
Encapsulation has been applied to the list of marks. Data can be accessed via get_grades(). add_grades() ensures that marks fall within an appropriate range.
Letter Mark
Average Letter
≥70 A
60-69.99 B
50-59.99 C
40-49.99 D
<40 F
No marks N/A
Although an average is calculated to more than one decimal place, it is rounded when determining a letter. Consequently, 69.99 is graded as a B.
UndergraduateStudent and GraduateStudent Classes
These classes are sub classes of the Student class. They call the Student class’ __init__() method with super().__init__() and include an additional property.
Class Constructor Parameters Extra Property
UndergraduateStudent name, student_id, major major
GraduateStudent name, student_id, program_title program_title
Polymorphism has been applied. Each sub class provides its own implementation of display_info() which outputs a title line, calls the super class’ display_info(), and then outputs the extra property. Within main(), a for loop iterates through objects and invokes student.display_info(). Python therefore determines which display_info() to utilise depending on the object’s class.
grades_sort(students)
Produces a new list of students, ordered in ascending order of average. Selection Sort is implemented as follows:
1. Create a copy of the list – so that the original remains unaltered.
2. For each index, identify the student with the lowest average from those that come later in the list.
3. Place this student at the current index.
As there are n(n-1)/2 comparisons, this function has a time complexity of O(n²). An additional O(n) space is required to make the list copy. However, this is a shallow copy so that both lists reference the same student objects. Furthermore, the sorting is not stable, so the order of students with the same average may vary. Students with no marks have an average of 0 and will thus be sorted accordingly.
save_students(students, filename="students.txt")
Outputs each student on a line. Where a file already exists, it is replaced. isinstance() is employed to determine a student’s type. As sub classes are also Students, the super class is only examined if the object is not a sub class. Non-student objects are ignored and a message is shown. Any OSError (e.g. no directory) is caught and a message is printed. Nothing is returned.
Data format:
```mermaid
flowchart TD
A([Start]) --> B[Create three student objects]
B --> C[Add three grades to each]
C --> D[Display each student]
D --> E[Sort by average and print]
E --> F[Save to students.txt]
F --> G[Read students.txt and print the count]
G --> H[Try to read missing.txt and report it]
H --> I[Run six unit tests]
I --> J([Exit])
```
read_students(filename="students.txt")
Returns a list of student objects.
Issue Action
File not found Displays a message and returns an empty list.
Empty line Ignored.
Line with not precisely 5 elements Ignored along with a message.
Unknown student type Ignored with a message.
Non-numeric mark The ValueError is caught and this mark is ignored.
Out-of-range marks add_grades() rejects these.
Marks are stored as floats. So for example, 90 is shown as 90.0 when data is retrieved.
main()
No parameters are passed to, and nothing is returned by, this function. It executes the sample given in the [execution flow](#execution-workflow), using hard coded data.
TestMilestone8 Class
This extends unittest.TestCase and comprises six tests (see [Testing](#testing-and-verification)).
## Installation and Requirements
Python 3.6 or newer is anticipated as f-strings are used. Only Python 3.13.18 has been used. Linux, and therefore a terminal, are also required. No external packages are needed as all imports are from the standard Python library. Project folder write permissions are necessary.
represents the clone URL for this repository.  is the folder generated.
```text
type,name,student_id,extra,grade1;grade2;grade3
Undergraduate,Mahmoud Ahmed,U2002,Electrical Engineering,90;88;86
```
Execution of the script replaces the ‘students.txt’ file in the current folder with the sample data.
Usage
As there is no menu, to manage data teachers should launch Python in the project folder:
```bash
python3 --version
git clone
cd
python3 student_management_system.py
```
Note that executing the module does not cause the sample and/or tests to run.
1. Import the module and open existing data
```bash
python3
```
If there is currently no file, ‘File not found: students.txt’ is shown and an empty list is produced. This is as expected for initial usage.
2. Add a student
```python
from student_management_system import *
students = read_students()
```
For postgraduates, the GraduateStudent class is used: GraduateStudent(name, student_id, program_title). Student IDs are not validated for duplicates. Text-based properties must not include commas.
3. Input marks (numerical values - do not enclose in quotes)
```python
s = UndergraduateStudent("Sara Hassan", "U5005", "Electrical Engineering")
students.append(s)
```
4. Save data
```python
s.add_grades(65)
s.add_grades(72)
```
Note that data must always be loaded (step 1) prior to saving as files are overwritten.
5. Open and display data
```python
save_students(students)
```
6. Order by average
```python
for student in read_students():
student.display_info()
```
7. Finish
```python
for student in grades_sort(students):
print(student.name, student.calculate_average())
```
Unsaved data is lost. Therefore, data should be saved prior to finishing.
Sample Output
Obtained from x86_64 Linux, Python 3.13.18. Initial ‘students.txt’ file did not exist.
```python
exit()
```
Testing and Verification
The Python in-built unittest testing framework is used. Tests and application are defined in the same file.
```text
File not found: students.txt
Students saved successfully.
--- Undergraduate Student ---
Name: Sara Hassan
ID: U5005
Grades: [65.0, 72.0]
Average: 68.5
Letter Grade: B
Major: Electrical Engineering
```
x86_64 Linux, Python 3.13.18, 8th December 2026 was the environment used to obtain the test results below. These are not Raspberry Pi test results.
```bash
python3 -m unittest -v student_management_system
```
OK indicates that all assertions in the 6 tests were successful. However, this does not guarantee that the application is completely error-free. During test execution, it is anticipated that messages such as ‘Invalid grade: -1’ will be shown. This is due to the tests deliberately providing erroneous data.
Automated Testing
Test Test Function Input Expected Output Actual Output Status
T1 test_valid_grades_average Valid marks and mean 70, 80, 90 Marks stored, mean 80 As expected Pass
T2 test_invalid_grades Marks out of range -1, 101 Grade list is empty As expected Pass
T3 test_grade_ranges Extreme values 0, 100 Both marks are stored. Mean is 50 As expected Pass
T4 test_empty_grades No marks - Grade list is [], mean is 0. Grade is N/A As expected Pass
T5 test_read_students Store and open data in a temporary folder One undergraduate and one graduate student Data type, properties and marks maintained As expected Pass
T6 test_missing_file File absent Non-existent file path Empty list As expected Pass
Manual Testing
Each test was conducted once. They are not automated.
Test Test Function Input Expected Output Actual Output Status
M1 Letter grade extremes 70, 69.99, 60, 50, 40, 39.99 A, B, B, C, D, F A, B, B, C, D, F Pass
M2 Sorting Averages of 90, 50, 70, 0 Students ordered 0, 50, 70, 90. Original order unaffected As expected Pass
M3 Empty list sort [] [] [] Pass
M4 General student store and open No marks Student with empty grade list As expected Pass
M5 Store in non-existent directory /no/such/dir/x.txt Error message shown. No crash Error message displayed Pass
M6 File with invalid marks abc;nan;150;75 Only 75 is loaded [75.0] Pass
M7 Text based mark add_grades("80") Message displayed indicating invalidity. Unhandled TypeError Fail
M8 Name containing comma "Ali, Omar". Store and open Data retained Data ignored upon opening Fail
Output from display_info() was not tested. Neither were permission and encoding errors.
Deployment
This is a suggested deployment method which has yet to be tested on Raspberry Pi hardware.
1. Set up the Pi. Install Raspberry Pi OS utilising Raspberry Pi Imager and power on the device.
2. Access the Pi’s desktop terminal or remotely, having enabled SSH:
```text
Ran 6 tests
OK
```
3. Confirm Python is installed:
```bash
ssh @
```
4. Clone the repository onto the Pi, or copy the script from your computer to the Pi using SSH:
```bash
python3 --version
```
The mkdir -p command generates a folder. scp securely copies a file.
5. Navigate to the folder and confirm contents (your clone folder if you cloned):
```bash
ssh @ "mkdir -p ~/student-system"
scp student_management_system.py @:~/student-system/
```
6. Execute tests. These utilise a temporary folder and do not affect your data:
```bash
cd ~/student-system    # change directory
ls -l                  # list files with permissions and sizes
```
7. Execute the sample. Note that this overwrites ‘students.txt’:
```bash
python3 -m unittest -v student_management_system
```
8. Conduct the 4 teacher related tasks detailed in [Usage](#usage-instructions) (steps 1-5), followed by exit().
9. Confirm data is retained. Launch a new process which only opens a file:
```bash
python3 student_management_system.py
```
```bash
python3 -c "from student_management_system import read_students; [s.display_info() for s in read_students()]"
```
The student added in step 8 should be visible. Avoid using step 7 for this as it overwrites data. For more rigorous confirmation, execute sudo reboot. Then re-connect and go to the folder. Repeat the previous command.
Limitations and Improvements
Limitation Improvement
Lack of menu Include textual menu for the 4 teacher related tasks.
Text based mark causes TypeError Validate and convert data for comparison.
Commas in text properties corrupt data Use csv module.
Data overwrite Occur both for the sample and for user data. Isolate sample data from real data.
Duplicate student IDs Permitted. Validate IDs prior to adding.
No amend or remove functionality Introduce this.
read_students() only manages file absence Also cater for permission and encoding errors.
Application and tests in single file Transfer tests to test_student_management_system.py.

## Conclusion

This project has developed a basic student database. It includes inheritance, encapsulation of marks, letter grade allocation and sorting via Selection Sort. Data can also be stored in text files. Six automated tests successfully run on x86_64 Linux. Key areas for further development are to introduce a menu, improve data validation and to test on a Raspberry Pi.