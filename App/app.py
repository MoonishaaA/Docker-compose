from flask import Flask
import redis
import os

app = Flask(__name__)

redis_host = os.getenv("REDIS_HOST", "localhost")
cache = redis.Redis(host=redis_host, port=6379, decode_responses=True)

@app.route("/")
def home():
    visits = cache.incr("visits")

    return f"""
    <html>
        <head>
            <title>Docker Compose Demo</title>
        </head>
        <body>
            <h1>Application Running Successfully!</h1>
            <p>This Flask application is running inside a Docker container.</p>
            <p>Visitor count: {visits}</p>
        </body>
    </html>
    """

@app.route("/health")
def health():
    return "Application is healthy!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
