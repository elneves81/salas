-- Script Lua para hooks de eventos do sistema
-- Executado quando eventos importantes ocorrem

-- Hook: Após criar agendamento
function on_agendamento_criado(agendamento)
    log("Hook: Agendamento criado - ID: " .. tostring(agendamento.id), "INFO")
    
    -- Registrar estatísticas
    local sala_id = agendamento.sala_id
    local usuario_id = agendamento.usuario_id
    
    log("Sala: " .. tostring(sala_id) .. " | Usuário: " .. tostring(usuario_id), "INFO")
    
    -- Aqui você pode adicionar lógica customizada:
    -- - Enviar notificações
    -- - Atualizar estatísticas
    -- - Integrar com sistemas externos
    
    return {
        success = true,
        message = "Hook executado com sucesso"
    }
end

-- Hook: Após cancelar agendamento
function on_agendamento_cancelado(agendamento)
    log("Hook: Agendamento cancelado - ID: " .. tostring(agendamento.id), "WARNING")
    
    -- Liberar recursos
    -- Notificar participantes
    -- Atualizar disponibilidade
    
    log("Sala " .. tostring(agendamento.sala_id) .. " liberada", "INFO")
    
    return {
        success = true,
        message = "Cancelamento processado"
    }
end

-- Hook: Antes de criar agendamento (validação adicional)
function before_agendamento_criado(agendamento)
    log("Hook: Validação pré-criação do agendamento", "INFO")
    
    -- Verificações adicionais antes de criar
    local titulo = agendamento.titulo or ""
    
    -- Exemplo: Bloquear palavras proibidas no título
    local palavras_proibidas = {"teste", "debug", "temp"}
    
    for _, palavra in ipairs(palavras_proibidas) do
        if string.find(string.lower(titulo), palavra) then
            log("Título contém palavra proibida: " .. palavra, "WARNING")
            return {
                success = false,
                message = "Título não pode conter: " .. palavra
            }
        end
    end
    
    return {
        success = true,
        message = "Validação pré-criação aprovada"
    }
end

-- Hook: Ao atualizar sala
function on_sala_atualizada(sala)
    log("Hook: Sala atualizada - ID: " .. tostring(sala.id), "INFO")
    
    -- Notificar usuários com agendamentos futuros
    -- Verificar se mudanças afetam agendamentos existentes
    
    return {
        success = true,
        message = "Atualização de sala processada"
    }
end

-- Hook: Verificação de conflitos customizada
function check_conflito_customizado(agendamento)
    log("Hook: Verificação customizada de conflitos", "INFO")
    
    local sala_id = agendamento.sala_id
    local data = agendamento.data
    local hora_inicio = agendamento.hora_inicio
    
    -- Consultar agendamentos existentes
    local query = string.format([[
        SELECT COUNT(*) as total 
        FROM agendamentos 
        WHERE sala_id = %d 
        AND data = '%s' 
        AND status = 'confirmado'
    ]], sala_id, data)
    
    -- Lógica customizada de conflitos
    -- Por exemplo: limitar número de agendamentos por dia
    
    return {
        success = true,
        has_conflict = false,
        message = "Sem conflitos detectados"
    }
end

-- Hook: Limpeza de dados antigos
function cleanup_old_data()
    log("Hook: Iniciando limpeza de dados antigos", "INFO")
    
    -- Remover agendamentos muito antigos (exemplo: mais de 1 ano)
    -- Arquivar logs antigos
    -- Limpar cache
    
    log("Limpeza de dados concluída", "INFO")
    
    return {
        success = true,
        message = "Dados antigos limpos"
    }
end

-- Hook: Geração de relatório
function generate_report(periodo)
    log("Hook: Gerando relatório para período: " .. tostring(periodo), "INFO")
    
    -- Consultar estatísticas
    local query = [[
        SELECT 
            COUNT(*) as total_agendamentos,
            COUNT(DISTINCT sala_id) as salas_utilizadas,
            COUNT(DISTINCT usuario_id) as usuarios_ativos
        FROM agendamentos
        WHERE status = 'confirmado'
    ]]
    
    -- Processar dados e gerar relatório
    
    return {
        success = true,
        message = "Relatório gerado",
        data = {
            total_agendamentos = 0,
            salas_utilizadas = 0,
            usuarios_ativos = 0
        }
    }
end

-- Hook: Notificação de lembrete
function send_reminder(agendamento)
    log("Hook: Enviando lembrete para agendamento ID: " .. tostring(agendamento.id), "INFO")
    
    -- Lógica para enviar lembretes
    -- - Email
    -- - SMS
    -- - Notificação push
    
    local titulo = agendamento.titulo or "Reunião"
    local hora = agendamento.hora_inicio or "00:00"
    
    log("Lembrete: " .. titulo .. " às " .. hora, "INFO")
    
    return {
        success = true,
        message = "Lembrete enviado"
    }
end

-- Hook: Validação de recursos da sala
function validate_recursos_sala(sala_id, recursos_necessarios)
    log("Hook: Validando recursos da sala " .. tostring(sala_id), "INFO")
    
    -- Verificar se a sala tem os recursos necessários
    -- Exemplo: projetor, videoconferência, etc.
    
    return {
        success = true,
        recursos_disponiveis = true,
        message = "Recursos validados"
    }
end

-- Função auxiliar para formatar data/hora
function format_datetime(data, hora)
    return data .. " " .. hora
end

-- Função auxiliar para calcular tempo até evento
function time_until_event(data, hora)
    local now = now()
    local event_time = format_datetime(data, hora)
    
    -- Calcular diferença
    -- Retornar em minutos/horas/dias
    
    return 0
end

log("Script de hooks Lua carregado com sucesso!", "INFO")
