from flask import Flask, request, jsonify

app = Flask(__name__)

# Lista en memoria para guardar los links
links = []

@app.route("/")
def home():
    return "✅ Backend de TikTok funcionando en Railway!"

@app.route("/addLink", methods=["POST"])
def add_link():
    data = request.get_json()
    link = data.get("link")

    if not link:
        return jsonify({"error": "Falta el link"}), 400

    links.append(link)
    return jsonify({"message": "Link agregado", "links": links})

@app.route("/getLinks", methods=["GET"])
def get_links():
    return jsonify(links)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
