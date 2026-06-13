# School Management System (OOP Practice)

Hey, if you're here, welcome. This isn't some fancy production app or a portfolio showpiece. This is just me sitting down and practicing Object Oriented Programming in Python because I genuinely wanted to get better at it.

## What is this about

So I'm on a journey right now. I'm working towards strengthening my foundations in Machine Learning, AI, and Deep Learning. And before I dive deeper into all of that, I realized I needed to go back and make sure my Python fundamentals are rock solid. Not just "I know the syntax" kind of solid, but "I can actually think in objects and design things properly" kind of solid.

This project is the result of that. A simple School Management System where you can register students, register teachers, add grades, and look up details. Nothing groundbreaking. But the whole point was never to build something complex. The point was to actually use all four pillars of OOP in a real working project and feel confident about them.

## What I practiced here

All four pillars of Object Oriented Programming, properly implemented and not just read about in a textbook.

**Encapsulation** is there in how the data is structured and managed within classes. Each class handles its own registration logic, its own validation, its own data. Nothing is floating around loosely.

**Abstraction** is implemented through the abstract base class `person`. It defines a contract that says hey, if you're a person in this system, you must have a `get_roles()`, a `register()`, and a `show_details()` method. The outside world doesn't need to know how each one works internally. It just knows the interface.

**Inheritance** is used because both `student` and `teacher` inherit from `person`. They share the common structure and the `validate_email` static method, but each one implements things in their own way.

**Polymorphism** shows up naturally here. Both `student` and `teacher` have the same method names like `register()` and `show_details()`, but they behave differently depending on which object you call them on. Same method name, different behavior. That's polymorphism.

## Why OOP and not just functions

Honestly, this entire project could have been written with plain functions. No classes, no inheritance, just straight procedural code. And it would have worked perfectly fine. But that wasn't the point. I specifically chose to write this in an OOP style because I wanted to practice thinking in objects. I wanted to get comfortable with how classes interact, how inheritance flows, how abstract methods enforce structure. This was a deliberate choice to strengthen my OOP muscle.

## How it works

When you run `main.py`, you get a simple menu in the terminal. You pick a number between 1 and 5.

Press 1 and you register a new student with their name, roll number, age, and email. Press 2 and you do the same for a teacher, but with their ID number and subject instead. Press 3 to add grades for a student by their roll number, up to 5 subjects. Press 4 to look up a student's details including their grades and average. Press 5 to look up a teacher's details.

All the data gets saved to a JSON file called `school_data.json` so it persists between runs. Nothing fancy, just file based storage using Python's built in `json` and `pathlib` modules.

## The timeline

I started this on 11th June 2025 and finished it on 14th June 2025. It's 5 AM right now as I'm wrapping this up. I was coding through the night, yesterday night into today morning. It took longer than expected because I wasn't just trying to get it done, I was going in depth. Understanding why things work the way they do, not just how.

For the next couple of days I'll quietly revise everything, go through the code again, make sure it all sits properly in my head. And then I move on to the next thing.

## Where I am right now

Python revision is done. All the core concepts, data structures, functions, file handling, OOP, everything has been covered and practiced. This was the final piece of that puzzle. From here, the path goes forward into the ML and AI side of things. But the foundation is set now, and that's what matters.

## Tech used

Python 3, with `json` for data storage, `abc` module for abstract base classes, and `pathlib` for file path handling. Nothing external, no pip installs, just the standard library.

---

This was a practice project. It's not perfect, it's not meant to be. It's just honest work towards getting better.
