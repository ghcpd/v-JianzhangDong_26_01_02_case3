import unittest
import os
import app.user
from app.user import register_user, login_user

class TestUser(unittest.TestCase):
    def setUp(self):
        # Clear users file and in-memory dict
        if os.path.exists("users.json"):
            os.remove("users.json")
        app.user.users_db.clear()

    def test_register_new_user(self):
        result = register_user("testuser", "testpass")
        self.assertTrue(result)

    def test_register_existing_user(self):
        register_user("testuser", "testpass")
        result = register_user("testuser", "newpass")
        self.assertFalse(result)

    def test_login_valid(self):
        register_user("testuser", "testpass")
        result = login_user("testuser", "testpass")
        self.assertTrue(result)

    def test_login_invalid_password(self):
        register_user("testuser", "testpass")
        result = login_user("testuser", "wrongpass")
        self.assertFalse(result)

    def test_login_nonexistent_user(self):
        result = login_user("nonuser", "testpass")
        self.assertFalse(result)

if __name__ == "__main__":
    unittest.main()