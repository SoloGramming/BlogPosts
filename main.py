from flask import Flask, render_template
import requests


app = Flask(__name__)

@app.route('/')
def home():
    blog_url = "https://api.npoint.io/c790b4d5cab58020d391"
    blogs = requests.get(blog_url).json()
    return render_template("index.html", posts=blogs)


@app.route('/post/1')
def blog_post():
    blog_url = "https://api.npoint.io/c790b4d5cab58020d391"
    blogs = requests.get(blog_url).json()
    return render_template("post.html", post=blogs)

@app.route('/post/2')
def blog_post2():
    blog_url = "https://api.npoint.io/c790b4d5cab58020d391"
    blogs = requests.get(blog_url).json()
    return render_template("post2.html", post=blogs)

if __name__ == "__main__":
    app.run(debug=True)
