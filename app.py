from flask import Flask, render_template, request, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/profile", methods=["POST"])
def generate_profile():

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "errors": {
                "form": "Send the profile as a JSON object."
            }
        }), 400

    errors = {}

    name = data.get("name")
    bio = data.get("bio")
    image_url = data.get("image_url")

    # Check name
    if not isinstance(name, str) or not name.strip():
        errors["name"] = "Name is required."
    else:
        name = name.strip()
        if len(name) > 60:
            errors["name"] = "Name must be 60 characters or fewer."

    # Check bio
    if not isinstance(bio, str) or not bio.strip():
        errors["bio"] = "Bio is required."
    else:
        bio = bio.strip()
        if len(bio) > 280:
            errors["bio"] = "Bio must be 280 characters or fewer."

    # Check image URL
    if not isinstance(image_url, str) or not image_url.strip():
        errors["image_url"] = "Image URL is required."
    else:
        image_url = image_url.strip()

        if len(image_url) > 500:
            errors["image_url"] = "Image URL must be 500 characters or fewer."
        elif not image_url.startswith("https://"):
            errors["image_url"] = "Use an https:// address."

    if errors:
        return jsonify({"errors": errors}), 400

    return jsonify({
        "name": name,
        "bio": bio,
        "image_url": image_url
    }), 200


if __name__ == "__main__":
    app.run(debug=True)