# College Peer Help Desk

A simple **Python and MySQL mini project** that helps students learn
from one another by making it easier to ask academic questions, find
classmates who can help, and track whether doubts have been resolved.

## About the Project

Students often struggle with a topic but may not know which classmate
understands it well. The College Peer Help Desk provides a shared place
where students can post their doubts and other students can volunteer to
help.

The application uses **Python** for the program logic and menu-based
interaction, while **MySQL** stores student details, subjects,
questions, volunteering records, and ratings.

## Objectives

-   Provide a simple platform for students to ask academic questions.
-   Allow students to volunteer and help others in subjects they
    understand.
-   Organize questions by subject or category.
-   Track whether a question is solved or still unsolved.
-   Collect ratings so helpful students can be recognized.

## Features

### 1. Student Registration and Login

Students can create an account using their name, class, email address,
and password, then log in to use the system.

### 2. Post a Problem

A logged-in student can submit a problem with a title, description, and
subject/category.

### 3. Search Problems

Students can search existing questions using keywords or subject names.

### 4. Volunteer to Help

Students can browse unsolved questions and offer help by leaving a short
message.

### 5. Problem Tracking

Students can view the questions they have posted and the questions they
have volunteered to help with, along with their current status.

### 6. Rating System

After a question is solved, the student who posted it can rate the
helper from **1 to 5 stars**.

### 7. Top Helpers

The system displays helpful students based on their average ratings.

## Technology Stack

  Technology                       Purpose
  -------------------------------- --------------------------------------------
  Python 3.x                       Application logic and menu-based interface
  MySQL Server                     Permanent storage of application data
  `mysql-connector-python`         Connects the Python application to MySQL
  VS Code or another code editor   Writing and running the project

## Database Design

The project uses five database tables to keep information organized:

  -----------------------------------------------------------------------
  Table                               Description
  ----------------------------------- -----------------------------------
  `students`                          Stores student names, classes,
                                      email addresses, and passwords

  `categories`                        Stores subject/category names such
                                      as Mathematics, Science, and
                                      Computer Science

  `problems`                          Stores problem titles,
                                      descriptions, subjects, and
                                      solved/unsolved status

  `volunteers`                        Records which students have offered
                                      to help with which problems

  `ratings`                           Stores ratings (1--5) and feedback
                                      given to helpers after a problem is
                                      solved
  -----------------------------------------------------------------------

The tables are related so that each problem can be associated with the
student who posted it and the subject it belongs to. Volunteer and
rating records connect students with the problems they help solve.

## How the Application Works

1.  A student opens the program.
2.  A new student registers, or an existing student logs in.
3.  The student can post a question by entering its title, description,
    and subject.
4.  Other students search for questions they can help with.
5.  A student volunteers by leaving a message.
6.  The student who posted the question receives help outside the
    application, such as in person, by call, or through chat.
7.  Once the doubt is cleared, the question is marked as **Solved**.
8.  The student who posted it rates the helper.
9.  The Top Helpers list reflects the ratings received.

## Prerequisites

Before running the project, make sure you have:

-   Python 3.x installed.
-   MySQL Server installed and running.
-   `pip` available for installing Python packages.
-   The project source code and its database setup SQL file, if
    provided.

## Installation and Setup

### 1. Clone the repository

``` bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd <YOUR_REPOSITORY_FOLDER>
```

### 2. Install the Python dependency

``` bash
pip install mysql-connector-python
```

### 3. Set up the MySQL database

1.  Open MySQL Workbench or your preferred MySQL client.
2.  Create the database required by the project.
3.  Run the SQL setup script included in the repository, if one is
    provided.
4.  Make sure the five tables listed in the Database Design section are
    created.

> If the repository does not contain a database setup script, create the
> database and tables according to the project's database design before
> running the application.

### 4. Configure the database connection

Open the database connection section in the Python source code and enter
your local MySQL settings, such as the host, username, password, and
database name.

**Important:** Do not upload real database passwords or other
credentials to GitHub. Use local configuration or environment variables
for sensitive values.

### 5. Run the application

Run the Python file that contains the program's main menu. For example,
if the entry-point file is named `main.py`:

``` bash
python main.py
```

If your main Python file has a different name, replace `main.py` with
that filename.

## Current Limitations

-   The current version uses a text-based menu rather than a graphical
    interface or website.
-   Passwords are stored as plain text in the version described in the
    project report; this is not secure for real-world use.
-   The application is designed to run on one computer at a time.
-   There is no built-in chat feature, so students communicate outside
    the application.

**Security note:** This project is intended as a learning mini project.
Before using it with real student information, implement secure password
hashing, protect database credentials, and review access controls.

## Future Enhancements

The project can be extended with:

-   A graphical interface using Tkinter or PyQt.
-   A web application using Flask or Django.
-   An Android or iOS application.
-   Secure password hashing and stronger data protection.
-   In-app messaging between students.
-   Image and file uploads for questions.
-   Teacher access to monitor unanswered questions.
-   Email or app notifications when someone volunteers.
-   Badges and rewards for active helpers.
-   AI-based subject classification and helper suggestions.

## Project Purpose

This mini project demonstrates how Python programming and MySQL database
management can work together to solve a practical problem. It encourages
peer learning, teamwork, and knowledge sharing among students.

## Contributing

This is an educational mini project. Suggestions, improvements, and
contributions are welcome. If you make changes, test them locally before
submitting a pull request.

## License

No license has been specified for this project. Please add a license if
you intend to allow others to use, modify, or distribute the code.
