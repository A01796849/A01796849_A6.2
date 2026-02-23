"""
Unit tests for Reservation and ReservationManager.
Req 3: unittest module.
"""
import tempfile
import unittest

from src.reservation import Reservation, ReservationManager


class TestReservation(unittest.TestCase):
    """Tests for Reservation class."""

    def test_reservation_creation(self):
        """Reservation can be created."""
        r = Reservation("r1", "c1", "h1")
        self.assertEqual(r.reservation_id, "r1")
        self.assertEqual(r.customer_id, "c1")
        self.assertEqual(r.hotel_id, "h1")
        self.assertIsNone(r.room_id)
        self.assertEqual(r.status, Reservation.STATUS_ACTIVE)

    def test_reservation_with_room(self):
        """Reservation can have room_id and status."""
        r = Reservation("r1", "c1", "h1", room_id="101",
                        status=Reservation.STATUS_CANCELLED)
        self.assertEqual(r.room_id, "101")
        self.assertEqual(r.status, Reservation.STATUS_CANCELLED)

    def test_reservation_to_dict(self):
        """Reservation serializes to dict."""
        r = Reservation("r1", "c1", "h1", "101")
        d = r.to_dict()
        self.assertEqual(d["id"], "r1")
        self.assertEqual(d["customer_id"], "c1")
        self.assertEqual(d["hotel_id"], "h1")
        self.assertEqual(d["room_id"], "101")
        self.assertEqual(d["status"], Reservation.STATUS_ACTIVE)

    def test_reservation_from_dict(self):
        """Reservation deserializes from dict."""
        d = {"id": "r1", "customer_id": "c1", "hotel_id": "h1",
             "room_id": "101", "status": "active"}
        r = Reservation.from_dict(d)
        self.assertIsNotNone(r)
        self.assertEqual(r.reservation_id, "r1")
        self.assertEqual(r.room_id, "101")

    def test_reservation_from_dict_invalid(self):
        """Reservation.from_dict returns None for invalid data."""
        self.assertIsNone(Reservation.from_dict(None))
        self.assertIsNone(Reservation.from_dict({"id": "r1"}))
        self.assertIsNone(Reservation.from_dict({"customer_id": "c1"}))
        self.assertIsNone(Reservation.from_dict([]))

    def test_reservation_repr(self):
        """Reservation has a string representation."""
        r = Reservation("r1", "c1", "h1")
        self.assertIn("r1", repr(r))
        self.assertIn("c1", repr(r))
        self.assertIn("h1", repr(r))


class TestReservationManager(unittest.TestCase):
    """Tests for ReservationManager with temp directory."""

    def setUp(self):
        """Use a temporary directory for data files."""
        self.tmp = tempfile.mkdtemp()
        self.mgr = ReservationManager(data_dir=self.tmp)

    def test_create_reservation(self):
        """Create reservation and persist."""
        self.assertTrue(
            self.mgr.create_reservation("R1", "C1", "H1", room_id="101")
        )
        self.assertFalse(
            self.mgr.create_reservation("R1", "C2", "H2")
        )
        r = self.mgr.get_reservation("R1")
        self.assertIsNotNone(r)
        self.assertEqual(r.customer_id, "C1")
        self.assertEqual(r.hotel_id, "H1")
        self.assertEqual(r.room_id, "101")
        self.assertEqual(r.status, Reservation.STATUS_ACTIVE)

    def test_cancel_reservation(self):
        """Cancel reservation."""
        self.mgr.create_reservation("R1", "C1", "H1")
        self.assertTrue(self.mgr.cancel_reservation("R1"))
        self.assertEqual(
            self.mgr.get_reservation("R1").status,
            Reservation.STATUS_CANCELLED,
        )
        self.assertFalse(self.mgr.cancel_reservation("R99"))


if __name__ == "__main__":
    unittest.main()
