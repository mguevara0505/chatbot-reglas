from flask import Flask, jsonify, request, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return render_template("index.html")

@app.route('/chatbot', methods=['POST'])
def chatbot():
    data = request.get_json()
    user_message = data.get("mensaje", " ").lower()

    if "hola" in user_message:
        respuesta = "Qué me cuentas"
    elif "como estas" in user_message:
        respuesta = "Todo bien"
    elif "nombre" in user_message:
        respuesta = "Me llamo Gabriel, tu chatbot basado en reglas"
    elif "adiós" in user_message:
        respuesta = "Cuídate, mi amigo"
    else:
        respuesta = "No entendí eso, hermano" \
        ""

    return jsonify({"respuesta": respuesta})

if __name__ == "__main__":
    app.run (debug=True)