#!/bin/bash

echo "========================================"
echo " Sistema de Agendamento de Salas"
echo " Python + Lua + Flask"
echo "========================================"
echo ""

# Verificar se Python está instalado
if ! command -v python3 &> /dev/null; then
    echo "[ERRO] Python3 não encontrado!"
    echo ""
    echo "Por favor, instale Python 3.8 ou superior:"
    echo "  Ubuntu/Debian: sudo apt-get install python3 python3-pip python3-venv"
    echo "  Mac: brew install python3"
    echo ""
    exit 1
fi

echo "[OK] Python encontrado!"
echo ""

# Verificar se o ambiente virtual existe
if [ ! -d "venv" ]; then
    echo "[INFO] Criando ambiente virtual..."
    python3 -m venv venv
    if [ $? -ne 0 ]; then
        echo "[ERRO] Falha ao criar ambiente virtual"
        exit 1
    fi
    echo "[OK] Ambiente virtual criado!"
    echo ""
fi

# Ativar ambiente virtual
echo "[INFO] Ativando ambiente virtual..."
source venv/bin/activate
if [ $? -ne 0 ]; then
    echo "[ERRO] Falha ao ativar ambiente virtual"
    exit 1
fi
echo "[OK] Ambiente virtual ativado!"
echo ""

# Verificar se as dependências estão instaladas
if ! pip show Flask &> /dev/null; then
    echo "[INFO] Instalando dependências..."
    echo "Isso pode levar alguns minutos..."
    echo ""
    pip install -r requirements.txt
    if [ $? -ne 0 ]; then
        echo "[ERRO] Falha ao instalar dependências"
        exit 1
    fi
    echo "[OK] Dependências instaladas!"
    echo ""
fi

# Verificar se o banco de dados existe
if [ ! -f "salas_reunioes.db" ]; then
    echo "[INFO] Inicializando banco de dados..."
    python database.py
    if [ $? -ne 0 ]; then
        echo "[ERRO] Falha ao inicializar banco de dados"
        exit 1
    fi
    echo "[OK] Banco de dados inicializado!"
    echo ""
fi

# Iniciar aplicação
echo "========================================"
echo " Iniciando Sistema..."
echo "========================================"
echo ""
echo "Acesse: http://localhost:5000"
echo ""
echo "Login padrão:"
echo "  Email: admin@salas.com"
echo "  Senha: admin123"
echo ""
echo "Pressione Ctrl+C para parar o servidor"
echo "========================================"
echo ""

python app.py
