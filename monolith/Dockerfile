# Usar imagem oficial do Python
FROM python:3.11-slim

# Definir diretório de trabalho dentro do container
WORKDIR /app

# Copiar arquivos para dentro do container
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar o restante dos arquivos da aplicação
COPY app.py .

# Expor a porta padrão do Flask
EXPOSE 5000

# Comando para iniciar o app
CMD ["python", "app.py"]
