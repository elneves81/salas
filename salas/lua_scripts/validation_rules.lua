-- Script Lua para validação de agendamentos
-- Este script contém regras customizáveis de negócio

-- Lista de feriados nacionais brasileiros 2026
local feriados_2026 = {
    "2026-01-01",  -- Ano Novo
    "2026-02-16",  -- Carnaval (segunda)
    "2026-02-17",  -- Carnaval (terça)
    "2026-04-03",  -- Sexta-feira Santa
    "2026-04-21",  -- Tiradentes
    "2026-05-01",  -- Dia do Trabalho
    "2026-06-04",  -- Corpus Christi
    "2026-09-07",  -- Independência
    "2026-10-12",  -- Nossa Senhora Aparecida
    "2026-11-02",  -- Finados
    "2026-11-15",  -- Proclamação da República
    "2026-12-25",  -- Natal
}

-- Função principal de validação
function validate_agendamento(agendamento)
    log("Iniciando validação Lua do agendamento", "INFO")
    
    -- Validação 1: Data não pode ser anterior à data atual
    local data_agendamento = agendamento.data
    local data_atual = now()
    local data_atual_str = string.sub(data_atual, 1, 10)
    
    if data_agendamento < data_atual_str then
        log("Validação falhou: Data no passado", "WARNING")
        return false, "Não é possível agendar em datas passadas. Por favor, selecione uma data futura."
    end
    
    -- Validação 2: Não permitir agendamentos em finais de semana
    local dia_semana = obter_dia_semana(data_agendamento)
    if dia_semana == 0 then
        log("Validação falhou: Agendamento no domingo", "WARNING")
        return false, "Agendamentos não são permitidos aos domingos. Por favor, escolha um dia útil."
    end
    if dia_semana == 6 then
        log("Validação falhou: Agendamento no sábado", "WARNING")
        return false, "Agendamentos não são permitidos aos sábados. Por favor, escolha um dia útil."
    end
    
    -- Validação 3: Não permitir agendamentos em feriados
    if eh_feriado(data_agendamento) then
        log("Validação falhou: Agendamento em feriado", "WARNING")
        return false, "Esta data é um feriado. Agendamentos não são permitidos em feriados."
    end
    
    -- Validação 4: Horário comercial (8h às 17h)
    local hora_inicio = agendamento.hora_inicio
    local hora_fim = agendamento.hora_fim
    
    local hora_inicio_num = tonumber(string.sub(hora_inicio, 1, 2))
    local minuto_inicio_num = tonumber(string.sub(hora_inicio, 4, 5))
    local hora_fim_num = tonumber(string.sub(hora_fim, 1, 2))
    local minuto_fim_num = tonumber(string.sub(hora_fim, 4, 5))
    
    if hora_inicio_num < 8 then
        log("Validação falhou: Horário de início antes das 8h", "WARNING")
        return false, "O horário de início deve ser a partir das 08:00. Horário comercial: 08:00 às 17:00."
    end
    
    if hora_fim_num > 17 or (hora_fim_num == 17 and minuto_fim_num > 0) then
        log("Validação falhou: Horário de término após as 17h", "WARNING")
        return false, "O horário de término deve ser até às 17:00. Horário comercial: 08:00 às 17:00."
    end
    
    -- Validação 5: Hora de início não pode ser igual ou posterior à hora de término
    local minutos_inicio = hora_inicio_num * 60 + minuto_inicio_num
    local minutos_fim = hora_fim_num * 60 + minuto_fim_num
    
    if minutos_inicio >= minutos_fim then
        log("Validação falhou: Horário de início >= horário de término", "WARNING")
        return false, "O horário de início deve ser anterior ao horário de término."
    end
    
    -- Validação 6: Duração mínima de 30 minutos
    local duracao_minutos = calcular_duracao(hora_inicio, hora_fim)
    
    if duracao_minutos < 30 then
        log("Validação falhou: Duração menor que 30 minutos", "WARNING")
        return false, "O agendamento deve ter duração mínima de 30 minutos."
    end
    
    -- Validação 7: Duração máxima de 8 horas
    if duracao_minutos > 480 then
        log("Validação falhou: Duração maior que 8 horas", "WARNING")
        return false, "O agendamento não pode exceder 8 horas de duração."
    end
    
    -- Validação 8: Título não pode estar vazio
    if not agendamento.titulo or agendamento.titulo == "" then
        log("Validação falhou: Título vazio", "WARNING")
        return false, "O título do agendamento é obrigatório."
    end
    
    -- Validação 9: Título deve ter no mínimo 5 caracteres
    if string.len(agendamento.titulo) < 5 then
        log("Validação falhou: Título muito curto", "WARNING")
        return false, "O título deve ter no mínimo 5 caracteres."
    end
    
    -- Validação 10: Validar se não está agendando para o mesmo dia/hora atual (evitar conflitos imediatos)
    if data_agendamento == data_atual_str then
        local hora_atual_num = tonumber(string.sub(data_atual, 12, 13))
        local minuto_atual_num = tonumber(string.sub(data_atual, 15, 16))
        local minutos_atual = hora_atual_num * 60 + minuto_atual_num
        
        if minutos_inicio < minutos_atual then
            log("Validação falhou: Horário no passado (mesmo dia)", "WARNING")
            return false, "O horário de início já passou. Por favor, escolha um horário futuro."
        end
    end
    
    log("Validação Lua concluída com sucesso", "INFO")
    return true, "Agendamento validado com sucesso!"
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

-- Função auxiliar para verificar se a data é um feriado
function eh_feriado(data)
    for i, feriado in ipairs(feriados_2026) do
        if data == feriado then
            log("Data identificada como feriado: " .. data, "INFO")
            return true
        end
    end
    return false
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
    
    -- Converter para formato 0=domingo, 1=segunda, ..., 6=sábado
    return (h + 6) % 7
end

-- Mensagem de inicialização
log("Script de validação Lua carregado com sucesso!", "INFO")
