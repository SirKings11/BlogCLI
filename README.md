# BlogCLI (JavaScript)

A simple command-line blog application in Node.js.

## Features
- Create a new blog post
- List all blog posts
- View a specific blog post
- Delete a blog post

## Usage

1. **Install Node.js (v14+)**
2. Install dependencies:
    ```sh
    npm install yargs
    ```
3. Run the CLI:
    ```sh
    node blogcli.js <command> [options]
    ```

### Commands
- `create <title> <content>` - Create a new blog post
- `list` - List all blog posts
- `view <id>` - View a blog post by ID
- `delete <id>` - Delete a blog post by ID

Blog posts are stored in `blog_posts.json` in the current directory.
