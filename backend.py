from flask import Flask, render_template, request, jsonify
import json

app = Flask(__name__)
FILE_NAME = "contacts.json"

def load_contacts():
    try:
        with open(FILE_NAME, "r") as f:
            return json.load(f)
    except:
        return {}

def save_contacts(contacts):
    with open(FILE_NAME, "w") as f:
        json.dump(contacts, f, indent=4)

@app.route('/')
def home():
    return render_template('index.html', contacts=load_contacts())

@app.route('/add', methods=['POST'])
def add_contact():
    data = request.json
    contacts = load_contacts()
    contacts[data['name']] = {"phone": data['phone'], "email": data['email']}
    save_contacts(contacts)
    return jsonify(success=True, contacts=contacts)

# Similarly create routes for edit/delete/search
