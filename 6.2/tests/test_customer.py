"""
Unit tests for Customer and CustomerManager.
Req 3: unittest module.
"""
import tempfile
import unittest

from src.customer import Customer, CustomerManager


class TestCustomer(unittest.TestCase):
    """Tests for Customer class."""

    def test_customer_creation(self):
        """Customer can be created with id and name."""
        c = Customer("c1", "Ana")
        self.assertEqual(c.customer_id, "c1")
        self.assertEqual(c.name, "Ana")
        self.assertEqual(c.email, "")

    def test_customer_email(self):
        """Customer can have email."""
        c = Customer("c1", "Ana", "ana@example.com")
        self.assertEqual(c.email, "ana@example.com")

    def test_customer_to_dict(self):
        """Customer serializes to dict."""
        c = Customer("c1", "Ana", "a@b.com")
        d = c.to_dict()
        self.assertEqual(d["id"], "c1")
        self.assertEqual(d["name"], "Ana")
        self.assertEqual(d["email"], "a@b.com")

    def test_customer_from_dict(self):
        """Customer deserializes from dict."""
        d = {"id": "c1", "name": "Ana", "email": "a@b.com"}
        c = Customer.from_dict(d)
        self.assertIsNotNone(c)
        self.assertEqual(c.customer_id, "c1")
        self.assertEqual(c.name, "Ana")
        self.assertEqual(c.email, "a@b.com")

    def test_customer_from_dict_invalid(self):
        """Customer.from_dict returns None for invalid data."""
        self.assertIsNone(Customer.from_dict(None))
        self.assertIsNone(Customer.from_dict({"name": "X"}))
        self.assertIsNone(Customer.from_dict({"id": "1"}))
        self.assertIsNone(Customer.from_dict([]))

    def test_customer_repr(self):
        """Customer has a string representation."""
        c = Customer("c1", "Ana")
        self.assertIn("c1", repr(c))
        self.assertIn("Ana", repr(c))


class TestCustomerManager(unittest.TestCase):
    """Tests for CustomerManager with temp directory."""

    def setUp(self):
        """Use a temporary directory for data files."""
        self.tmp = tempfile.mkdtemp()
        self.mgr = CustomerManager(data_dir=self.tmp)

    def test_create_customer(self):
        """Create customer and persist."""
        self.assertTrue(self.mgr.create_customer("C1", "Ana", "ana@x.com"))
        self.assertFalse(self.mgr.create_customer("C1", "Other"))
        c = self.mgr.get_customer("C1")
        self.assertIsNotNone(c)
        self.assertEqual(c.name, "Ana")
        self.assertEqual(c.email, "ana@x.com")

    def test_delete_customer(self):
        """Delete customer."""
        self.mgr.create_customer("C1", "Ana")
        self.assertTrue(self.mgr.delete_customer("C1"))
        self.assertIsNone(self.mgr.get_customer("C1"))
        self.assertFalse(self.mgr.delete_customer("C99"))

    def test_display_customer(self):
        """Display customer info."""
        self.mgr.create_customer("C1", "Ana", "ana@x.com")
        self.assertTrue(self.mgr.display_customer("C1"))
        self.assertFalse(self.mgr.display_customer("C99"))

    def test_modify_customer(self):
        """Modify customer name and email."""
        self.mgr.create_customer("C1", "Ana", "a@x.com")
        self.assertTrue(self.mgr.modify_customer("C1", name="Ana García"))
        self.assertEqual(self.mgr.get_customer("C1").name, "Ana García")
        self.assertTrue(self.mgr.modify_customer("C1", email="ana2@x.com"))
        self.assertEqual(self.mgr.get_customer("C1").email, "ana2@x.com")
        self.assertFalse(self.mgr.modify_customer("C99", name="X"))


if __name__ == "__main__":
    unittest.main()
