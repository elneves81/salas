try:
    import lupa
    from lupa import LuaRuntime
    LUPA_AVAILABLE = True
except ImportError:
    LUPA_AVAILABLE = False
    print("⚠️  Lupa não disponível. Funcionalidades Lua desabilitadas.")

import os
import json
from datetime import datetime
from database import get_db_connection

class LuaEngine:
    """Motor Lua para executar scripts de validação e automação"""
    
    def __init__(self):
        if LUPA_AVAILABLE:
            self.lua = LuaRuntime(unpack_returned_tuples=True)
            self.scripts_dir = 'lua_scripts'
            self._setup_lua_environment()
        else:
            self.lua = None
            self.scripts_dir = None
    
    def _setup_lua_environment(self):
        """Configura o ambiente Lua com funções Python disponíveis"""
        
        # Função para logging
        def lua_log(message, level="INFO"):
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            print(f"[LUA {level}] {timestamp}: {message}")
            return True
        
        # Função para consultar banco de dados
        def lua_query_db(query, params=None):
            try:
                conn = get_db_connection()
                cursor = conn.cursor()
                if params:
                    cursor.execute(query, params)
                else:
                    cursor.execute(query)
                results = [dict(row) for row in cursor.fetchall()]
                conn.close()
                return json.dumps(results)
            except Exception as e:
                return json.dumps({"error": str(e)})
        
        # Função para obter data/hora atual
        def lua_now():
            return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Registrar funções no ambiente Lua
        self.lua.globals().log = lua_log
        self.lua.globals().query_db = lua_query_db
        self.lua.globals().now = lua_now
        self.lua.globals().json = self.lua.eval('{parse = function(s) return s end}')
    
    def load_script(self, script_name):
        """Carrega um script Lua do diretório lua_scripts"""
        script_path = os.path.join(self.scripts_dir, script_name)
        
        if not os.path.exists(script_path):
            raise FileNotFoundError(f"Script Lua não encontrado: {script_path}")
        
        with open(script_path, 'r', encoding='utf-8') as f:
            script_content = f.read()
        
        return script_content
    
    def execute_script(self, script_name, function_name=None, *args):
        """Executa um script Lua e opcionalmente chama uma função específica"""
        if not LUPA_AVAILABLE or not self.lua:
            print("⚠️  Lua não disponível. Pulando execução de script.")
            return True
            
        try:
            script_content = self.load_script(script_name)
            self.lua.execute(script_content)
            
            if function_name:
                lua_function = self.lua.globals()[function_name]
                if lua_function:
                    result = lua_function(*args)
                    self._log_execution(script_name, function_name, "sucesso", str(result))
                    return result
                else:
                    raise ValueError(f"Função '{function_name}' não encontrada no script")
            
            self._log_execution(script_name, "execute", "sucesso", "Script executado")
            return True
            
        except Exception as e:
            self._log_execution(script_name, function_name or "execute", "erro", str(e))
            raise e
    
    def validate_agendamento(self, agendamento_data):
        """Executa validações Lua para um agendamento"""
        if not LUPA_AVAILABLE or not self.lua:
            return True  # Sem Lua, permite o agendamento
            
        try:
            # Converte dados Python para formato que Lua pode usar
            lua_table = self.lua.table_from(agendamento_data)
            
            # Executa script de validação
            result = self.execute_script(
                'validation_rules.lua',
                'validate_agendamento',
                lua_table
            )
            
            return result
            
        except Exception as e:
            print(f"Erro na validação Lua: {e}")
            return True  # Em caso de erro, permite o agendamento
    
    def run_hook(self, hook_name, data):
        """Executa um hook Lua para eventos do sistema"""
        try:
            lua_table = self.lua.table_from(data)
            result = self.execute_script(
                'hooks.lua',
                hook_name,
                lua_table
            )
            return result
        except Exception as e:
            print(f"Erro ao executar hook '{hook_name}': {e}")
            return None
    
    def run_automation(self):
        """Executa scripts de automação"""
        try:
            result = self.execute_script('automation.lua', 'run_daily_tasks')
            return result
        except Exception as e:
            print(f"Erro na automação: {e}")
            return None
    
    def _log_execution(self, script_name, evento, resultado, detalhes):
        """Registra execução de script no banco de dados"""
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            
            if resultado == "erro":
                cursor.execute('''
                    INSERT INTO lua_logs (script_name, evento, erro)
                    VALUES (?, ?, ?)
                ''', (script_name, evento, detalhes))
            else:
                cursor.execute('''
                    INSERT INTO lua_logs (script_name, evento, resultado)
                    VALUES (?, ?, ?)
                ''', (script_name, evento, detalhes))
            
            conn.commit()
            conn.close()
        except Exception as e:
            print(f"Erro ao registrar log: {e}")

# Instância global do motor Lua
lua_engine = LuaEngine()
