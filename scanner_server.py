from flask import Flask, render_template, request, jsonify
import os

app = Flask(__name__)

# File to store used tickets
USED_FILE = "used_tickets.txt"

# Create file if not exists
if not os.path.exists(USED_FILE):
    with open(USED_FILE, "w") as f:
        f.write("")

@app.route("/")
def index():
    return render_template("scanner.html")

@app.route("/check_ticket", methods=["POST"])
def check_ticket():
    data = request.get_json()
    ticket_id = data.get("ticket_id").strip().upper()

    with open(USED_FILE, "r+") as f:
        used_tickets = f.read().splitlines()

        if ticket_id in used_tickets:
            return jsonify({"status": "USED"})
        else:
            f.write(ticket_id + "\n")
            return jsonify({"status": "CONFIRMED"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000)
