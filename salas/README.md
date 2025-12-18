# 🏢 Sistema de Agendamento de Salas de Reuniões

Sistema completo de agendamento de salas de reuniões desenvolvido em **Python (Flask)** com integração **Lua** para validações customizadas e automação.

## 🚀 Características

### Tecnologias Principais
- **Backend**: Python 3.x + Flask
- **Banco de Dados**: SQLite
- **Scripts Customizados**: Lua (via Lupa)
- **Frontend**: HTML5, CSS3, JavaScript
- **Calendário**: FullCalendar.js
- **Autenticação**: Flask-Login

### Funcionalidades

#### 👤 Gestão de Usuários
- ✅ Sistema de registro e login
- ✅ Autenticação segura com hash de senhas
- ✅ Perfis de usuário (admin e usuário comum)
- ✅ Sessões persistentes

#### 🏢 Gestão de Salas
- ✅ Cadastro de salas com capacidade e recursos
- ✅ Visualização detalhada de cada sala
- ✅ Filtros por capacidade e localização
- ✅ Status de disponibilidade em tempo real

#### 📅 Agendamentos
- ✅ Criação de agendamentos com validação
- ✅ Calendário interativo (mensal, semanal, diário)
- ✅ Verificação automática de conflitos
- ✅ Cancelamento de agendamentos
- ✅ Visualização de agendamentos por usuário

#### 🔧 Integração Lua (Diferencial!)
- ✅ **Validações Customizadas**: Scripts Lua validam regras de negócio
- ✅ **Hooks de Eventos**: Executados em criação/cancelamento
- ✅ **Automação**: Tarefas agendadas (limpeza, relatórios)
- ✅ **Editor Lua**: Interface para administradores

### Scripts Lua Incluídos

#### 1. `validation_rules.lua`
Validações customizadas para agendamentos:
- Horário comercial (8h-20h)
- Duração mínima (30 min) e máxima (8h)
- Validação de título (mínimo 5 caracteres)
- Regras de capacidade

#### 2. `hooks.lua`
Hooks para eventos do sistema:
- `on_agendamento_criado()`: Executado após criar agendamento
- `on_agendamento_cancelado()`: Executado ao cancelar
- `before_agendamento_criado()`: Validação pré-criação
- Geração de relatórios e estatísticas

#### 3. `automation.lua`
Automação e tarefas periódicas:
- Limpeza de dados antigos
- Envio de lembretes
- Geração de estatísticas
- Verificação de integridade

## 📦 Instalação

### Pré-requisitos
- Python 3.8 ou superior
- pip (gerenciador de pacotes Python)

### Passo a Passo

1. **Clone ou baixe o repositório**
```bash
cd salas
```

2. **Crie um ambiente virtual (recomendado)**
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

3. **Instale as dependências**
```bash
pip install -r requirements.txt
```

4. **Inicialize o banco de dados**
```bash
python database.py
```

5. **Execute a aplicação**
```bash
python app.py
```

6. **Acesse o sistema**
```
http://localhost:5000
```

## 🔐 Credenciais Padrão

**Administrador:**
- Email: `admin@salas.com`
- Senha: `admin123`

## 📁 Estrutura do Projeto

```
salas/
├── app.py                      # Aplicação Flask principal
├── database.py                 # Configuração do banco de dados
├── models.py                   # Modelos de dados (User, Sala, Agendamento)
├── lua_engine.py              # Motor de integração Lua
├── requirements.txt           # Dependências Python
├── README.md                  # Documentação
│
├── lua_scripts/               # Scripts Lua
│   ├── validation_rules.lua   # Regras de validação
│   ├── hooks.lua             # Hooks de eventos
│   └── automation.lua        # Automação
│
├── static/                    # Arquivos estáticos
│   ├── css/
│   │   └── style.css         # Estilos CSS
│   └── js/
│       └── main.js           # JavaScript principal
│
└── templates/                 # Templates HTML
    ├── base.html             # Template base
    ├── login.html            # Página de login
    ├── register.html         # Página de registro
    ├── dashboard.html        # Dashboard principal
    ├── salas.html            # Lista de salas
    ├── sala_detalhes.html    # Detalhes da sala
    ├── agendar.html          # Formulário de agendamento
    ├── agendamentos.html     # Meus agendamentos
    └── lua_editor.html       # Editor de scripts Lua
```

## 🎨 Interface

### Design Moderno
- Gradientes e animações suaves
- Responsivo (mobile-friendly)
- Cards com hover effects
- Ícones Font Awesome
- Paleta de cores profissional

### Componentes
- Navbar com navegação intuitiva
- Dashboard com estatísticas
- Calendário interativo
- Formulários validados
- Alertas e notificações
- Tabelas responsivas

## 🔧 API Lua

### Funções Python Disponíveis no Lua

#### `log(message, level)`
Registra mensagens no console.
```lua
log("Mensagem de teste", "INFO")
log("Atenção!", "WARNING")
log("Erro crítico", "ERROR")
```

#### `query_db(query, params)`
Executa consultas SQL.
```lua
local result = query_db("SELECT * FROM salas WHERE ativa = 1")
local sala = query_db("SELECT * FROM salas WHERE id = ?", {sala_id})
```

#### `now()`
Retorna timestamp atual.
```lua
local timestamp = now()
log("Timestamp: " .. timestamp, "INFO")
```

## 📊 Banco de Dados

### Tabelas

#### `usuarios`
- id, nome, email, senha, tipo, criado_em

#### `salas`
- id, nome, capacidade, recursos, localizacao, ativa, criado_em

#### `agendamentos`
- id, sala_id, usuario_id, titulo, descricao, data, hora_inicio, hora_fim, status, criado_em

#### `lua_logs`
- id, script_name, evento, resultado, erro, executado_em

## 🛠️ Desenvolvimento

### Adicionar Nova Sala
```python
from models import Sala
sala = Sala.create(
    nome="Sala Nova",
    capacidade=15,
    recursos="Projetor, Quadro",
    localizacao="Andar 3"
)
```

### Criar Script Lua Customizado
1. Crie arquivo em `lua_scripts/`
2. Defina funções Lua
3. Use API Python disponível
4. Teste via Editor Lua

### Modificar Validações
Edite `lua_scripts/validation_rules.lua`:
```lua
function validate_agendamento(agendamento)
    -- Suas regras customizadas aqui
    return true, "Validação OK"
end
```

## 🔒 Segurança

- ✅ Senhas com hash (Werkzeug)
- ✅ Proteção CSRF
- ✅ Sessões seguras
- ✅ Validação de entrada
- ✅ Sandbox Lua isolado
- ✅ SQL parametrizado

## 📈 Melhorias Futuras

- [ ] Notificações por email
- [ ] Integração com Google Calendar
- [ ] Exportação de relatórios (PDF/Excel)
- [ ] Sistema de aprovação de agendamentos
- [ ] Recorrência de reuniões
- [ ] Chat em tempo real
- [ ] API REST completa
- [ ] Testes automatizados

## 🤝 Contribuindo

Contribuições são bem-vindas! Sinta-se à vontade para:
- Reportar bugs
- Sugerir novas funcionalidades
- Melhorar documentação
- Criar novos scripts Lua

## 📝 Licença

Este projeto é de código aberto e está disponível para uso educacional e comercial.

## 👨‍💻 Autor

Sistema desenvolvido com ❤️ usando Python + Lua

## 🆘 Suporte

Para dúvidas ou problemas:
1. Verifique a documentação
2. Consulte os exemplos de código
3. Teste os scripts Lua no editor

---

**🚀 Powered by Python + Lua + Flask**

*Sistema completo, moderno e extensível para gestão de salas de reuniões!*
