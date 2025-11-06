from flask import Flask, render_template, request, jsonify
from transformers import pipeline
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Modelo GPT-2 treinado em português
gerador = pipeline("text-generation", model="pierreguillou/gpt2-small-portuguese")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/gerar', methods=['POST'])
def gerar():
    dados = request.get_json()
    tema = dados.get('tema', '')
    resultado = gerador(tema, max_length=100, num_return_sequences=1)
    return jsonify({"resposta": resultado[0]['generated_text']})

if __name__ == '__main__':
    app.run(debug=True)