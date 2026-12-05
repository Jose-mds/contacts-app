# Contacts App

## Project Overview

This project is a Python-based contact management application. It allows users to store, search, update, sort and remove contact information.

The application was developed as part of the Algorithms and Data Structures coursework.

## Features

- Add new contacts with a name, phone number, email and address.
- Find contacts using their name.
- Update existing contact details.
- Remove contacts.
- Display all contacts in alphabetical order.
- Search for contacts using the beginning of their name.
- Search for contacts using a full or partial phone number.
- Validate contact names and phone numbers.
- Prevent duplicate contact names.

## Data Structures and Algorithms

The project uses a custom Hash Map with separate chaining to store contacts. This allows efficient average-case searching, adding and removing.

It also includes:

- Merge Sort for sorting contacts alphabetically.
- Bubble Sort for comparing sorting algorithms.
- Binary Search using a lower-bound function to support name-prefix searches.

## Project Files

| File | Purpose |
|---|---|
| `main.py` | Runs the interactive application menu. |
| `contact.py` | Defines contacts and validates information. |
| `hashmap.py` | Implements the custom Hash Map. |
| `sorting.py` | Contains sorting and searching algorithms. |
| `contact_book.py` | Manages the contact collection. |
| `test_contacts.py` | Contains automated tests. |
| `performance_test.py` | Compares the execution times of Merge Sort and Bubble Sort. |

## How to Run

1. Make sure Python is installed.
2. Open a terminal in the project folder.
3. Run the application:

```bash
python main.py
```

## Running the Tests

Install pytest if it is not already installed:

```bash
python -m pip install pytest
```

Run the tests:

```bash
python -m pytest -v
```

The project currently has 15 automated tests.


## Running the Performance Comparison

To compare the performance of Merge Sort and Bubble Sort, run:

```bash
python performance_test.py
```

The program tests different dataset sizes and displays the average execution time of each sorting algorithm.


## Current Status

The application supports the main contact management features, and all 15 automated tests are passing.
