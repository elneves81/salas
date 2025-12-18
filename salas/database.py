import sqlite3
from datetime import datetime
import os

DATABASE_PATH = 'salas_reunioes.db'

def get_db_connection():
    """Cria conexão com o banco de dados SQLite"""
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Inicializa o banco de dados com as tabelas necessárias"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Tabela de usuários
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            senha TEXT NOT NULL,
            tipo TEXT DEFAULT 'usuario',
            criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Tabela de salas
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS salas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            capacidade INTEGER NOT NULL,
            recursos TEXT,
            localizacao TEXT,
            ativa INTEGER DEFAULT 1,
            criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Tabela de agendamentos
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS agendamentos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            sala_id INTEGER NOT NULL,
            usuario_id INTEGER NOT NULL,
            titulo TEXT NOT NULL,
            descricao TEXT,
            data DATE NOT NULL,
            hora_inicio TIME NOT NULL,
            hora_fim TIME NOT NULL,
            status TEXT DEFAULT 'confirmado',
            criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (sala_id) REFERENCES salas (id),
            FOREIGN KEY (usuario_id) REFERENCES usuarios (id)
        )
    ''')
    
    # Tabela de logs de scripts Lua
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS lua_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            script_name TEXT NOT NULL,
            evento TEXT NOT NULL,
            resultado TEXT,
            erro TEXT,
            executado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    conn.commit()
    
    # Inserir dados de exemplo
    cursor.execute("SELECT COUNT(*) as count FROM usuarios")
    if cursor.fetchone()['count'] == 0:
        # Usuário admin padrão (senha: admin123)
        from werkzeug.security import generate_password_hash
        senha_hash = generate_password_hash('admin123')
        cursor.execute('''
            INSERT INTO usuarios (nome, email, senha, tipo)
            VALUES (?, ?, ?, ?)
        ''', ('Administrador', 'admin@salas.com', senha_hash, 'admin'))
        
        # Salas de exemplo
        salas_exemplo = [
            ('Sala Executiva', 10, 'Projetor, TV 55", Videoconferência', 'Andar 1'),
            ('Sala de Treinamento', 20, 'Projetor, Quadro Branco, 20 Cadeiras', 'Andar 2'),
            ('Sala Pequena', 4, 'TV 32", Quadro Branco', 'Andar 1'),
            ('Auditório', 50, 'Projetor, Sistema de Som, Microfones', 'Andar 3'),
            ('Sala de Videoconferência', 8, 'Sistema Cisco, TV 65", Câmera HD', 'Andar 2')
        ]
        
        cursor.executemany('''
            INSERT INTO salas (nome, capacidade, recursos, localizacao)
            VALUES (?, ?, ?, ?)
        ''', salas_exemplo)
        
        conn.commit()
    
    conn.close()
    print("✅ Banco de dados inicializado com sucesso!")

if __name__ == '__main__':
    init_db()
