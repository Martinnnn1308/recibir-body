from flask import Flask, request

app = Flask(__name__)

@app.route("/recibir_body", methods=['POST'])
def recibir_body():
    body = request.json

    return body