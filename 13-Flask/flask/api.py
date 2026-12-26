"""A local JSON API for experimenting with HTTP methods."""

from itertools import count

from flask import Flask, jsonify, request

app = Flask(__name__)
items = {
    1: {"id": 1, "name": "Item 1", "description": "This is item 1"},
    2: {"id": 2, "name": "Item 2", "description": "This is item 2"},
}
item_ids = count(3)


def read_item_fields():
    body = request.get_json(silent=True)
    if not isinstance(body, dict):
        return None
    name = body.get("name")
    description = body.get("description", "")
    if not isinstance(name, str) or not name.strip() or not isinstance(description, str):
        return None
    return {"name": name.strip(), "description": description}


@app.get("/")
def home():
    return "Sample to-do list API"


@app.get("/items")
def get_items():
    return jsonify(list(items.values()))


@app.get("/items/<int:item_id>")
def get_item(item_id):
    if item_id not in items:
        return jsonify(error="Item not found"), 404
    return jsonify(items[item_id])


@app.post("/items")
def create_item():
    fields = read_item_fields()
    if fields is None:
        return jsonify(error="Provide a nonempty name and an optional text description"), 400
    item_id = next(item_ids)
    items[item_id] = {"id": item_id, **fields}
    return jsonify(items[item_id]), 201


@app.put("/items/<int:item_id>")
def replace_item(item_id):
    if item_id not in items:
        return jsonify(error="Item not found"), 404
    fields = read_item_fields()
    if fields is None:
        return jsonify(error="Provide a nonempty name and an optional text description"), 400
    items[item_id] = {"id": item_id, **fields}
    return jsonify(items[item_id])


@app.delete("/items/<int:item_id>")
def delete_item(item_id):
    if item_id not in items:
        return jsonify(error="Item not found"), 404
    del items[item_id]
    return "", 204


if __name__ == "__main__":
    app.run()
