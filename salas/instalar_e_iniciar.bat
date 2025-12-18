@echo off
echo ========================================
echo  INSTALACAO AUTOMATICA
echo  Sistema de Agendamento de Salas
echo ========================================
echo.

REM Verificar se Python está instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo [!] Python nao encontrado!
    echo.
    echo Vou abrir a pagina de download do Python...
    echo.
    echo IMPORTANTE:
    echo 1. Baixe Python 3.8 ou superior
    echo 2. Durante instalacao, MARQUE "Add Python to PATH"
    echo 3. Apos instalar, REINICIE este script
    echo.
    pause
    start https://www.python.org/downloads/
    exit /b 1
)

echo [OK] Python encontrado!
python --version
echo.

REM Criar ambiente virtual se não existir
if not exist "venv\" (
    echo [INFO] Criando ambiente virtual...
    python -m venv venv
    if errorlevel 1 (
        echo [ERRO] Falha ao criar ambiente virtual
        echo.
        echo Tente executar manualmente:
        echo   python -m venv venv
        echo.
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

REM Atualizar pip
echo [INFO] Atualizando pip...
python -m pip install --upgrade pip --quiet
echo [OK] pip atualizado!
echo.

REM Instalar dependências
echo [INFO] Instalando dependencias...
echo Isso pode levar alguns minutos...
echo.

echo Instalando Flask...
pip install Flask==3.0.0 --quiet
if errorlevel 1 (
    echo [ERRO] Falha ao instalar Flask
    pause
    exit /b 1
)

echo Instalando Flask-Login...
pip install Flask-Login==0.6.3 --quiet
if errorlevel 1 (
    echo [ERRO] Falha ao instalar Flask-Login
    pause
    exit /b 1
)

echo Instalando Werkzeug...
pip install Werkzeug==3.0.1 --quiet
if errorlevel 1 (
    echo [ERRO] Falha ao instalar Werkzeug
    pause
    exit /b 1
)

echo Instalando python-dateutil...
pip install python-dateutil==2.8.2 --quiet
if errorlevel 1 (
    echo [ERRO] Falha ao instalar python-dateutil
    pause
    exit /b 1
)

echo.
echo Instalando lupa (integracao Lua)...
echo NOTA: Pode demorar mais e pode precisar de C++ Build Tools
pip install lupa==2.0
if errorlevel 1 (
    echo.
    echo [AVISO] Falha ao instalar lupa
    echo.
    echo O sistema funcionara, mas SEM integracao Lua.
    echo.
    echo Para instalar lupa:
    echo 1. Instale Microsoft C++ Build Tools
    echo 2. https://visualstudio.microsoft.com/visual-cpp-build-tools/
    echo 3. Execute este script novamente
    echo.
    echo Pressione qualquer tecla para continuar SEM Lua...
    pause >nul
)

echo.
echo [OK] Dependencias instaladas!
echo.

REM Inicializar banco de dados
if not exist "salas_reunioes.db" (
    echo [INFO] Inicializando banco de dados...
    python database.py
    if errorlevel 1 (
        echo [ERRO] Falha ao inicializar banco de dados
        pause
        exit /b 1
    )
    echo.
)

REM Iniciar aplicação
echo ========================================
echo  SISTEMA PRONTO!
echo ========================================
echo.
echo O navegador abrira automaticamente em 3 segundos...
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

REM Aguardar 3 segundos e abrir navegador
timeout /t 3 /nobreak >nul
start http://localhost:5000

REM Iniciar servidor
python app.py

pause
