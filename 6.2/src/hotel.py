"""
Hotel abstraction and persistence.
Req 1: Hotel class.
Req 2: Create, Delete, Display, Modify, Reserve Room, Cancel Reservation.
"""
import os
from src.storage import load_json, save_json


class Hotel:
    """Represents a hotel in the reservation system."""

    def __init__(self, hotel_id, name, rooms=None):
        self.hotel_id = hotel_id
        self.name = name
        self.rooms = dict(rooms) if rooms is not None else {}

    def to_dict(self):
        """Serialize to dict for JSON storage."""
        return {
            "id": self.hotel_id,
            "name": self.name,
            "rooms": self.rooms,
        }

    @classmethod
    def from_dict(cls, data):
        """Create Hotel from dict (e.g. loaded from JSON)."""
        if not isinstance(data, dict):
            return None
        hid = data.get("id")
        name = data.get("name")
        if hid is None or name is None:
            return None
        rooms = data.get("rooms")
        if rooms is not None and not isinstance(rooms, dict):
            rooms = {}
        return cls(hid, name, rooms)

    def __repr__(self):
        return f"Hotel(id={self.hotel_id}, name={self.name})"


class HotelManager:
    """Manages hotel persistence and operations (Req 2)."""

    def __init__(self, data_dir="data"):
        self.data_dir = data_dir
        self._hotels = self._load()

    def _get_filepath(self):
        return os.path.join(self.data_dir, "hotels.json")

    def _load(self):
        data = load_json(self._get_filepath(), default=[])
        result = []
        for item in data:
            if isinstance(item, dict):
                hotel = Hotel.from_dict(item)
                if hotel is not None:
                    result.append(hotel)
            else:
                print(f"[Error] Invalid hotel record (expected dict): {type(item)}")
        return result

    def _save(self):
        data = [h.to_dict() for h in self._hotels]
        return save_json(self._get_filepath(), data)

    def create_hotel(self, hotel_id, name, rooms=None):
        """Create a new hotel."""
        if any(h.hotel_id == hotel_id for h in self._hotels):
            print(f"[Error] Hotel with id '{hotel_id}' already exists.")
            return False
        hotel = Hotel(hotel_id, name, rooms)
        self._hotels.append(hotel)
        return self._save()

    def delete_hotel(self, hotel_id):
        """Delete a hotel by id."""
        for i, h in enumerate(self._hotels):
            if h.hotel_id == hotel_id:
                self._hotels.pop(i)
                return self._save()
        print(f"[Error] Hotel '{hotel_id}' not found.")
        return False

    def display_hotel(self, hotel_id):
        """Display hotel information."""
        for h in self._hotels:
            if h.hotel_id == hotel_id:
                print(f"Hotel: {h.name} (id={h.hotel_id})")
                print(f"  Rooms: {h.rooms}")
                return True
        print(f"[Error] Hotel '{hotel_id}' not found.")
        return False

    def get_hotel(self, hotel_id):
        """Return Hotel instance or None."""
        for h in self._hotels:
            if h.hotel_id == hotel_id:
                return h
        return None

    def modify_hotel(self, hotel_id, name=None, rooms=None):
        """Modify hotel information."""
        hotel = self.get_hotel(hotel_id)
        if hotel is None:
            print(f"[Error] Hotel '{hotel_id}' not found.")
            return False
        if name is not None:
            hotel.name = name
        if rooms is not None:
            hotel.rooms = dict(rooms)
        return self._save()

    def reserve_room(self, hotel_id, room_id):
        """
        Mark a room as reserved. Returns True if successful.
        (Creating the reservation record is done by ReservationManager.)
        """
        hotel = self.get_hotel(hotel_id)
        if hotel is None:
            print(f"[Error] Hotel '{hotel_id}' not found.")
            return False
        if hotel.rooms.get(room_id) is True:
            print(f"[Error] Room '{room_id}' in hotel '{hotel_id}' already reserved.")
            return False
        hotel.rooms[room_id] = True
        return self._save()

    def cancel_reservation_room(self, hotel_id, room_id):
        """Mark a room as free (cancel reservation for that room)."""
        hotel = self.get_hotel(hotel_id)
        if hotel is None:
            print(f"[Error] Hotel '{hotel_id}' not found.")
            return False
        if room_id in hotel.rooms:
            hotel.rooms[room_id] = False
        return self._save()
