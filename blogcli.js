#!/usr/bin/env node
const fs = require('fs');
const path = require('path');
const yargs = require('yargs');
const { hideBin } = require('yargs/helpers');

const DATA_FILE = path.join(__dirname, 'blog_posts.json');

function loadPosts() {
  if (!fs.existsSync(DATA_FILE)) return [];
  return JSON.parse(fs.readFileSync(DATA_FILE, 'utf-8'));
}

function savePosts(posts) {
  fs.writeFileSync(DATA_FILE, JSON.stringify(posts, null, 2), 'utf-8');
}

yargs(hideBin(process.argv))
  .command('create <title> <content>', 'Create a new blog post', (yargs) => {
    yargs.positional('title', { describe: 'Title of the post', type: 'string' })
         .positional('content', { describe: 'Content of the post', type: 'string' });
  }, (argv) => {
    const posts = loadPosts();
    const id = posts.length ? posts[posts.length - 1].id + 1 : 1;
    const post = {
      id,
      title: argv.title,
      content: argv.content,
      created_at: new Date().toISOString()
    };
    posts.push(post);
    savePosts(posts);
    console.log(`Post created with ID ${id}.`);
  })
  .command('list', 'List all blog posts', () => {}, () => {
    const posts = loadPosts();
    if (!posts.length) {
      console.log('No blog posts found.');
      return;
    }
    posts.forEach(post => {
      console.log(`ID: ${post.id} | Title: ${post.title} | Date: ${post.created_at}`);
    });
  })
  .command('view <id>', 'View a blog post by ID', (yargs) => {
    yargs.positional('id', { describe: 'ID of the post', type: 'number' });
  }, (argv) => {
    const posts = loadPosts();
    const post = posts.find(p => p.id === argv.id);
    if (!post) {
      console.log(`No post found with ID ${argv.id}.`);
      return;
    }
    console.log(`Title: ${post.title}\nDate: ${post.created_at}\nContent:\n${post.content}`);
  })
  .command('delete <id>', 'Delete a blog post by ID', (yargs) => {
    yargs.positional('id', { describe: 'ID of the post', type: 'number' });
  }, (argv) => {
    const posts = loadPosts();
    const newPosts = posts.filter(p => p.id !== argv.id);
    if (newPosts.length === posts.length) {
      console.log(`No post found with ID ${argv.id}.`);
      return;
    }
    savePosts(newPosts);
    console.log(`Post with ID ${argv.id} deleted.`);
  })
  .demandCommand(1)
  .help()
  .argv;
