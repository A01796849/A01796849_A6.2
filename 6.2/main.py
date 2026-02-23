"""
Console interface for the Reservation System.
Req: Console Input/Output.
Run from project root: python main.py
"""
import os

from src.hotel import HotelManager
from src.customer import CustomerManager
from src.reservation import ReservationManager


def main():
    """Simple menu-driven console (data dir = data/)."""
    data_dir = os.path.join(os.path.dirname(__file__), "data")
    hotel_mgr = HotelManager(data_dir=data_dir)
    customer_mgr = CustomerManager(data_dir=data_dir)
    reservation_mgr = ReservationManager(data_dir=data_dir)

    while True:
        print("\n--- Reservation System ---")
        print("1. Create Hotel    2. Delete Hotel    3. Display Hotel")
        print("4. Modify Hotel    5. Reserve Room    6. Cancel Room")
        print("7. Create Customer 8. Delete Customer 9. Display Customer")
        print("10. Modify Customer 11. Create Reservation 12. Cancel Reservation")
        print("0. Exit")
        try:
            opt = input("Option: ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if opt == "0":
            break
        if opt == "1":
            hid = input("Hotel id: ").strip()
            name = input("Name: ").strip()
            hotel_mgr.create_hotel(hid, name, {})
        elif opt == "2":
            hotel_mgr.delete_hotel(input("Hotel id: ").strip())
        elif opt == "3":
            hotel_mgr.display_hotel(input("Hotel id: ").strip())
        elif opt == "4":
            hid = input("Hotel id: ").strip()
            name = input("New name (or Enter to keep): ").strip()
            hotel_mgr.modify_hotel(hid, name=name if name else None)
        elif opt == "5":
            hotel_mgr.reserve_room(
                input("Hotel id: ").strip(),
                input("Room id: ").strip(),
            )
        elif opt == "6":
            hotel_mgr.cancel_reservation_room(
                input("Hotel id: ").strip(),
                input("Room id: ").strip(),
            )
        elif opt == "7":
            cid = input("Customer id: ").strip()
            name = input("Name: ").strip()
            email = input("Email: ").strip()
            customer_mgr.create_customer(cid, name, email or None)
        elif opt == "8":
            customer_mgr.delete_customer(input("Customer id: ").strip())
        elif opt == "9":
            customer_mgr.display_customer(input("Customer id: ").strip())
        elif opt == "10":
            cid = input("Customer id: ").strip()
            name = input("New name (or Enter to keep): ").strip()
            email = input("New email (or Enter to keep): ").strip()
            customer_mgr.modify_customer(
                cid,
                name=name if name else None,
                email=email if email else None,
            )
        elif opt == "11":
            rid = input("Reservation id: ").strip()
            cid = input("Customer id: ").strip()
            hid = input("Hotel id: ").strip()
            room = input("Room id (optional): ").strip() or None
            reservation_mgr.create_reservation(rid, cid, hid, room_id=room)
        elif opt == "12":
            reservation_mgr.cancel_reservation(input("Reservation id: ").strip())
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
