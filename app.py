from flask import Flask, request
import os

app = Flask(__name__)

@app.route("/")
def home():
    return "Bot Running"

@app.route("/whatsapp", methods=["POST"])
def whatsapp():

    phone = request.values.get("From")
    answer = request.values.get("Body")

    print("Phone:", phone)
    print("Answer:", answer)

    if answer and answer.lower() == "yes":
        print("Qualified Lead")

    elif answer and answer.lower() == "no":
        print("Not Interested")

    return "OK"

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000))
    )