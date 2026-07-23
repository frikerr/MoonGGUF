from flask import Flask, request, jsonify, send_from_directory
import requests
import json
import os

app = Flask(__name__, static_folder='.', static_url_path='')

CFG = 'config.json'


def cfg():
    if os.path.exists(CFG):
        return json.load(open(CFG, 'r', encoding='utf8'))
    c = {"theme": "dark", "model": ""}
    json.dump(c, open(CFG, 'w'))
    return c


@app.get('/')
def i():
    return send_from_directory('.', 'index.html')


@app.get('/config')
def gc():
    return jsonify(cfg())


@app.post('/config')
def sc():
    json.dump(request.json, open(CFG, 'w', encoding='utf8'), indent=2)
    return {"ok": True}


@app.get('/models')
def models():
    try:
        r = requests.get('http://127.0.0.1:11434/api/tags').json()
        return jsonify([m["name"] for m in r.get("models", [])])
    except:
        return jsonify([])


@app.post('/chat')
def chat():
    d = request.json
    r = requests.post('http://127.0.0.1:11434/api/chat', json={
        "model": d["model"],
        "messages": [{"role": "user", "content": d["message"]}],
        "stream": False
    }).json()
    return {"reply": r["message"]["content"]}


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)
