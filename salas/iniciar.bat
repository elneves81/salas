@echo off
echo ========================================
echo  Sistema de Agendamento de Salas
echo  Python + Lua + Flask
echo ========================================
echo.

REM Verificar se Python está instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERRO] Python nao encontrado!
    echo.
    echo Por favor, instale Python 3.8 ou superior:
    echo https://www.python.org/downloads/
    echo.
    echo Durante a instalacao, marque "Add Python to PATH"
    echo.
    pause
    exit /b 1
)

echo [OK] Python encontrado!
echo.

REM Verificar se o ambiente virtual existe
if not exist "venv\" (
    echo [INFO] Criando ambiente virtual...
    python -m venv venv
    if errorlevel 1 (
        echo [ERRO] Falha ao criar ambiente virtual
        pause
        exit /b 1
    )
    echo [OK] Ambiente virtual criado!
    echo.
)

REM Ativar ambiente virtual
echo [INFO] Ativando ambiente virtual...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo [ERRO] Falha ao ativar ambiente virtual
    pause
    exit /b 1
)
echo [OK] Ambiente virtual ativado!
echo.

REM Verificar se as dependências estão instaladas
pip show Flask >nul 2>&1
if errorlevel 1 (
    echo [INFO] Instalando dependencias...
    echo Isso pode levar alguns minutos...
    echo.
    pip install -r requirements.txt
    if errorlevel 1 (
        echo [ERRO] Falha ao instalar dependencias
        pause
        exit /b 1
    )
    echo [OK] Dependencias instaladas!
    echo.
)

REM Verificar se o banco de dados existe
if not exist "salas_reunioes.db" (
    echo [INFO] Inicializando banco de dados...
    python database.py
    if errorlevel 1 (
        echo [ERRO] Falha ao inicializar banco de dados
        pause
        exit /b 1
    )
    echo [OK] Banco de dados inicializado!
    echo.
)

REM Iniciar aplicação
echo ========================================
echo  Iniciando Sistema...
echo ========================================
echo.
echo Acesse: http://localhost:5000
echo.
echo Login padrao:
echo   Email: admin@salas.com
echo   Senha: admin123
echo.
echo Pressione Ctrl+C para parar o servidor
echo ========================================
echo.

python app.py

pause
