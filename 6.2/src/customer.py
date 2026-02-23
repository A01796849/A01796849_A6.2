"""
Customer abstraction and persistence.
Req 1: Customers class.
Req 2: Create, Delete, Display, Modify Customer.
"""
import os
from src.storage import load_json, save_json


class Customer:
    """Represents a customer in the reservation system."""

    def __init__(self, customer_id, name, email=None):
        self.customer_id = customer_id
        self.name = name
        self.email = email if email is not None else ""

    def to_dict(self):
        """Serialize to dict for JSON storage."""
        return {
            "id": self.customer_id,
            "name": self.name,
            "email": self.email,
        }

    @classmethod
    def from_dict(cls, data):
        """Create Customer from dict (e.g. loaded from JSON)."""
        if not isinstance(data, dict):
            return None
        cid = data.get("id")
        name = data.get("name")
        if cid is None or name is None:
            return None
        return cls(cid, name, data.get("email", ""))

    def __repr__(self):
        return f"Customer(id={self.customer_id}, name={self.name})"


class CustomerManager:
    """Manages customer persistence and operations (Req 2)."""

    def __init__(self, data_dir="data"):
        self.data_dir = data_dir
        self._customers = self._load()

    def _get_filepath(self):
        return os.path.join(self.data_dir, "customers.json")

    def _load(self):
        data = load_json(self._get_filepath(), default=[])
        result = []
        for item in data:
            if isinstance(item, dict):
                customer = Customer.from_dict(item)
                if customer is not None:
                    result.append(customer)
            else:
                print(f"[Error] Invalid customer record (expected dict): {type(item)}")
        return result

    def _save(self):
        data = [c.to_dict() for c in self._customers]
        return save_json(self._get_filepath(), data)

    def create_customer(self, customer_id, name, email=None):
        """Create a new customer."""
        if any(c.customer_id == customer_id for c in self._customers):
            print(f"[Error] Customer with id '{customer_id}' already exists.")
            return False
        customer = Customer(customer_id, name, email)
        self._customers.append(customer)
        return self._save()

    def delete_customer(self, customer_id):
        """Delete a customer by id."""
        for i, c in enumerate(self._customers):
            if c.customer_id == customer_id:
                self._customers.pop(i)
                return self._save()
        print(f"[Error] Customer '{customer_id}' not found.")
        return False

    def display_customer(self, customer_id):
        """Display customer information."""
        for c in self._customers:
            if c.customer_id == customer_id:
                print(f"Customer: {c.name} (id={c.customer_id}, email={c.email})")
                return True
        print(f"[Error] Customer '{customer_id}' not found.")
        return False

    def get_customer(self, customer_id):
        """Return Customer instance or None."""
        for c in self._customers:
            if c.customer_id == customer_id:
                return c
        return None

    def modify_customer(self, customer_id, name=None, email=None):
        """Modify customer information."""
        customer = self.get_customer(customer_id)
        if customer is None:
            print(f"[Error] Customer '{customer_id}' not found.")
            return False
        if name is not None:
            customer.name = name
        if email is not None:
            customer.email = email
        return self._save()
