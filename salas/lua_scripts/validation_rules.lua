-- Script Lua para validação de agendamentos
-- Este script contém regras customizáveis de negócio

-- Função principal de validação
function validate_agendamento(agendamento)
    log("Iniciando validação Lua do agendamento", "INFO")
    
    -- Validação 1: Horário comercial (8h às 20h)
    local hora_inicio = agendamento.hora_inicio
    local hora_fim = agendamento.hora_fim
    
    local hora_inicio_num = tonumber(string.sub(hora_inicio, 1, 2))
    local hora_fim_num = tonumber(string.sub(hora_fim, 1, 2))
    
    if hora_inicio_num < 8 or hora_fim_num > 20 then
        log("Validação falhou: Horário fora do comercial (8h-20h)", "WARNING")
        return false, "Agendamentos permitidos apenas entre 8h e 20h"
    end
    
    -- Validação 2: Duração mínima de 30 minutos
    local duracao_minutos = calcular_duracao(hora_inicio, hora_fim)
    
    if duracao_minutos < 30 then
        log("Validação falhou: Duração menor que 30 minutos", "WARNING")
        return false, "Agendamento deve ter no mínimo 30 minutos"
    end
    
    -- Validação 3: Duração máxima de 8 horas
    if duracao_minutos > 480 then
        log("Validação falhou: Duração maior que 8 horas", "WARNING")
        return false, "Agendamento não pode exceder 8 horas"
    end
    
    -- Validação 4: Título não pode estar vazio
    if not agendamento.titulo or agendamento.titulo == "" then
        log("Validação falhou: Título vazio", "WARNING")
        return false, "O título do agendamento é obrigatório"
    end
    
    -- Validação 5: Título deve ter no mínimo 5 caracteres
    if string.len(agendamento.titulo) < 5 then
        log("Validação falhou: Título muito curto", "WARNING")
        return false, "O título deve ter no mínimo 5 caracteres"
    end
    
    -- Validação 6: Não permitir agendamentos em finais de semana (opcional)
    -- Descomente as linhas abaixo para ativar
    -- local dia_semana = obter_dia_semana(agendamento.data)
    -- if dia_semana == 0 or dia_semana == 6 then
    --     log("Validação falhou: Agendamento em final de semana", "WARNING")
    --     return false, "Agendamentos não permitidos em finais de semana"
    -- end
    
    log("Validação Lua concluída com sucesso", "INFO")
    return true, "Validação aprovada"
end

-- Função auxiliar para calcular duração em minutos
function calcular_duracao(hora_inicio, hora_fim)
    local h_inicio = tonumber(string.sub(hora_inicio, 1, 2))
    local m_inicio = tonumber(string.sub(hora_inicio, 4, 5))
    
    local h_fim = tonumber(string.sub(hora_fim, 1, 2))
    local m_fim = tonumber(string.sub(hora_fim, 4, 5))
    
    local minutos_inicio = h_inicio * 60 + m_inicio
    local minutos_fim = h_fim * 60 + m_fim
    
    return minutos_fim - minutos_inicio
end

-- Função auxiliar para obter dia da semana (0=domingo, 6=sábado)
function obter_dia_semana(data)
    -- Formato esperado: YYYY-MM-DD
    local ano = tonumber(string.sub(data, 1, 4))
    local mes = tonumber(string.sub(data, 6, 7))
    local dia = tonumber(string.sub(data, 9, 10))
    
    -- Algoritmo de Zeller para calcular dia da semana
    if mes < 3 then
        mes = mes + 12
        ano = ano - 1
    end
    
    local q = dia
    local m = mes
    local k = ano % 100
    local j = math.floor(ano / 100)
    
    local h = (q + math.floor(13 * (m + 1) / 5) + k + math.floor(k / 4) + math.floor(j / 4) - 2 * j) % 7
    
    -- Converter para formato 0=domingo
    return (h + 6) % 7
end

-- Função para validar capacidade da sala
function validate_capacidade(sala_id, num_participantes)
    log("Validando capacidade da sala " .. sala_id, "INFO")
    
    -- Consultar capacidade da sala no banco
    local query = "SELECT capacidade FROM salas WHERE id = " .. sala_id
    local result = query_db(query)
    
    -- Parse do resultado JSON (simplificado)
    -- Em produção, usar biblioteca JSON adequada
    
    log("Validação de capacidade concluída", "INFO")
    return true
end

-- Função para aplicar regras de prioridade
function check_prioridade_usuario(usuario_id)
    log("Verificando prioridade do usuário " .. usuario_id, "INFO")
    
    -- Usuários VIP podem ter prioridade
    -- Implementar lógica conforme necessário
    
    return true
end

-- Mensagem de inicialização
log("Script de validação Lua carregado com sucesso!", "INFO")
