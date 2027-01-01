import csv
from pathlib import Path
from datetime import datetime

from services.storage import load_data, save_data, next_id


class TransportManager:

    def __init__(self):
        self.buses = load_data("buses")
        self.drivers = load_data("drivers")
        self.routes = load_data("routes")
        self.students = load_data("students")
        self.allocations = load_data("allocations")
        self.payments = load_data("payments")

    def save_all(self):
        save_data("buses", self.buses)
        save_data("drivers", self.drivers)
        save_data("routes", self.routes)
        save_data("students", self.students)
        save_data("allocations", self.allocations)
        save_data("payments", self.payments)

    @staticmethod
    def required_text(value, field):
        value = value.strip()

        if not value:
            raise ValueError(f"{field} is required.")

        return value

    @staticmethod
    def positive_integer(value, field):
        try:
            number = int(value)
        except (ValueError, TypeError):
            raise ValueError(f"{field} must be a whole number.")

        if number <= 0:
            raise ValueError(f"{field} must be greater than zero.")

        return number

    @staticmethod
    def positive_amount(value, field):
        try:
            amount = round(float(value), 2)
        except (ValueError, TypeError):
            raise ValueError(f"{field} must be a valid amount.")

        if amount <= 0:
            raise ValueError(f"{field} must be greater than zero.")

        return amount

    def find_record(self, records, record_id):
        return next(
            (
                record for record in records
                if record["id"] == record_id
            ),
            None
        )

    def active_allocation(self, student_id):
        return next(
            (
                allocation for allocation in self.allocations
                if allocation["student_id"] == student_id
                and allocation["status"] == "Active"
            ),
            None
        )

    def active_bus_allocations(self, bus_id):
        return [
            allocation for allocation in self.allocations
            if allocation["bus_id"] == bus_id
            and allocation["status"] == "Active"
        ]

    def add_bus(self, registration_number, capacity):
        registration_number = self.required_text(
            registration_number, "Registration number"
        ).upper()

        if any(
            bus["registration_number"] == registration_number
            for bus in self.buses
        ):
            raise ValueError("Bus registration already exists.")

        capacity = self.positive_integer(
            capacity, "Bus capacity"
        )

        bus = {
            "id": next_id(self.buses),
            "registration_number": registration_number,
            "capacity": capacity,
            "created_at": datetime.now().isoformat(
                timespec="seconds"
            )
        }

        self.buses.append(bus)
        self.save_all()

        return bus

    def add_driver(self, name, phone, license_number):
        name = self.required_text(name, "Driver name")
        phone = self.required_text(phone, "Phone number")
        license_number = self.required_text(
            license_number, "License number"
        ).upper()

        if any(
            driver["license_number"] == license_number
            for driver in self.drivers
        ):
            raise ValueError("License number already registered.")

        driver = {
            "id": next_id(self.drivers),
            "name": name,
            "phone": phone,
            "license_number": license_number,
            "created_at": datetime.now().isoformat(
                timespec="seconds"
            )
        }

        self.drivers.append(driver)
        self.save_all()

        return driver

    def add_route(self, route_name, source, destination, fee):
        route_name = self.required_text(route_name, "Route name")
        source = self.required_text(source, "Source")
        destination = self.required_text(
            destination, "Destination"
        )

        if source.casefold() == destination.casefold():
            raise ValueError(
                "Source and destination must be different."
            )

        if any(
            route["name"].casefold() == route_name.casefold()
            for route in self.routes
        ):
            raise ValueError("Route name already exists.")

        fee = self.positive_amount(fee, "Transport fee")

        route = {
            "id": next_id(self.routes),
            "name": route_name,
            "source": source,
            "destination": destination,
            "fee": fee
        }

        self.routes.append(route)
        self.save_all()

        return route

    def add_student(self, name, roll_number, department, year):
        name = self.required_text(name, "Student name")
        roll_number = self.required_text(
            roll_number, "Roll number"
        ).upper()
        department = self.required_text(
            department, "Department"
        )
        year = self.required_text(year, "Academic year")

        if any(
            student["roll_number"] == roll_number
            for student in self.students
        ):
            raise ValueError("Roll number already registered.")

        student = {
            "id": next_id(self.students),
            "name": name,
            "roll_number": roll_number,
            "department": department,
            "year": year,
            "created_at": datetime.now().isoformat(
                timespec="seconds"
            )
        }

        self.students.append(student)
        self.save_all()

        return student

    def allocate_bus(self, student_id, bus_id, driver_id, route_id):
        student = self.find_record(self.students, student_id)
        bus = self.find_record(self.buses, bus_id)
        driver = self.find_record(self.drivers, driver_id)
        route = self.find_record(self.routes, route_id)

        if not student:
            raise ValueError("Student not found.")

        if not bus:
            raise ValueError("Bus not found.")

        if not driver:
            raise ValueError("Driver not found.")

        if not route:
            raise ValueError("Route not found.")

        if self.active_allocation(student_id):
            raise ValueError(
                "Student already has an active bus allocation."
            )

        current_count = len(
            self.active_bus_allocations(bus_id)
        )

        if current_count >= bus["capacity"]:
            raise ValueError("Bus has reached its seat capacity.")

        allocation = {
            "id": next_id(self.allocations),
            "student_id": student_id,
            "bus_id": bus_id,
            "driver_id": driver_id,
            "route_id": route_id,
            "status": "Active",
            "allocated_at": datetime.now().isoformat(
                timespec="seconds"
            )
        }

        self.allocations.append(allocation)
        self.save_all()

        return allocation

    def transfer_student(self, student_id, new_bus_id):
        allocation = self.active_allocation(student_id)

        if not allocation:
            raise ValueError(
                "Student does not have an active allocation."
            )

        new_bus = self.find_record(self.buses, new_bus_id)

        if not new_bus:
            raise ValueError("New bus not found.")

        if allocation["bus_id"] == new_bus_id:
            raise ValueError("Student is already allocated to this bus.")

        if len(self.active_bus_allocations(new_bus_id)) >= new_bus["capacity"]:
            raise ValueError("New bus has reached its capacity.")

        allocation["bus_id"] = new_bus_id
        allocation["allocated_at"] = datetime.now().isoformat(
            timespec="seconds"
        )

        self.save_all()

        return allocation

    def remove_allocation(self, student_id):
        allocation = self.active_allocation(student_id)

        if not allocation:
            raise ValueError("No active allocation found.")

        allocation["status"] = "Cancelled"
        allocation["cancelled_at"] = datetime.now().isoformat(
            timespec="seconds"
        )

        self.save_all()

        return allocation

    def record_payment(self, student_id, amount, description):
        student = self.find_record(self.students, student_id)

        if not student:
            raise ValueError("Student not found.")

        allocation = self.active_allocation(student_id)

        if not allocation:
            raise ValueError(
                "Student has no active transport allocation."
            )

        amount = self.positive_amount(amount, "Payment amount")
        description = self.required_text(
            description, "Payment description"
        )

        route = self.find_record(
            self.routes, allocation["route_id"]
        )

        payment = {
            "id": next_id(self.payments),
            "student_id": student_id,
            "amount": amount,
            "description": description,
            "payment_date": datetime.now().isoformat(
                timespec="seconds"
            )
        }

        self.payments.append(payment)
        self.save_all()

        return payment

    def get_student_payments(self, student_id):
        return [
            payment for payment in self.payments
            if payment["student_id"] == student_id
        ]

    def get_bus_students(self, bus_id):
        bus = self.find_record(self.buses, bus_id)

        if not bus:
            raise ValueError("Bus not found.")

        result = []

        for allocation in self.active_bus_allocations(bus_id):
            student = self.find_record(
                self.students, allocation["student_id"]
            )

            if student:
                result.append(student)

        return result

    def get_dashboard(self):
        active_allocations = [
            allocation for allocation in self.allocations
            if allocation["status"] == "Active"
        ]

        total_capacity = sum(
            bus["capacity"] for bus in self.buses
        )

        total_collected = sum(
            payment["amount"] for payment in self.payments
        )

        return {
            "total_buses": len(self.buses),
            "total_drivers": len(self.drivers),
            "total_routes": len(self.routes),
            "total_students": len(self.students),
            "active_allocations": len(active_allocations),
            "available_seats": total_capacity - len(active_allocations),
            "total_payment_transactions": len(self.payments),
            "total_fees_collected": round(total_collected, 2)
        }

    def export_transport_report(self):
        export_dir = (
            Path(__file__).resolve().parent.parent / "exports"
        )
        export_dir.mkdir(parents=True, exist_ok=True)

        file_path = export_dir / "transport_report.csv"

        with file_path.open(
            "w", newline="", encoding="utf-8-sig"
        ) as file:

            writer = csv.writer(file)

            writer.writerow([
                "Student ID",
                "Student Name",
                "Roll Number",
                "Department",
                "Bus Registration",
                "Route",
                "Allocation Status"
            ])

            for allocation in self.allocations:
                student = self.find_record(
                    self.students, allocation["student_id"]
                )
                bus = self.find_record(
                    self.buses, allocation["bus_id"]
                )
                route = self.find_record(
                    self.routes, allocation["route_id"]
                )

                if student and bus and route:
                    writer.writerow([
                        student["id"],
                        student["name"],
                        student["roll_number"],
                        student["department"],
                        bus["registration_number"],
                        route["name"],
                        allocation["status"]
                    ])

        return file_path
