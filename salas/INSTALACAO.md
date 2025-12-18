# 📦 Guia de Instalação - Sistema de Agendamento de Salas

## ⚠️ Pré-requisitos

Antes de começar, você precisa ter instalado:

### 1. Python 3.8 ou superior

**Windows:**
- Baixe em: https://www.python.org/downloads/
- Durante a instalação, marque "Add Python to PATH"
- Verifique a instalação:
```bash
python --version
```

**Linux/Mac:**
```bash
# Já vem instalado na maioria das distribuições
python3 --version
```

### 2. pip (Gerenciador de Pacotes Python)

Geralmente vem com Python. Verifique:
```bash
pip --version
# ou
pip3 --version
```

## 🚀 Instalação Passo a Passo

### Opção 1: Instalação Rápida (Windows)

1. **Abra o PowerShell ou CMD na pasta do projeto**

2. **Crie um ambiente virtual:**
```bash
python -m venv venv
```

3. **Ative o ambiente virtual:**
```bash
venv\Scripts\activate
```

4. **Instale as dependências:**
```bash
pip install Flask==3.0.0
pip install Flask-Login==0.6.3
pip install Werkzeug==3.0.1
pip install lupa==2.0
pip install python-dateutil==2.8.2
```

5. **Inicialize o banco de dados:**
```bash
python database.py
```

6. **Execute o sistema:**
```bash
python app.py
```

7. **Acesse no navegador:**
```
http://localhost:5000
```

### Opção 2: Instalação com requirements.txt

```bash
# 1. Criar ambiente virtual
python -m venv venv

# 2. Ativar ambiente virtual
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# 3. Instalar dependências
pip install -r requirements.txt

# 4. Inicializar banco de dados
python database.py

# 5. Executar aplicação
python app.py
```

## 🔧 Solução de Problemas

### Problema: "Python não foi encontrado"

**Solução:**
1. Instale Python de https://www.python.org/downloads/
2. Durante instalação, marque "Add Python to PATH"
3. Reinicie o terminal/CMD
4. Teste: `python --version`

### Problema: "pip não é reconhecido"

**Solução:**
```bash
python -m ensurepip --upgrade
python -m pip install --upgrade pip
```

### Problema: Erro ao instalar lupa

**Windows:**
- Instale Microsoft C++ Build Tools
- Baixe em: https://visualstudio.microsoft.com/visual-cpp-build-tools/

**Linux:**
```bash
sudo apt-get install python3-dev
sudo apt-get install liblua5.3-dev
```

**Mac:**
```bash
brew install lua
```

### Problema: Porta 5000 já em uso

**Solução:**
Edite `app.py` e mude a porta:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Mude para 5001 ou outra porta
```

## 📝 Verificação da Instalação

Execute estes comandos para verificar:

```bash
# 1. Verificar Python
python --version
# Deve mostrar: Python 3.8.x ou superior

# 2. Verificar pip
pip --version
# Deve mostrar versão do pip

# 3. Verificar dependências instaladas
pip list
# Deve listar: Flask, Flask-Login, lupa, etc.

# 4. Verificar estrutura de arquivos
dir  # Windows
ls   # Linux/Mac
# Deve mostrar: app.py, database.py, lua_scripts/, templates/, etc.
```

## 🎯 Primeira Execução

1. **Inicialize o banco de dados:**
```bash
python database.py
```
Você verá: "✅ Banco de dados inicializado com sucesso!"

2. **Execute a aplicação:**
```bash
python app.py
```
Você verá:
```
🚀 Sistema de Agendamento de Salas
📍 Acesse: http://localhost:5000
👤 Login padrão: admin@salas.com / admin123
🔧 Integração Lua ativa!
```

3. **Acesse no navegador:**
```
http://localhost:5000
```

4. **Faça login com:**
- Email: `admin@salas.com`
- Senha: `admin123`

## 🔐 Credenciais Padrão

**Administrador:**
- Email: `admin@salas.com`
- Senha: `admin123`

**⚠️ IMPORTANTE:** Altere a senha padrão após o primeiro login!

## 📊 Estrutura Criada

Após a instalação, você terá:

```
salas/
├── salas_reunioes.db          # Banco de dados SQLite (criado automaticamente)
├── venv/                      # Ambiente virtual Python
├── __pycache__/              # Cache Python (criado automaticamente)
└── [outros arquivos do projeto]
```

## 🌐 Acessando de Outros Dispositivos

Para acessar de outros computadores na mesma rede:

1. Descubra seu IP local:
```bash
# Windows
ipconfig
# Linux/Mac
ifconfig
```

2. Acesse de outro dispositivo:
```
http://SEU_IP:5000
```
Exemplo: `http://192.168.1.100:5000`

## 🛑 Parando o Sistema

Para parar o servidor:
- Pressione `Ctrl + C` no terminal

Para desativar o ambiente virtual:
```bash
deactivate
```

## 📚 Próximos Passos

Após instalação bem-sucedida:

1. ✅ Explore o dashboard
2. ✅ Crie novos usuários
3. ✅ Adicione salas
4. ✅ Faça agendamentos de teste
5. ✅ Teste os scripts Lua no editor
6. ✅ Personalize as validações

## 🆘 Suporte

Se encontrar problemas:

1. Verifique os logs no terminal
2. Consulte o README.md
3. Verifique se todas as dependências foram instaladas
4. Certifique-se que o Python 3.8+ está instalado

## ✅ Checklist de Instalação

- [ ] Python 3.8+ instalado
- [ ] pip funcionando
- [ ] Ambiente virtual criado
- [ ] Dependências instaladas
- [ ] Banco de dados inicializado
- [ ] Aplicação executando
- [ ] Acesso via navegador funcionando
- [ ] Login com credenciais padrão OK

---

**🎉 Parabéns! Seu sistema está pronto para uso!**

*Sistema de Agendamento de Salas - Python + Lua + Flask*
