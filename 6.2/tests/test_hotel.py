"""
Unit tests for Hotel and HotelManager.
Req 3: unittest module.
"""
import tempfile
import unittest

from src.hotel import Hotel, HotelManager


class TestHotel(unittest.TestCase):
    """Tests for Hotel class."""

    def test_hotel_creation(self):
        """Hotel can be created with id and name."""
        h = Hotel("h1", "Hotel Test")
        self.assertEqual(h.hotel_id, "h1")
        self.assertEqual(h.name, "Hotel Test")
        self.assertEqual(h.rooms, {})

    def test_hotel_rooms(self):
        """Hotel can have rooms dict."""
        h = Hotel("h1", "Hotel", {"101": False, "102": True})
        self.assertEqual(h.rooms["101"], False)
        self.assertEqual(h.rooms["102"], True)

    def test_hotel_to_dict(self):
        """Hotel serializes to dict."""
        h = Hotel("h1", "Hotel A", {"101": False})
        d = h.to_dict()
        self.assertEqual(d["id"], "h1")
        self.assertEqual(d["name"], "Hotel A")
        self.assertEqual(d["rooms"], {"101": False})

    def test_hotel_from_dict(self):
        """Hotel deserializes from dict."""
        d = {"id": "h1", "name": "Hotel A", "rooms": {"101": True}}
        h = Hotel.from_dict(d)
        self.assertIsNotNone(h)
        self.assertEqual(h.hotel_id, "h1")
        self.assertEqual(h.name, "Hotel A")
        self.assertEqual(h.rooms["101"], True)

    def test_hotel_from_dict_invalid(self):
        """Hotel.from_dict returns None for invalid data."""
        self.assertIsNone(Hotel.from_dict(None))
        self.assertIsNone(Hotel.from_dict({"name": "X"}))  # missing id
        self.assertIsNone(Hotel.from_dict({"id": "1"}))  # missing name
        self.assertIsNone(Hotel.from_dict([]))

    def test_hotel_repr(self):
        """Hotel has a string representation."""
        h = Hotel("h1", "Hotel Test")
        self.assertIn("h1", repr(h))
        self.assertIn("Hotel Test", repr(h))


class TestHotelManager(unittest.TestCase):
    """Tests for HotelManager with temp directory."""

    def setUp(self):
        """Use a temporary directory for data files."""
        self.tmp = tempfile.mkdtemp()
        self.mgr = HotelManager(data_dir=self.tmp)

    def test_create_hotel(self):
        """Create hotel and persist."""
        self.assertTrue(self.mgr.create_hotel("H1", "Plaza"))
        self.assertFalse(self.mgr.create_hotel("H1", "Other"))  # duplicate
        h = self.mgr.get_hotel("H1")
        self.assertIsNotNone(h)
        self.assertEqual(h.name, "Plaza")

    def test_delete_hotel(self):
        """Delete hotel."""
        self.mgr.create_hotel("H1", "Plaza")
        self.assertTrue(self.mgr.delete_hotel("H1"))
        self.assertIsNone(self.mgr.get_hotel("H1"))
        self.assertFalse(self.mgr.delete_hotel("H99"))

    def test_display_hotel(self):
        """Display hotel info (no exception)."""
        self.mgr.create_hotel("H1", "Plaza", {"101": False})
        self.assertTrue(self.mgr.display_hotel("H1"))
        self.assertFalse(self.mgr.display_hotel("H99"))

    def test_modify_hotel(self):
        """Modify hotel name and rooms."""
        self.mgr.create_hotel("H1", "Old")
        self.assertTrue(self.mgr.modify_hotel("H1", name="New"))
        self.assertEqual(self.mgr.get_hotel("H1").name, "New")
        self.assertTrue(self.mgr.modify_hotel("H1", rooms={"201": False}))
        self.assertEqual(self.mgr.get_hotel("H1").rooms, {"201": False})
        self.assertFalse(self.mgr.modify_hotel("H99", name="X"))

    def test_reserve_room(self):
        """Reserve a room."""
        self.mgr.create_hotel("H1", "Plaza", {"101": False, "102": False})
        self.assertTrue(self.mgr.reserve_room("H1", "101"))
        self.assertTrue(self.mgr.get_hotel("H1").rooms["101"])
        self.assertFalse(self.mgr.reserve_room("H1", "101"))  # already reserved
        self.assertFalse(self.mgr.reserve_room("H99", "101"))

    def test_cancel_reservation_room(self):
        """Cancel reservation (free room)."""
        self.mgr.create_hotel("H1", "Plaza", {"101": True})
        self.assertTrue(self.mgr.cancel_reservation_room("H1", "101"))
        self.assertFalse(self.mgr.get_hotel("H1").rooms["101"])
        self.assertFalse(self.mgr.cancel_reservation_room("H99", "101"))


if __name__ == "__main__":
    unittest.main()
