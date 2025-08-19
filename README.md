# 1. Versão Monolítica do Sistema (usuários e pedidos juntos)

---

# 🔧 1. Arquitetura Monolítica

### 📁 Estrutura:

```
monolith/
├── app.py
├── requirements.txt
├── Dockerfile
└── docker-compose.yml
```

## ✅ Código – `app.py` (Monolítico)

```python
from flask import Flask, jsonify

app = Flask(__name__)

# Dados simulados em memória
users = [
    {"id": 1, "name": "João"},
    {"id": 2, "name": "Maria"}
]

orders = [
    {"id": 101, "user_id": 1, "item": "Livro"},
    {"id": 102, "user_id": 2, "item": "Notebook"}
]

@app.route("/users")
def get_users():
    return jsonify(users)

@app.route("/orders")
def get_orders():
    # 🧠 A lógica de agregação está toda no mesmo serviço
    enriched_orders = []
    for order in orders:
        user = next((u for u in users if u["id"] == order["user_id"]), None)
        if user:
            enriched_orders.append({
                "order_id": order["id"],
                "user_name": user["name"],
                "item": order["item"]
            })
    return jsonify(enriched_orders)

if __name__ == "__main__":
    # 🚀 O sistema inteiro roda em um único processo
    app.run(host="0.0.0.0", debug=True)
```

## ✅ Dependências – `requirements.txt`

```txt
Flask==3.1.1
```

## ✅ Dockerfile – `Dockerfile`

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN apt update && apt install -y curl && rm -rf /var/lib/apt/lists/* \
    && pip install --no-cache-dir -r requirements.txt

COPY app.py .

EXPOSE 5000

CMD ["python", "app.py"]
```

## ✅ Docker Compose – `docker-compose.yml`

```yaml
services:
  monolith:
    build: .
    ports:
      - "5000:5000"
```

## 🔍 Características Monolíticas

* Tudo roda em um único app e processo.
* Banco e lógica de negócio compartilhados.
* Baixa complexidade de desenvolvimento inicial.
* Atualizações exigem deploy completo do sistema.

---

# 2. Versão em Microsserviços (serviços separados com comunicação)

---

# 🔧 2. Arquitetura em Microsserviços

### 📁 Estrutura:

```
microservices/
├── docker-compose.yml
├── users/
│   ├── app.py
│   ├── requirements.txt
│   └── Dockerfile
└── orders/
    ├── app.py
    ├── requirements.txt
    └── Dockerfile
```

## ✅ Serviço de Usuários – `users/app.py`

```python
from flask import Flask, jsonify

app = Flask(__name__)

users = [
    {"id": 1, "name": "João"},
    {"id": 2, "name": "Maria"}
]

@app.route("/users")
def get_users():
    return jsonify(users)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
```

### `users/requirements.txt`

```txt
Flask==3.1.1
```

### `users/Dockerfile`

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .

EXPOSE 5000

CMD ["python", "app.py"]
```

---

## ✅ Serviço de Pedidos – `orders/app.py`

```python
from flask import Flask, jsonify
import requests

app = Flask(__name__)

# Base de dados simulada
orders = [
    {"id": 101, "user_id": 1, "item": "Livro"},
    {"id": 102, "user_id": 2, "item": "Notebook"}
]

@app.route("/orders")
def get_orders():
    # Faz requisição ao serviço de usuários
    response = requests.get("http://users:5000/users")
    users = response.json()

    enriched_orders = []
    for order in orders:
        user = next((u for u in users if u["id"] == order["user_id"]), None)
        if user:
            enriched_orders.append({
                "order_id": order["id"],
                "user_name": user["name"],
                "item": order["item"]
            })
    return jsonify(enriched_orders)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
```

### `orders/requirements.txt`

```txt
Flask==3.1.1
requests==2.32.5
```

### `orders/Dockerfile`

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .

EXPOSE 5001

CMD ["python", "app.py"]
```

---

## ✅ Orquestração – `docker-compose.yml`

```yaml
services:
  users:
    build: ./users
    ports:
      - "5000:5000"
  
  orders:
    build: ./orders
    ports:
      - "5001:5001"
    depends_on:
      - users
```

## 🔍 Características de Microsserviços

* Serviços independentes por domínio (usuários e pedidos).
* Comunicação via HTTP entre os serviços.
* Cada serviço pode ser escalado e implantado separadamente.
* Orquestração com Docker Compose.

---

# 🧠 Comparação: Monolito vs Microsserviços

| Critério                 | Monolito                 | Microsserviços                                 |
|--------------------------|--------------------------|------------------------------------------------|
| Arquitetura              | Um único projeto         | Múltiplos serviços autônomos                   |
| Implantação              | Deploy único             | Deploy por serviço                             |
| Complexidade inicial     | Mais simples             | Mais complexa (infra + comunicação)            |
| Escalabilidade           | Escala tudo junto        | Escala partes isoladas                         |
| Tolerância a falhas      | Falha afeta tudo         | Falha localizada                               |
| Comunicação entre partes | Local (funções/objetos)  | Via rede (HTTP)                                |
| Acoplamento              | Alto (tudo junto)        | Baixo (serviços independentes)                 |
| DevOps necessário        | Básico                   | Mais avançado (CI/CD, containers, observação)  |

---

# 💡 Quando Usar Cada Arquitetura?

✅ **Use Monolito quando:**

* O sistema é pequeno ou novo (MVP).
* A equipe é pequena ou com pouca experiência.
* Infraestrutura precisa ser simples.
* O foco é lançar rapidamente com baixo overhead técnico.

✅ **Use Microsserviços quando:**

* O sistema cresceu e se tornou difícil de manter.
* Múltiplas equipes trabalham em domínios distintos.
* Precisa escalar partes do sistema separadamente.
* Requer deploys independentes e mais frequentes.

---
Claro! Aqui está o texto com a seção **“▶️ Como Executar e Testar as Aplicações”** adicionada, explicando como rodar e testar tanto a versão **monolítica** quanto a de **microsserviços**:

---

# ▶️ Como Executar e Testar as Aplicações

---

## ✅ Executando a Versão Monolítica

### 1. Pré-requisitos

* Docker e Docker Compose instalados na máquina.

### 2. Passos para executar

No terminal, navegue até o diretório `monolith/` e execute:

```bash
docker compose up -d --build
```

Isso irá:

* Construir a imagem Docker com base no `Dockerfile`.
* Subir o container da aplicação na porta `5000`.

### 3. Testando a aplicação

Após o container estar rodando, acesse os endpoints no navegador ou com `curl`:

* Lista de usuários: [http://localhost:5000/users](http://localhost:5000/users)
* Lista de pedidos enriquecida: [http://localhost:5000/orders](http://localhost:5000/orders)

**Exemplo usando `curl`:**

```bash
curl http://localhost:5000/users
curl http://localhost:5000/orders
```

---

## ✅ Executando a Versão em Microsserviços

### 1. Pré-requisitos

* Docker e Docker Compose instalados.

### 2. Passos para executar

No terminal, vá até o diretório `microservices/` e execute:

```bash
docker compose up -d --build
```

Isso irá:

* Construir e subir dois containers: `users` (porta 5000) e `orders` (porta 5001).
* Garantir que o serviço de `orders` aguarde o `users` iniciar (`depends_on`).

### 3. Testando os serviços

* Lista de usuários (serviço `users`): [http://localhost:5000/users](http://localhost:5000/users)
* Lista de pedidos enriquecida (serviço `orders`): [http://localhost:5001/orders](http://localhost:5001/orders)

**Exemplo com `curl`:**

```bash
curl http://localhost:5000/users
curl http://localhost:5001/orders
```

> O serviço `orders` faz uma requisição interna ao serviço `users` via `http://users:5000/users`.

---

## 🛑 Finalizando os Containers

Para parar os serviços e remover os containers:

```bash
docker-compose down -v
```

Use este comando tanto no monolito quanto nos microsserviços, dentro do respectivo diretório (`monolith/` ou `microservices/`).

---