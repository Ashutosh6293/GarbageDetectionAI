from flask import Flask, send_from_directory

app = Flask(__name__)

@app.route('/images/<path:filename>')
def images(filename):
    return send_from_directory('detected_images', filename)

app.run(host="0.0.0.0", port=8000)
