from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from database import get_db_connection
from datetime import datetime, date, time

class User(UserMixin):
    """Modelo de usuário para autenticação"""
    
    def __init__(self, id, nome, email, senha, tipo='usuario'):
        self.id = id
        self.nome = nome
        self.email = email
        self.senha = senha
        self.tipo = tipo
    
    @staticmethod
    def get(user_id):
        """Busca usuário por ID"""
        conn = get_db_connection()
        user_data = conn.execute('SELECT * FROM usuarios WHERE id = ?', (user_id,)).fetchone()
        conn.close()
        
        if user_data:
            return User(
                id=user_data['id'],
                nome=user_data['nome'],
                email=user_data['email'],
                senha=user_data['senha'],
                tipo=user_data['tipo']
            )
        return None
    
    @staticmethod
    def get_by_email(email):
        """Busca usuário por email"""
        conn = get_db_connection()
        user_data = conn.execute('SELECT * FROM usuarios WHERE email = ?', (email,)).fetchone()
        conn.close()
        
        if user_data:
            return User(
                id=user_data['id'],
                nome=user_data['nome'],
                email=user_data['email'],
                senha=user_data['senha'],
                tipo=user_data['tipo']
            )
        return None
    
    @staticmethod
    def create(nome, email, senha, tipo='usuario'):
        """Cria novo usuário"""
        conn = get_db_connection()
        senha_hash = generate_password_hash(senha)
        
        try:
            cursor = conn.execute('''
                INSERT INTO usuarios (nome, email, senha, tipo)
                VALUES (?, ?, ?, ?)
            ''', (nome, email, senha_hash, tipo))
            conn.commit()
            user_id = cursor.lastrowid
            conn.close()
            return User.get(user_id)
        except Exception as e:
            conn.close()
            raise e
    
    def check_password(self, senha):
        """Verifica se a senha está correta"""
        return check_password_hash(self.senha, senha)
    
    def is_admin(self):
        """Verifica se o usuário é administrador"""
        return self.tipo == 'admin'


class Sala:
    """Modelo de sala de reunião"""
    
    def __init__(self, id, nome, capacidade, recursos, localizacao, ativa=1):
        self.id = id
        self.nome = nome
        self.capacidade = capacidade
        self.recursos = recursos
        self.localizacao = localizacao
        self.ativa = ativa
    
    @staticmethod
    def get_all(apenas_ativas=True):
        """Retorna todas as salas"""
        conn = get_db_connection()
        
        if apenas_ativas:
            salas = conn.execute('SELECT * FROM salas WHERE ativa = 1 ORDER BY nome').fetchall()
        else:
            salas = conn.execute('SELECT * FROM salas ORDER BY nome').fetchall()
        
        conn.close()
        return [dict(sala) for sala in salas]
    
    @staticmethod
    def get(sala_id):
        """Busca sala por ID"""
        conn = get_db_connection()
        sala = conn.execute('SELECT * FROM salas WHERE id = ?', (sala_id,)).fetchone()
        conn.close()
        return dict(sala) if sala else None
    
    @staticmethod
    def create(nome, capacidade, recursos, localizacao):
        """Cria nova sala"""
        conn = get_db_connection()
        cursor = conn.execute('''
            INSERT INTO salas (nome, capacidade, recursos, localizacao)
            VALUES (?, ?, ?, ?)
        ''', (nome, capacidade, recursos, localizacao))
        conn.commit()
        sala_id = cursor.lastrowid
        conn.close()
        return Sala.get(sala_id)
    
    @staticmethod
    def update(sala_id, nome, capacidade, recursos, localizacao):
        """Atualiza sala existente"""
        conn = get_db_connection()
        conn.execute('''
            UPDATE salas
            SET nome = ?, capacidade = ?, recursos = ?, localizacao = ?
            WHERE id = ?
        ''', (nome, capacidade, recursos, localizacao, sala_id))
        conn.commit()
        conn.close()
        return Sala.get(sala_id)
    
    @staticmethod
    def delete(sala_id):
        """Desativa sala (soft delete)"""
        conn = get_db_connection()
        conn.execute('UPDATE salas SET ativa = 0 WHERE id = ?', (sala_id,))
        conn.commit()
        conn.close()


class Agendamento:
    """Modelo de agendamento de sala"""
    
    @staticmethod
    def get_all(usuario_id=None, sala_id=None, data_inicio=None, data_fim=None):
        """Retorna agendamentos com filtros opcionais"""
        conn = get_db_connection()
        
        query = '''
            SELECT a.*, s.nome as sala_nome, u.nome as usuario_nome
            FROM agendamentos a
            JOIN salas s ON a.sala_id = s.id
            JOIN usuarios u ON a.usuario_id = u.id
            WHERE a.status = 'confirmado'
        '''
        params = []
        
        if usuario_id:
            query += ' AND a.usuario_id = ?'
            params.append(usuario_id)
        
        if sala_id:
            query += ' AND a.sala_id = ?'
            params.append(sala_id)
        
        if data_inicio:
            query += ' AND a.data >= ?'
            params.append(data_inicio)
        
        if data_fim:
            query += ' AND a.data <= ?'
            params.append(data_fim)
        
        query += ' ORDER BY a.data, a.hora_inicio'
        
        agendamentos = conn.execute(query, params).fetchall()
        conn.close()
        
        return [dict(ag) for ag in agendamentos]
    
    @staticmethod
    def get(agendamento_id):
        """Busca agendamento por ID"""
        conn = get_db_connection()
        agendamento = conn.execute('''
            SELECT a.*, s.nome as sala_nome, u.nome as usuario_nome
            FROM agendamentos a
            JOIN salas s ON a.sala_id = s.id
            JOIN usuarios u ON a.usuario_id = u.id
            WHERE a.id = ?
        ''', (agendamento_id,)).fetchone()
        conn.close()
        return dict(agendamento) if agendamento else None
    
    @staticmethod
    def check_disponibilidade(sala_id, data, hora_inicio, hora_fim, agendamento_id=None):
        """Verifica se a sala está disponível no horário"""
        conn = get_db_connection()
        
        query = '''
            SELECT COUNT(*) as conflitos
            FROM agendamentos
            WHERE sala_id = ?
            AND data = ?
            AND status = 'confirmado'
            AND (
                (hora_inicio < ? AND hora_fim > ?)
                OR (hora_inicio < ? AND hora_fim > ?)
                OR (hora_inicio >= ? AND hora_fim <= ?)
            )
        '''
        params = [sala_id, data, hora_fim, hora_inicio, hora_fim, hora_inicio, hora_inicio, hora_fim]
        
        if agendamento_id:
            query += ' AND id != ?'
            params.append(agendamento_id)
        
        result = conn.execute(query, params).fetchone()
        conn.close()
        
        return result['conflitos'] == 0
    
    @staticmethod
    def create(sala_id, usuario_id, titulo, descricao, data, hora_inicio, hora_fim):
        """Cria novo agendamento"""
        conn = get_db_connection()
        
        try:
            cursor = conn.execute('''
                INSERT INTO agendamentos (sala_id, usuario_id, titulo, descricao, data, hora_inicio, hora_fim)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (sala_id, usuario_id, titulo, descricao, data, hora_inicio, hora_fim))
            conn.commit()
            agendamento_id = cursor.lastrowid
            conn.close()
            return Agendamento.get(agendamento_id)
        except Exception as e:
            conn.close()
            raise e
    
    @staticmethod
    def cancel(agendamento_id):
        """Cancela agendamento"""
        conn = get_db_connection()
        conn.execute('''
            UPDATE agendamentos
            SET status = 'cancelado'
            WHERE id = ?
        ''', (agendamento_id,))
        conn.commit()
        conn.close()
