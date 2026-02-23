"""
Reservation abstraction and persistence.
Req 1: Reservation class.
Req 2: Create Reservation (Customer, Hotel), Cancel Reservation.
"""
import os
from src.storage import load_json, save_json


class Reservation:
    """Represents a reservation (customer + hotel)."""

    STATUS_ACTIVE = "active"
    STATUS_CANCELLED = "cancelled"

    def __init__(  # pylint: disable=too-many-arguments,too-many-positional-arguments
        self, reservation_id, customer_id, hotel_id, room_id=None, status=None
    ):
        self.reservation_id = reservation_id
        self.customer_id = customer_id
        self.hotel_id = hotel_id
        self.room_id = room_id
        self.status = status if status is not None else self.STATUS_ACTIVE

    def to_dict(self):
        """Serialize to dict for JSON storage."""
        return {
            "id": self.reservation_id,
            "customer_id": self.customer_id,
            "hotel_id": self.hotel_id,
            "room_id": self.room_id,
            "status": self.status,
        }

    @classmethod
    def from_dict(cls, data):
        """Create Reservation from dict (e.g. loaded from JSON)."""
        if not isinstance(data, dict):
            return None
        rid = data.get("id")
        cid = data.get("customer_id")
        hid = data.get("hotel_id")
        if rid is None or cid is None or hid is None:
            return None
        return cls(
            rid, cid, hid,
            room_id=data.get("room_id"),
            status=data.get("status", cls.STATUS_ACTIVE),
        )

    def __repr__(self):
        return (
            f"Reservation(id={self.reservation_id}, "
            f"customer={self.customer_id}, hotel={self.hotel_id})"
        )


class ReservationManager:
    """Manages reservation persistence and operations (Req 2)."""

    def __init__(self, data_dir="data"):
        self.data_dir = data_dir
        self._reservations = self._load()

    def _get_filepath(self):
        return os.path.join(self.data_dir, "reservations.json")

    def _load(self):
        data = load_json(self._get_filepath(), default=[])
        result = []
        for item in data:
            if isinstance(item, dict):
                res = Reservation.from_dict(item)
                if res is not None:
                    result.append(res)
            else:
                print(f"[Error] Invalid reservation record (expected dict): {type(item)}")
        return result

    def _save(self):
        data = [r.to_dict() for r in self._reservations]
        return save_json(self._get_filepath(), data)

    def create_reservation(self, reservation_id, customer_id, hotel_id,
                           room_id=None):
        """
        Create a reservation (Customer, Hotel). Optionally specify room_id.
        """
        if any(r.reservation_id == reservation_id for r in self._reservations):
            print(f"[Error] Reservation with id '{reservation_id}' already exists.")
            return False
        res = Reservation(reservation_id, customer_id, hotel_id, room_id)
        self._reservations.append(res)
        return self._save()

    def cancel_reservation(self, reservation_id):
        """Cancel a reservation by id."""
        for r in self._reservations:
            if r.reservation_id == reservation_id:
                r.status = Reservation.STATUS_CANCELLED
                return self._save()
        print(f"[Error] Reservation '{reservation_id}' not found.")
        return False

    def get_reservation(self, reservation_id):
        """Return Reservation instance or None."""
        for r in self._reservations:
            if r.reservation_id == reservation_id:
                return r
        return None
