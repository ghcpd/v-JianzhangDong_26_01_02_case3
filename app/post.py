# post.py
class PostManager:
    def __init__(self):
        self.posts = []

post_manager = PostManager()

def create_post(title: str, content: str, user_role: str) -> str:
    if user_role != "ADMIN":
        return "Permission denied"
    post_manager.posts.append({"title": title, "content": content})
    return "Post created"

def list_posts() -> list:
    return post_manager.posts
