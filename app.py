from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
# O CORS permite que o seu arquivo HTML acesse este servidor
CORS(app)

# Banco de dados temporário (em memória)
banco_de_dados = {
    "transacoes": [],
    "total_entradas": 0,
    "total_saidas": 0
}

@app.route('/dados', methods=['GET'])
def obter_dados():
    """Retorna todas as transações e totais guardados"""
    return jsonify(banco_de_dados)

@app.route('/adicionar', methods=['POST'])
def adicionar_transacao():
    """Recebe uma nova transação do Front-end"""
    dados_recebidos = request.get_json()
    
    # Extrair dados do JSON enviado pelo JavaScript
    desc = dados_recebidos.get('descricao')
    valor = float(dados_recebidos.get('valor'))
    tipo = dados_recebidos.get('tipo')

    # Salvar na nossa lista
    nova_transacao = {"descricao": desc, "valor": valor, "tipo": tipo}
    banco_de_dados["transacoes"].append(nova_transacao)

    # Atualizar cálculos
    if tipo == 'entrada':
        banco_de_dados["total_entradas"] += valor
    else:
        banco_de_dados["total_saidas"] += valor

    return jsonify({"status": "sucesso", "mensagem": "Transação salva no Python!"})

if __name__ == '__main__':
    # O servidor vai rodar em http://127.0.0.1:5000
    app.run(debug=True)