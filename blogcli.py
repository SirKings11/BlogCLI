import argparse
import json
import os
from datetime import datetime

DATA_FILE = 'blog_posts.json'

def load_posts():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_posts(posts):
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(posts, f, indent=2)

def create_post(args):
    posts = load_posts()
    post_id = posts[-1]['id'] + 1 if posts else 1
    post = {
        'id': post_id,
        'title': args.title,
        'content': args.content,
        'created_at': datetime.now().isoformat()
    }
    posts.append(post)
    save_posts(posts)
    print(f"Post created with ID {post_id}.")

def list_posts(args):
    posts = load_posts()
    if not posts:
        print("No blog posts found.")
        return
    for post in posts:
        print(f"ID: {post['id']} | Title: {post['title']} | Date: {post['created_at']}")

def view_post(args):
    posts = load_posts()
    for post in posts:
        if post['id'] == args.id:
            print(f"Title: {post['title']}\nDate: {post['created_at']}\nContent:\n{post['content']}")
            return
    print(f"No post found with ID {args.id}.")

def delete_post(args):
    posts = load_posts()
    new_posts = [post for post in posts if post['id'] != args.id]
    if len(new_posts) == len(posts):
        print(f"No post found with ID {args.id}.")
        return
    save_posts(new_posts)
    print(f"Post with ID {args.id} deleted.")

def main():
    parser = argparse.ArgumentParser(description='Simple Blog CLI')
    subparsers = parser.add_subparsers(dest='command', required=True)

    parser_create = subparsers.add_parser('create', help='Create a new blog post')
    parser_create.add_argument('title', help='Title of the post')
    parser_create.add_argument('content', help='Content of the post')
    parser_create.set_defaults(func=create_post)

    parser_list = subparsers.add_parser('list', help='List all blog posts')
    parser_list.set_defaults(func=list_posts)

    parser_view = subparsers.add_parser('view', help='View a blog post by ID')
    parser_view.add_argument('id', type=int, help='ID of the post to view')
    parser_view.set_defaults(func=view_post)

    parser_delete = subparsers.add_parser('delete', help='Delete a blog post by ID')
    parser_delete.add_argument('id', type=int, help='ID of the post to delete')
    parser_delete.set_defaults(func=delete_post)

    args = parser.parse_args()
    args.func(args)

if __name__ == '__main__':
    main()
