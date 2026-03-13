from flask import Flask, jsonify

app = Flask(__name__)

alunos = [
    {"id": 1, "nome": "Harry Poter"},
    {"id": 2, "nome": "O Pequeno Príncipe"},
    {"id": 3, "nome": "O Senhor dos Anéis"},
]

@app.route("/alunos", methods=["GET"])
def home():
    return jsonify({"mensagem": "API de Alunos - Acesse /alunos"})

@app.route("/", methods=["GET"])
def listar_alunos():
    return jsonify(alunos)

if __name__ == "_main_":
    app.run(port=5001)