import unittest
import os
import app.post
from app.post import create_post, list_posts

class TestPost(unittest.TestCase):
    def setUp(self):
        # Clear posts file and in-memory list
        if os.path.exists("posts.json"):
            os.remove("posts.json")
        app.post.posts.clear()

    def test_create_post_admin(self):
        result = create_post("Title", "Content", "ADMIN")
        self.assertEqual(result, "Post created")
        posts = list_posts()
        self.assertEqual(len(posts), 1)
        self.assertEqual(posts[0]["title"], "Title")
        self.assertEqual(posts[0]["content"], "Content")

    def test_create_post_non_admin(self):
        result = create_post("Title", "Content", "USER")
        self.assertEqual(result, "Permission denied")
        posts = list_posts()
        self.assertEqual(len(posts), 0)

    def test_list_posts_empty(self):
        posts = list_posts()
        self.assertEqual(posts, [])

if __name__ == "__main__":
    unittest.main()