from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash
from datetime import datetime, timedelta
import os

from database import init_db, get_db_connection
from models import User, Sala, Agendamento
from lua_engine import lua_engine

# Inicializar aplicação Flask
app = Flask(__name__)
app.config['SECRET_KEY'] = 'sua-chave-secreta-super-segura-aqui-2024'

# Adicionar função datetime ao contexto do Jinja2
@app.context_processor
def inject_now():
    return {'now': datetime.now}

# Configurar Flask-Login
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'
login_manager.login_message = 'Por favor, faça login para acessar esta página.'

@login_manager.user_loader
def load_user(user_id):
    return User.get(user_id)

# Rota principal - redireciona para dashboard ou login
@app.route('/')
def index():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

# Rota de login
@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    
    if request.method == 'POST':
        email = request.form.get('email')
        senha = request.form.get('senha')
        
        user = User.get_by_email(email)
        
        if user and user.check_password(senha):
            login_user(user)
            flash('Login realizado com sucesso!', 'success')
            next_page = request.args.get('next')
            return redirect(next_page or url_for('dashboard'))
        else:
            flash('Email ou senha incorretos.', 'danger')
    
    return render_template('login.html')

# Rota de registro
@app.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    
    if request.method == 'POST':
        nome = request.form.get('nome')
        email = request.form.get('email')
        senha = request.form.get('senha')
        confirmar_senha = request.form.get('confirmar_senha')
        
        if senha != confirmar_senha:
            flash('As senhas não coincidem.', 'danger')
            return render_template('register.html')
        
        if User.get_by_email(email):
            flash('Este email já está cadastrado.', 'danger')
            return render_template('register.html')
        
        try:
            User.create(nome, email, senha)
            flash('Cadastro realizado com sucesso! Faça login para continuar.', 'success')
            return redirect(url_for('login'))
        except Exception as e:
            flash(f'Erro ao criar usuário: {str(e)}', 'danger')
    
    return render_template('register.html')

# Rota de logout
@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Logout realizado com sucesso!', 'success')
    return redirect(url_for('login'))

# Dashboard principal
@app.route('/dashboard')
@login_required
def dashboard():
    salas = Sala.get_all()
    hoje = datetime.now().date()
    proximos_7_dias = hoje + timedelta(days=7)
    
    # Buscar agendamentos do usuário
    meus_agendamentos = Agendamento.get_all(
        usuario_id=current_user.id,
        data_inicio=str(hoje),
        data_fim=str(proximos_7_dias)
    )
    
    return render_template('dashboard.html', 
                         salas=salas, 
                         meus_agendamentos=meus_agendamentos)

# Listar salas
@app.route('/salas')
@login_required
def listar_salas():
    salas = Sala.get_all()
    return render_template('salas.html', salas=salas)

# Ver detalhes de uma sala
@app.route('/sala/<int:sala_id>')
@login_required
def ver_sala(sala_id):
    sala = Sala.get(sala_id)
    if not sala:
        flash('Sala não encontrada.', 'danger')
        return redirect(url_for('listar_salas'))
    
    # Buscar agendamentos futuros da sala
    hoje = datetime.now().date()
    agendamentos = Agendamento.get_all(sala_id=sala_id, data_inicio=str(hoje))
    
    return render_template('sala_detalhes.html', sala=sala, agendamentos=agendamentos)

# Criar agendamento
@app.route('/agendar', methods=['GET', 'POST'])
@login_required
def criar_agendamento():
    if request.method == 'POST':
        sala_id = request.form.get('sala_id')
        titulo = request.form.get('titulo')
        descricao = request.form.get('descricao', '')
        data = request.form.get('data')
        hora_inicio = request.form.get('hora_inicio')
        hora_fim = request.form.get('hora_fim')
        
        # VALIDAÇÕES PYTHON (Garantia quando Lua não está disponível)
        try:
            from datetime import datetime, time
            import calendar
            
            # Parsear data e horas
            data_obj = datetime.strptime(data, '%Y-%m-%d').date()
            hora_inicio_obj = datetime.strptime(hora_inicio, '%H:%M').time()
            hora_fim_obj = datetime.strptime(hora_fim, '%H:%M').time()
            
            # 1. Validar data não é no passado
            hoje = datetime.now().date()
            if data_obj < hoje:
                flash('❌ Não é possível agendar em datas passadas.', 'danger')
                return redirect(url_for('criar_agendamento'))
            
            # 2. Validar final de semana
            dia_semana = data_obj.weekday()  # 0=Monday, 6=Sunday
            if dia_semana >= 5:  # Sábado ou Domingo
                flash('❌ Não é possível agendar em finais de semana.', 'danger')
                return redirect(url_for('criar_agendamento'))
            
            # 3. Validar feriados (2025-2026)
            feriados = [
                '2025-01-01', '2025-02-24', '2025-02-25', '2025-04-18', '2025-04-21',
                '2025-05-01', '2025-06-19', '2025-09-07', '2025-10-12', '2025-11-02',
                '2025-11-15', '2025-11-20', '2025-12-25',
                '2026-01-01', '2026-02-16', '2026-02-17', '2026-04-03', '2026-04-21',
                '2026-05-01', '2026-06-04', '2026-09-07', '2026-10-12', '2026-11-02',
                '2026-11-15', '2026-11-20', '2026-12-25'
            ]
            if data in feriados:
                flash('❌ Não é possível agendar em feriados.', 'danger')
                return redirect(url_for('criar_agendamento'))
            
            # 4. Validar horário de funcionamento (8h às 17h)
            hora_abertura = time(8, 0)
            hora_fechamento = time(17, 0)
            if hora_inicio_obj < hora_abertura or hora_fim_obj > hora_fechamento:
                flash('❌ Horário de funcionamento: 08:00 às 17:00.', 'danger')
                return redirect(url_for('criar_agendamento'))
            
            # 5. Validar hora fim após hora início
            if hora_fim_obj <= hora_inicio_obj:
                flash('❌ A hora de término deve ser após a hora de início.', 'danger')
                return redirect(url_for('criar_agendamento'))
            
            # 6. Validar duração (mínimo 30min, máximo 8h)
            inicio_dt = datetime.combine(data_obj, hora_inicio_obj)
            fim_dt = datetime.combine(data_obj, hora_fim_obj)
            duracao_minutos = (fim_dt - inicio_dt).total_seconds() / 60
            
            if duracao_minutos < 30:
                flash('❌ A duração mínima é de 30 minutos.', 'danger')
                return redirect(url_for('criar_agendamento'))
            
            if duracao_minutos > 480:  # 8 horas
                flash('❌ A duração máxima é de 8 horas.', 'danger')
                return redirect(url_for('criar_agendamento'))
                
        except ValueError as e:
            flash(f'❌ Formato de data/hora inválido: {str(e)}', 'danger')
            return redirect(url_for('criar_agendamento'))
        
        # Validar disponibilidade
        if not Agendamento.check_disponibilidade(sala_id, data, hora_inicio, hora_fim):
            flash('❌ Esta sala já está reservada neste horário.', 'danger')
            return redirect(url_for('criar_agendamento'))
        
        # Validação Lua (redundante, mas mantém compatibilidade)
        try:
            agendamento_data = {
                'sala_id': int(sala_id),
                'usuario_id': current_user.id,
                'titulo': titulo,
                'descricao': descricao,
                'data': data,
                'hora_inicio': hora_inicio,
                'hora_fim': hora_fim
            }
            
            validacao_lua = lua_engine.validate_agendamento(agendamento_data)
            
            if isinstance(validacao_lua, tuple) and not validacao_lua[0]:
                flash(f'❌ {validacao_lua[1]}', 'warning')
                return redirect(url_for('criar_agendamento'))
        
        except Exception as e:
            # Lua rodando em background - continua mesmo com erro
            pass
        
        # Criar agendamento
        try:
            agendamento = Agendamento.create(
                sala_id, current_user.id, titulo, descricao,
                data, hora_inicio, hora_fim
            )
            
            # Executar hook Lua
            try:
                lua_engine.run_hook('on_agendamento_criado', agendamento)
            except Exception as e:
                print(f"Erro ao executar hook: {e}")
            
            flash('Agendamento criado com sucesso!', 'success')
            return redirect(url_for('meus_agendamentos'))
        
        except Exception as e:
            flash(f'Erro ao criar agendamento: {str(e)}', 'danger')
    
    salas = Sala.get_all()
    return render_template('agendar.html', salas=salas)

# Meus agendamentos
@app.route('/meus-agendamentos')
@login_required
def meus_agendamentos():
    agendamentos = Agendamento.get_all(usuario_id=current_user.id)
    return render_template('agendamentos.html', agendamentos=agendamentos)

# Cancelar agendamento
@app.route('/cancelar/<int:agendamento_id>', methods=['POST'])
@login_required
def cancelar_agendamento(agendamento_id):
    agendamento = Agendamento.get(agendamento_id)
    
    if not agendamento:
        flash('Agendamento não encontrado.', 'danger')
        return redirect(url_for('meus_agendamentos'))
    
    if agendamento['usuario_id'] != current_user.id and not current_user.is_admin():
        flash('Você não tem permissão para cancelar este agendamento.', 'danger')
        return redirect(url_for('meus_agendamentos'))
    
    try:
        Agendamento.cancel(agendamento_id)
        
        # Executar hook Lua
        try:
            lua_engine.run_hook('on_agendamento_cancelado', agendamento)
        except Exception as e:
            print(f"Erro ao executar hook: {e}")
        
        flash('Agendamento cancelado com sucesso.', 'success')
    except Exception as e:
        flash(f'Erro ao cancelar agendamento: {str(e)}', 'danger')
    
    return redirect(url_for('meus_agendamentos'))

# API: Verificar disponibilidade
@app.route('/api/disponibilidade', methods=['POST'])
@login_required
def api_disponibilidade():
    data = request.json
    sala_id = data.get('sala_id')
    data_agendamento = data.get('data')
    hora_inicio = data.get('hora_inicio')
    hora_fim = data.get('hora_fim')
    
    disponivel = Agendamento.check_disponibilidade(
        sala_id, data_agendamento, hora_inicio, hora_fim
    )
    
    return jsonify({'disponivel': disponivel})

# API: Buscar agendamentos (para calendário)
@app.route('/api/agendamentos')
@login_required
def api_agendamentos():
    sala_id = request.args.get('sala_id')
    data_inicio = request.args.get('data_inicio')
    data_fim = request.args.get('data_fim')
    
    agendamentos = Agendamento.get_all(
        sala_id=sala_id,
        data_inicio=data_inicio,
        data_fim=data_fim
    )
    
    # Formatar para FullCalendar
    eventos = []
    for ag in agendamentos:
        eventos.append({
            'id': ag['id'],
            'title': ag['titulo'],
            'start': f"{ag['data']}T{ag['hora_inicio']}",
            'end': f"{ag['data']}T{ag['hora_fim']}",
            'backgroundColor': '#28a745' if ag['usuario_id'] == current_user.id else '#007bff',
            'extendedProps': {
                'sala': ag['sala_nome'],
                'usuario': ag['usuario_nome'],
                'descricao': ag['descricao']
            }
        })
    
    return jsonify(eventos)

# Editor de scripts Lua (apenas admin)
@app.route('/lua-editor')
@login_required
def lua_editor():
    if not current_user.is_admin():
        flash('Acesso negado. Apenas administradores.', 'danger')
        return redirect(url_for('dashboard'))
    
    return render_template('lua_editor.html')

# Executar automação Lua manualmente (apenas admin)
@app.route('/executar-automacao', methods=['POST'])
@login_required
def executar_automacao():
    if not current_user.is_admin():
        return jsonify({'error': 'Acesso negado'}), 403
    
    try:
        resultado = lua_engine.run_automation()
        return jsonify({'success': True, 'resultado': str(resultado)})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

if __name__ == '__main__':
    # Inicializar banco de dados
    if not os.path.exists('salas_reunioes.db'):
        print("Inicializando banco de dados...")
        init_db()
    
    print("🚀 Sistema de Agendamento de Salas")
    print("📍 Acesse: http://localhost:5000")
    print("👤 Login padrão: admin@salas.com / admin123")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
