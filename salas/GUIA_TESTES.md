# 🧪 Guia Completo de Testes - Sistema de Agendamento de Salas

## 📋 Pré-requisitos para Testes

### 1. Instalar Python
- Baixe Python 3.8+ de: https://www.python.org/downloads/
- **IMPORTANTE**: Marque "Add Python to PATH" durante instalação
- Reinicie o terminal após instalação

### 2. Verificar Instalação
```bash
python --version
# Deve mostrar: Python 3.8.x ou superior
```

## 🚀 Inicialização Rápida

### Opção 1: Script Automático (Windows)
```bash
# Duplo clique em:
iniciar.bat
```

### Opção 2: Manual
```bash
# 1. Criar ambiente virtual
python -m venv venv

# 2. Ativar (Windows)
venv\Scripts\activate

# 3. Instalar dependências
pip install -r requirements.txt

# 4. Inicializar banco
python database.py

# 5. Executar
python app.py
```

## ✅ Checklist de Testes

### FASE 1: Inicialização (5 min)

- [ ] **1.1 Banco de Dados**
  ```bash
  python database.py
  ```
  - Deve criar arquivo `salas_reunioes.db`
  - Deve mostrar: "✅ Banco de dados inicializado com sucesso!"
  - Verificar se arquivo existe: `dir salas_reunioes.db`

- [ ] **1.2 Iniciar Aplicação**
  ```bash
  python app.py
  ```
  - Deve mostrar:
    ```
    🚀 Sistema de Agendamento de Salas
    📍 Acesse: http://localhost:5000
    👤 Login padrão: admin@salas.com / admin123
    🔧 Integração Lua ativa!
    ```
  - Servidor deve estar rodando sem erros

- [ ] **1.3 Acessar no Navegador**
  - Abrir: http://localhost:5000
  - Deve redirecionar para página de login
  - Página deve carregar sem erros 404

---

### FASE 2: Autenticação (10 min)

- [ ] **2.1 Login com Credenciais Corretas**
  - Email: `admin@salas.com`
  - Senha: `admin123`
  - Deve mostrar: "Login realizado com sucesso!"
  - Deve redirecionar para dashboard

- [ ] **2.2 Login com Credenciais Incorretas**
  - Email: `teste@teste.com`
  - Senha: `senha_errada`
  - Deve mostrar: "Email ou senha incorretos"
  - Deve permanecer na página de login

- [ ] **2.3 Registro de Novo Usuário**
  - Clicar em "Cadastre-se aqui"
  - Preencher:
    - Nome: "Usuário Teste"
    - Email: "teste@teste.com"
    - Senha: "teste123"
    - Confirmar Senha: "teste123"
  - Deve mostrar: "Cadastro realizado com sucesso!"
  - Deve redirecionar para login

- [ ] **2.4 Login com Novo Usuário**
  - Email: `teste@teste.com`
  - Senha: `teste123`
  - Deve fazer login com sucesso

- [ ] **2.5 Logout**
  - Clicar em "Sair"
  - Deve mostrar: "Logout realizado com sucesso!"
  - Deve redirecionar para login

---

### FASE 3: Dashboard (10 min)

- [ ] **3.1 Visualização do Dashboard**
  - Fazer login como admin
  - Verificar elementos:
    - [ ] Estatísticas (Salas Disponíveis, Meus Agendamentos, Reuniões Hoje)
    - [ ] Ações Rápidas (botões funcionais)
    - [ ] Calendário carregando
    - [ ] Lista de salas disponíveis

- [ ] **3.2 Navegação**
  - Testar todos os links do menu:
    - [ ] Dashboard
    - [ ] Salas
    - [ ] Novo Agendamento
    - [ ] Meus Agendamentos
    - [ ] Editor Lua (apenas admin)

- [ ] **3.3 Calendário**
  - Verificar se calendário carrega
  - Testar navegação (mês anterior/próximo)
  - Testar visualizações (Mês/Semana/Dia)

---

### FASE 4: Gestão de Salas (15 min)

- [ ] **4.1 Listar Salas**
  - Ir para "Salas"
  - Deve mostrar 5 salas de exemplo:
    - [ ] Sala Executiva (10 pessoas)
    - [ ] Sala de Treinamento (20 pessoas)
    - [ ] Sala Pequena (4 pessoas)
    - [ ] Auditório (50 pessoas)
    - [ ] Sala de Videoconferência (8 pessoas)

- [ ] **4.2 Busca de Salas**
  - Testar campo de busca:
    - Buscar "Executiva" → deve filtrar
    - Buscar "Andar 1" → deve filtrar por localização
    - Limpar busca → deve mostrar todas

- [ ] **4.3 Filtro por Capacidade**
  - Testar filtros:
    - [ ] 1-5 pessoas
    - [ ] 6-10 pessoas
    - [ ] 11-20 pessoas
    - [ ] 21+ pessoas

- [ ] **4.4 Detalhes da Sala**
  - Clicar em "Detalhes" de uma sala
  - Verificar:
    - [ ] Nome e localização
    - [ ] Capacidade
    - [ ] Recursos listados
    - [ ] Próximos agendamentos (vazio inicialmente)
    - [ ] Botão "Agendar Esta Sala"

---

### FASE 5: Agendamentos (20 min)

- [ ] **5.1 Criar Agendamento Válido**
  - Ir para "Novo Agendamento"
  - Preencher:
    - Sala: "Sala Executiva"
    - Título: "Reunião de Planejamento"
    - Descrição: "Planejamento trimestral"
    - Data: Amanhã
    - Hora Início: 10:00
    - Hora Fim: 11:00
  - Clicar "Confirmar Agendamento"
  - Deve mostrar: "Agendamento criado com sucesso!"
  - Verificar no terminal: logs Lua de validação

- [ ] **5.2 Validação Lua - Horário Comercial**
  - Tentar criar agendamento:
    - Hora Início: 07:00 (antes das 8h)
    - Hora Fim: 08:00
  - Deve mostrar: "Horário fora do comercial (8h-20h)"

- [ ] **5.3 Validação Lua - Duração Mínima**
  - Tentar criar agendamento:
    - Hora Início: 10:00
    - Hora Fim: 10:15 (15 minutos)
  - Deve mostrar: "Agendamento deve ter no mínimo 30 minutos"

- [ ] **5.4 Validação Lua - Título Curto**
  - Tentar criar agendamento:
    - Título: "Test" (4 caracteres)
  - Deve mostrar: "O título deve ter no mínimo 5 caracteres"

- [ ] **5.5 Conflito de Horário**
  - Criar primeiro agendamento: 14:00-15:00
  - Tentar criar segundo na mesma sala: 14:30-15:30
  - Deve mostrar: "Esta sala já está reservada neste horário"

- [ ] **5.6 Verificação de Disponibilidade em Tempo Real**
  - No formulário de agendamento
  - Preencher todos os campos
  - Verificar se aparece badge:
    - Verde: "✓ Horário disponível"
    - Vermelho: "✗ Horário indisponível"

---

### FASE 6: Meus Agendamentos (10 min)

- [ ] **6.1 Listar Agendamentos**
  - Ir para "Meus Agendamentos"
  - Verificar:
    - [ ] Estatísticas (Total, Hoje, Próximos)
    - [ ] Tabela com agendamentos
    - [ ] Informações completas (título, sala, data, horário)

- [ ] **6.2 Cancelar Agendamento**
  - Clicar em "Cancelar" em um agendamento
  - Confirmar no popup
  - Deve mostrar: "Agendamento cancelado com sucesso"
  - Verificar no terminal: log Lua do hook de cancelamento
  - Agendamento deve sumir da lista

- [ ] **6.3 Visualização no Calendário**
  - Voltar ao Dashboard
  - Verificar se agendamentos aparecem no calendário
  - Clicar em um evento
  - Deve mostrar popup com detalhes

---

### FASE 7: Integração Lua (15 min)

- [ ] **7.1 Editor Lua (Admin)**
  - Fazer login como admin
  - Ir para "Editor Lua"
  - Verificar:
    - [ ] 3 scripts listados
    - [ ] validation_rules.lua
    - [ ] hooks.lua
    - [ ] automation.lua
    - [ ] Documentação da API
    - [ ] Exemplos de código

- [ ] **7.2 Executar Automação Manual**
  - No Editor Lua
  - Clicar "Executar Automação"
  - Verificar no terminal:
    - [ ] Logs Lua sendo executados
    - [ ] "=== Iniciando tarefas diárias de automação ==="
    - [ ] "=== Tarefas diárias concluídas ==="
  - Deve mostrar: "Automação Lua executada com sucesso!"

- [ ] **7.3 Logs de Execução Lua**
  - Verificar no terminal durante uso:
    - [ ] Logs de validação
    - [ ] Logs de hooks
    - [ ] Logs de automação
  - Formato: `[LUA INFO] timestamp: mensagem`

- [ ] **7.4 Acesso Negado (Usuário Normal)**
  - Fazer logout
  - Login como usuário teste
  - Tentar acessar: http://localhost:5000/lua-editor
  - Deve mostrar: "Acesso negado. Apenas administradores."

---

### FASE 8: API Endpoints (10 min)

- [ ] **8.1 API de Disponibilidade**
  - Abrir DevTools (F12) → Network
  - Preencher formulário de agendamento
  - Verificar requisição POST para `/api/disponibilidade`
  - Resposta deve ser: `{"disponivel": true/false}`

- [ ] **8.2 API de Agendamentos**
  - No calendário
  - Verificar requisição GET para `/api/agendamentos`
  - Resposta deve ser array de eventos JSON
  - Formato FullCalendar

- [ ] **8.3 API de Automação**
  - Como admin, executar automação
  - Verificar requisição POST para `/executar-automacao`
  - Resposta: `{"success": true, "resultado": "..."}`

---

### FASE 9: Interface e UX (15 min)

- [ ] **9.1 Design Responsivo**
  - Testar em diferentes tamanhos:
    - [ ] Desktop (1920px)
    - [ ] Laptop (1366px)
    - [ ] Tablet (768px) - F12 → Device Toolbar
    - [ ] Mobile (375px) - F12 → Device Toolbar
  - Verificar:
    - [ ] Menu adaptável
    - [ ] Cards reorganizados
    - [ ] Tabelas com scroll horizontal
    - [ ] Botões em largura total

- [ ] **9.2 Animações**
  - Verificar animações suaves:
    - [ ] Fade-in ao carregar páginas
    - [ ] Hover effects nos cards
    - [ ] Transições de botões
    - [ ] Alertas com fade-out

- [ ] **9.3 Alertas**
  - Verificar alertas auto-close (5 segundos)
  - Cores corretas:
    - [ ] Verde: sucesso
    - [ ] Vermelho: erro
    - [ ] Amarelo: aviso
    - [ ] Azul: informação

- [ ] **9.4 Ícones e Tipografia**
  - Verificar Font Awesome carregando
  - Verificar fontes legíveis
  - Verificar contraste de cores

---

### FASE 10: Segurança (10 min)

- [ ] **10.1 Proteção de Rotas**
  - Fazer logout
  - Tentar acessar: http://localhost:5000/dashboard
  - Deve redirecionar para login
  - Mensagem: "Por favor, faça login para acessar esta página"

- [ ] **10.2 Validação de Senhas**
  - Tentar registrar com senhas diferentes
  - Deve mostrar: "As senhas não coincidem"

- [ ] **10.3 Email Duplicado**
  - Tentar registrar com email já existente
  - Deve mostrar: "Este email já está cadastrado"

- [ ] **10.4 Permissões Admin**
  - Como usuário normal
  - Tentar acessar Editor Lua
  - Deve negar acesso

---

### FASE 11: Banco de Dados (5 min)

- [ ] **11.1 Verificar Tabelas**
  - Instalar DB Browser for SQLite (opcional)
  - Abrir `salas_reunioes.db`
  - Verificar tabelas:
    - [ ] usuarios (1 admin + usuários criados)
    - [ ] salas (5 salas)
    - [ ] agendamentos (agendamentos criados)
    - [ ] lua_logs (logs de execução)

- [ ] **11.2 Integridade**
  - Verificar relacionamentos
  - Verificar dados consistentes

---

### FASE 12: Performance (5 min)

- [ ] **12.1 Tempo de Carregamento**
  - Páginas devem carregar em < 2 segundos
  - Calendário deve renderizar rapidamente

- [ ] **12.2 Consultas**
  - Verificar no terminal tempo de queries
  - Não deve haver queries lentas

- [ ] **12.3 Memória**
  - Verificar uso de memória estável
  - Não deve haver memory leaks

---

## 🐛 Bugs Conhecidos e Soluções

### Problema: Erro ao instalar lupa
**Solução Windows:**
```bash
# Instalar Microsoft C++ Build Tools
# https://visualstudio.microsoft.com/visual-cpp-build-tools/
```

### Problema: Porta 5000 em uso
**Solução:**
```python
# Editar app.py, linha final:
app.run(debug=True, host='0.0.0.0', port=5001)
```

### Problema: Calendário não carrega
**Solução:**
- Verificar conexão com internet (CDN FullCalendar)
- Verificar console do navegador (F12)

---

## 📊 Relatório de Testes

### Template de Relatório

```
DATA: ___/___/______
TESTADOR: _______________

RESUMO:
- Total de testes: 100+
- Testes passados: ___
- Testes falhados: ___
- Taxa de sucesso: ___%

BUGS ENCONTRADOS:
1. [Descrição do bug]
   - Severidade: Alta/Média/Baixa
   - Passos para reproduzir:
   - Comportamento esperado:
   - Comportamento atual:

2. [...]

MELHORIAS SUGERIDAS:
1. [Sugestão]
2. [...]

CONCLUSÃO:
[Sistema aprovado/reprovado para produção]
```

---

## ✅ Critérios de Aprovação

Para o sistema ser aprovado, deve ter:

- [ ] **100% dos testes de autenticação** passando
- [ ] **100% dos testes de agendamento** passando
- [ ] **100% das validações Lua** funcionando
- [ ] **95%+ dos testes de interface** passando
- [ ] **Sem bugs críticos** (que impedem uso)
- [ ] **Performance aceitável** (< 2s carregamento)

---

## 🎉 Conclusão

Após completar todos os testes:

1. ✅ Preencher relatório de testes
2. ✅ Documentar bugs encontrados
3. ✅ Corrigir bugs críticos
4. ✅ Validar correções
5. ✅ Aprovar para produção

**Sistema pronto para uso!** 🚀

---

*Tempo estimado total de testes: 2-3 horas*
*Recomendado: Testar com 2+ pessoas*
