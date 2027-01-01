# Digital College Transport Management System

## Overview

A Python-based command-line application designed to manage
college transportation operations.

The system manages buses, drivers, routes, students,
transport allocations, and fee payment records.

## Technologies

- Python
- JSON
- CSV
- Object-Oriented Programming
- File Handling
- Datetime Module

## Features

1. Bus registration
2. Driver registration
3. Route management
4. Student registration
5. Bus allocation
6. Seat capacity validation
7. Student bus transfer
8. Allocation cancellation
9. Transport fee payment recording
10. Student payment history
11. Bus-wise student lists
12. Transport dashboard
13. CSV report generation

## Installation

Clone the repository:

    git clone YOUR_REPOSITORY_URL

Navigate into the project:

    cd College_Transport_Management

Create virtual environment:

    python -m venv venv

Activate virtual environment on Windows:

    venv\Scripts\activate

Install requirements:

    pip install -r requirements.txt

## Run

    python main.py

## Example Workflow

1. Register a bus with 40 seats.
2. Register a driver.
3. Create a college transport route.
4. Register a student.
5. Allocate the student to the bus.
6. Record the transport fee payment.
7. View students assigned to the bus.
8. Transfer a student to another bus if required.
9. Generate the transport report.

## Validation

- Bus registration numbers must be unique.
- Driver license numbers must be unique.
- Student roll numbers must be unique.
- Students cannot have multiple active allocations.
- Bus capacity cannot be exceeded.
- Payment amounts must be positive.
- Only active allocations can be transferred or cancelled.

## Future Improvements

- Django web application
- MySQL database integration
- Online transport fee payment
- QR-based student identification
- GPS bus tracking
- Parent notifications
- Driver attendance management
- PDF payment receipts
- Role-based access control
