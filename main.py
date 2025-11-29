import requests
from flask import Flask, render_template

from posts import Post

URL = "https://api.npoint.io/c2ce5e603a4f0ad12819"
response = requests.get(URL)
data = response.json()
all_posts = []
for post in data:
    post = Post(post_id=post['id'], title=post['title'], subtitle=post['subtitle'], date=post['date'], body=post['body'])
    all_posts.append(post)

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html', posts=all_posts)

@app.route('/post/<int:index>')
def show_post(index):
    requested_post = None
    for blog_post in all_posts:
        if blog_post.id == index:
            requested_post = blog_post
    return render_template('post.html', post=requested_post)

if __name__ == '__main__':
    app.run(debug=True)