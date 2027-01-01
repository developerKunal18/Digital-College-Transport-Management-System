from services.storage import initialize_storage
from services.transport_manager import TransportManager


def display_buses(manager):
    if not manager.buses:
        print("No buses registered.")
        return

    for bus in manager.buses:
        occupied = len(
            manager.active_bus_allocations(bus["id"])
        )

        print(
            f"ID: {bus['id']} | "
            f"Bus: {bus['registration_number']} | "
            f"Capacity: {bus['capacity']} | "
            f"Occupied: {occupied} | "
            f"Available: {bus['capacity'] - occupied}"
        )


def display_students(manager):
    if not manager.students:
        print("No students registered.")
        return

    for student in manager.students:
        print(
            f"ID: {student['id']} | "
            f"Name: {student['name']} | "
            f"Roll: {student['roll_number']} | "
            f"Department: {student['department']} | "
            f"Year: {student['year']}"
        )


def display_drivers(manager):
    if not manager.drivers:
        print("No drivers registered.")
        return

    for driver in manager.drivers:
        print(
            f"ID: {driver['id']} | "
            f"Name: {driver['name']} | "
            f"Phone: {driver['phone']} | "
            f"License: {driver['license_number']}"
        )


def display_routes(manager):
    if not manager.routes:
        print("No routes registered.")
        return

    for route in manager.routes:
        print(
            f"ID: {route['id']} | "
            f"Name: {route['name']} | "
            f"{route['source']} to {route['destination']} | "
            f"Fee: Rs. {route['fee']:.2f}"
        )


def show_menu():
    print("\n========== COLLEGE TRANSPORT MANAGEMENT ==========")
    print("1. Register Bus")
    print("2. Register Driver")
    print("3. Add Route")
    print("4. Register Student")
    print("5. Allocate Bus to Student")
    print("6. Transfer Student to Another Bus")
    print("7. Cancel Student Allocation")
    print("8. Record Transport Fee Payment")
    print("9. View All Buses")
    print("10. View All Students")
    print("11. View All Drivers")
    print("12. View All Routes")
    print("13. View Students in a Bus")
    print("14. View Student Payment History")
    print("15. Transport Dashboard")
    print("16. Export Transport Report")
    print("0. Exit")
    print("==================================================")


def main():
    initialize_storage()
    manager = TransportManager()

    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()

        try:

            if choice == "1":
                registration = input("Bus registration number: ")
                capacity = input("Total seat capacity: ")

                bus = manager.add_bus(
                    registration, capacity
                )

                print(f"Bus registered. ID: {bus['id']}")

            elif choice == "2":
                name = input("Driver name: ")
                phone = input("Phone number: ")
                license_number = input("License number: ")

                driver = manager.add_driver(
                    name, phone, license_number
                )

                print(f"Driver registered. ID: {driver['id']}")

            elif choice == "3":
                name = input("Route name: ")
                source = input("Source: ")
                destination = input("Destination: ")
                fee = input("Transport fee: ")

                route = manager.add_route(
                    name, source, destination, fee
                )

                print(f"Route added. ID: {route['id']}")

            elif choice == "4":
                name = input("Student name: ")
                roll = input("Roll number: ")
                department = input("Department: ")
                year = input("Academic year: ")

                student = manager.add_student(
                    name, roll, department, year
                )

                print(f"Student registered. ID: {student['id']}")

            elif choice == "5":
                display_students(manager)
                display_buses(manager)
                display_drivers(manager)
                display_routes(manager)

                student_id = int(input("Student ID: "))
                bus_id = int(input("Bus ID: "))
                driver_id = int(input("Driver ID: "))
                route_id = int(input("Route ID: "))

                allocation = manager.allocate_bus(
                    student_id,
                    bus_id,
                    driver_id,
                    route_id
                )

                print(
                    f"Allocation successful. "
                    f"ID: {allocation['id']}"
                )

            elif choice == "6":
                display_students(manager)
                display_buses(manager)

                student_id = int(input("Student ID: "))
                bus_id = int(input("New bus ID: "))

                manager.transfer_student(student_id, bus_id)
                print("Student transferred successfully.")

            elif choice == "7":
                student_id = int(input("Student ID: "))

                manager.remove_allocation(student_id)
                print("Allocation cancelled.")

            elif choice == "8":
                display_students(manager)

                student_id = int(input("Student ID: "))
                amount = input("Payment amount: ")
                description = input("Payment description: ")

                payment = manager.record_payment(
                    student_id, amount, description
                )

                print(
                    f"Payment recorded. Receipt ID: "
                    f"{payment['id']}"
                )

            elif choice == "9":
                display_buses(manager)

            elif choice == "10":
                display_students(manager)

            elif choice == "11":
                display_drivers(manager)

            elif choice == "12":
                display_routes(manager)

            elif choice == "13":
                display_buses(manager)
                bus_id = int(input("Enter bus ID: "))

                students = manager.get_bus_students(bus_id)
                display_students_list = students

                if not display_students_list:
                    print("No students allocated to this bus.")
                else:
                    for student in display_students_list:
                        print(
                            f"{student['name']} | "
                            f"{student['roll_number']} | "
                            f"{student['department']}"
                        )

            elif choice == "14":
                student_id = int(input("Student ID: "))

                payments = manager.get_student_payments(
                    student_id
                )

                if not payments:
                    print("No payment records found.")
                else:
                    for payment in payments:
                        print(
                            f"Receipt: {payment['id']} | "
                            f"Amount: Rs. {payment['amount']:.2f} | "
                            f"Description: {payment['description']} | "
                            f"Date: {payment['payment_date']}"
                        )

            elif choice == "15":
                dashboard = manager.get_dashboard()

                print("\nTRANSPORT DASHBOARD")

                for key, value in dashboard.items():
                    print(
                        f"{key.replace('_', ' ').title()}: {value}"
                    )

            elif choice == "16":
                path = manager.export_transport_report()
                print(f"Report exported: {path}")

            elif choice == "0":
                print("Thank you for using College Transport Management.")
                break

            else:
                print("Invalid choice. Try again.")

        except (ValueError, KeyError, TypeError) as error:
            print(f"Error: {error}")

        except OSError as error:
            print(f"File operation error: {error}")


if __name__ == "__main__":
    main()
