// Sistema de Agendamento de Salas - JavaScript Principal

// Inicialização quando o DOM estiver pronto
document.addEventListener('DOMContentLoaded', function() {
    console.log('🚀 Sistema de Agendamento de Salas carregado!');
    
    // Inicializar componentes
    initFormValidation();
    initDateTimePickers();
    initDisponibilidadeCheck();
    initAlertAutoClose();
    initCalendar();
});

// Validação de formulários
function initFormValidation() {
    const forms = document.querySelectorAll('form[data-validate]');
    
    forms.forEach(form => {
        form.addEventListener('submit', function(e) {
            if (!validateForm(this)) {
                e.preventDefault();
            }
        });
    });
}

function validateForm(form) {
    let isValid = true;
    const requiredFields = form.querySelectorAll('[required]');
    
    requiredFields.forEach(field => {
        if (!field.value.trim()) {
            showFieldError(field, 'Este campo é obrigatório');
            isValid = false;
        } else {
            clearFieldError(field);
        }
    });
    
    // Validação de email
    const emailFields = form.querySelectorAll('input[type="email"]');
    emailFields.forEach(field => {
        if (field.value && !isValidEmail(field.value)) {
            showFieldError(field, 'Email inválido');
            isValid = false;
        }
    });
    
    // Validação de senhas
    const senhaField = form.querySelector('input[name="senha"]');
    const confirmarSenhaField = form.querySelector('input[name="confirmar_senha"]');
    
    if (senhaField && confirmarSenhaField) {
        if (senhaField.value !== confirmarSenhaField.value) {
            showFieldError(confirmarSenhaField, 'As senhas não coincidem');
            isValid = false;
        }
    }
    
    return isValid;
}

function showFieldError(field, message) {
    clearFieldError(field);
    
    field.classList.add('is-invalid');
    const errorDiv = document.createElement('div');
    errorDiv.className = 'field-error';
    errorDiv.style.color = '#ef4444';
    errorDiv.style.fontSize = '0.875rem';
    errorDiv.style.marginTop = '0.25rem';
    errorDiv.textContent = message;
    
    field.parentNode.appendChild(errorDiv);
}

function clearFieldError(field) {
    field.classList.remove('is-invalid');
    const errorDiv = field.parentNode.querySelector('.field-error');
    if (errorDiv) {
        errorDiv.remove();
    }
}

function isValidEmail(email) {
    const re = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return re.test(email);
}

// Date/Time Pickers
function initDateTimePickers() {
    const dataInput = document.querySelector('input[name="data"]');
    if (dataInput) {
        // Definir data mínima como hoje
        const hoje = new Date().toISOString().split('T')[0];
        dataInput.min = hoje;
    }
    
    const horaInputs = document.querySelectorAll('input[type="time"]');
    horaInputs.forEach(input => {
        input.addEventListener('change', function() {
            checkHorarioValido();
        });
    });
}

function checkHorarioValido() {
    const horaInicio = document.querySelector('input[name="hora_inicio"]');
    const horaFim = document.querySelector('input[name="hora_fim"]');
    
    if (horaInicio && horaFim && horaInicio.value && horaFim.value) {
        if (horaInicio.value >= horaFim.value) {
            showAlert('Horário de término deve ser posterior ao horário de início', 'warning');
            horaFim.value = '';
        }
    }
}

// Verificação de disponibilidade em tempo real
function initDisponibilidadeCheck() {
    const formAgendar = document.querySelector('form[action*="agendar"]');
    
    if (formAgendar) {
        const salaSelect = formAgendar.querySelector('select[name="sala_id"]');
        const dataInput = formAgendar.querySelector('input[name="data"]');
        const horaInicioInput = formAgendar.querySelector('input[name="hora_inicio"]');
        const horaFimInput = formAgendar.querySelector('input[name="hora_fim"]');
        
        if (salaSelect && dataInput && horaInicioInput && horaFimInput) {
            const checkDisponibilidade = debounce(async function() {
                const sala_id = salaSelect.value;
                const data = dataInput.value;
                const hora_inicio = horaInicioInput.value;
                const hora_fim = horaFimInput.value;
                
                if (sala_id && data && hora_inicio && hora_fim) {
                    const disponivel = await verificarDisponibilidade(sala_id, data, hora_inicio, hora_fim);
                    
                    const statusDiv = document.getElementById('disponibilidade-status');
                    if (statusDiv) {
                        if (disponivel) {
                            statusDiv.innerHTML = '<span class="badge badge-success">✓ Horário disponível</span>';
                        } else {
                            statusDiv.innerHTML = '<span class="badge badge-danger">✗ Horário indisponível</span>';
                        }
                    }
                }
            }, 500);
            
            salaSelect.addEventListener('change', checkDisponibilidade);
            dataInput.addEventListener('change', checkDisponibilidade);
            horaInicioInput.addEventListener('change', checkDisponibilidade);
            horaFimInput.addEventListener('change', checkDisponibilidade);
        }
    }
}

async function verificarDisponibilidade(sala_id, data, hora_inicio, hora_fim) {
    try {
        const response = await fetch('/api/disponibilidade', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                sala_id: sala_id,
                data: data,
                hora_inicio: hora_inicio,
                hora_fim: hora_fim
            })
        });
        
        const result = await response.json();
        return result.disponivel;
    } catch (error) {
        console.error('Erro ao verificar disponibilidade:', error);
        return false;
    }
}

// Inicializar calendário (FullCalendar)
function initCalendar() {
    const calendarEl = document.getElementById('calendar');
    
    if (calendarEl && typeof FullCalendar !== 'undefined') {
        const calendar = new FullCalendar.Calendar(calendarEl, {
            initialView: 'dayGridMonth',
            locale: 'pt-br',
            headerToolbar: {
                left: 'prev,next today',
                center: 'title',
                right: 'dayGridMonth,timeGridWeek,timeGridDay'
            },
            buttonText: {
                today: 'Hoje',
                month: 'Mês',
                week: 'Semana',
                day: 'Dia'
            },
            selectable: false, // Desabilitar seleção por arrasto para evitar duplicação
            selectMirror: false,
            dateClick: function(info) {
                // Prevenir comportamento padrão
                info.jsEvent.preventDefault();
                info.jsEvent.stopPropagation();
                
                // Adicionar feedback visual de clique
                info.dayEl.style.transform = 'scale(0.95)';
                setTimeout(() => {
                    info.dayEl.style.transform = 'scale(1)';
                }, 150);
                
                // Adicionar efeito de pulso na data clicada
                const pulseEffect = document.createElement('div');
                pulseEffect.style.position = 'absolute';
                pulseEffect.style.top = '50%';
                pulseEffect.style.left = '50%';
                pulseEffect.style.transform = 'translate(-50%, -50%)';
                pulseEffect.style.width = '50px';
                pulseEffect.style.height = '50px';
                pulseEffect.style.borderRadius = '50%';
                pulseEffect.style.backgroundColor = 'rgba(79, 70, 229, 0.3)';
                pulseEffect.style.animation = 'pulseClick 0.6s ease-out';
                pulseEffect.style.pointerEvents = 'none';
                
                info.dayEl.style.position = 'relative';
                info.dayEl.appendChild(pulseEffect);
                
                setTimeout(() => pulseEffect.remove(), 600);
                
                // Abrir modal de agendamento
                showQuickBookingModal(info.dateStr, null, calendar);
            },
            events: async function(info, successCallback, failureCallback) {
                try {
                    const salaId = document.getElementById('sala-filter')?.value || '';
                    const url = `/api/agendamentos?data_inicio=${info.startStr}&data_fim=${info.endStr}${salaId ? '&sala_id=' + salaId : ''}`;
                    
                    const response = await fetch(url);
                    const eventos = await response.json();
                    successCallback(eventos);
                } catch (error) {
                    console.error('Erro ao carregar eventos:', error);
                    failureCallback(error);
                }
            },
            eventClick: function(info) {
                showEventDetails(info.event);
            },
            eventDidMount: function(info) {
                // Adicionar tooltip
                info.el.title = `${info.event.title}\n${info.event.extendedProps.sala}\nOrganizador: ${info.event.extendedProps.usuario}`;
            }
        });
        
        calendar.render();
        
        // Filtro de sala
        const salaFilter = document.getElementById('sala-filter');
        if (salaFilter) {
            salaFilter.addEventListener('change', function() {
                calendar.refetchEvents();
            });
        }
        
        // Armazenar referência global do calendário
        window.calendarInstance = calendar;
    }
}

function showEventDetails(event) {
    const modal = document.createElement('div');
    modal.className = 'modal-overlay';
    modal.innerHTML = `
        <div class="modal-content">
            <div class="modal-header">
                <h3>${event.title}</h3>
                <button class="modal-close" onclick="this.closest('.modal-overlay').remove()">×</button>
            </div>
            <div class="modal-body">
                <p><strong>Sala:</strong> ${event.extendedProps.sala}</p>
                <p><strong>Organizador:</strong> ${event.extendedProps.usuario}</p>
                <p><strong>Horário:</strong> ${formatDateTime(event.start)} - ${formatTime(event.end)}</p>
                ${event.extendedProps.descricao ? `<p><strong>Descrição:</strong> ${event.extendedProps.descricao}</p>` : ''}
            </div>
        </div>
    `;
    
    document.body.appendChild(modal);
    
    modal.addEventListener('click', function(e) {
        if (e.target === modal) {
            modal.remove();
        }
    });
}

// Alertas com auto-close
function initAlertAutoClose() {
    const alerts = document.querySelectorAll('.alert');
    
    alerts.forEach(alert => {
        setTimeout(() => {
            alert.style.transition = 'opacity 0.5s';
            alert.style.opacity = '0';
            setTimeout(() => alert.remove(), 500);
        }, 5000);
    });
}

function showAlert(message, type = 'info') {
    const alertDiv = document.createElement('div');
    alertDiv.className = `alert alert-${type} fade-in`;
    alertDiv.textContent = message;
    
    const container = document.querySelector('.container');
    if (container) {
        container.insertBefore(alertDiv, container.firstChild);
        
        setTimeout(() => {
            alertDiv.style.transition = 'opacity 0.5s';
            alertDiv.style.opacity = '0';
            setTimeout(() => alertDiv.remove(), 500);
        }, 5000);
    }
}

// Confirmação de cancelamento
function confirmarCancelamento(agendamentoId, titulo) {
    if (confirm(`Tem certeza que deseja cancelar o agendamento "${titulo}"?`)) {
        const form = document.createElement('form');
        form.method = 'POST';
        form.action = `/cancelar/${agendamentoId}`;
        document.body.appendChild(form);
        form.submit();
    }
}

// Utilitários
function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

function formatDateTime(date) {
    return new Date(date).toLocaleString('pt-BR', {
        day: '2-digit',
        month: '2-digit',
        year: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
    });
}

function formatTime(date) {
    return new Date(date).toLocaleTimeString('pt-BR', {
        hour: '2-digit',
        minute: '2-digit'
    });
}

// Executar automação Lua (admin)
async function executarAutomacaoLua() {
    const btn = event.target;
    btn.disabled = true;
    btn.innerHTML = '<span class="loading"></span> Executando...';
    
    try {
        const response = await fetch('/executar-automacao', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            }
        });
        
        const result = await response.json();
        
        if (result.success) {
            showAlert('Automação Lua executada com sucesso!', 'success');
        } else {
            showAlert('Erro ao executar automação: ' + result.error, 'danger');
        }
    } catch (error) {
        showAlert('Erro ao executar automação: ' + error.message, 'danger');
    } finally {
        btn.disabled = false;
        btn.innerHTML = '▶ Executar Automação';
    }
}

// Modal de agendamento rápido no calendário
async function showQuickBookingModal(startDate, endDate, calendar) {
    // Fechar qualquer modal existente primeiro
    const existingModals = document.querySelectorAll('.modal-overlay');
    existingModals.forEach(modal => modal.remove());
    
    // Buscar salas disponíveis
    const response = await fetch('/salas');
    const html = await response.text();
    const parser = new DOMParser();
    const doc = parser.parseFromString(html, 'text/html');
    
    // Extrair opções de salas (simplificado - em produção usar API)
    const salasOptions = `
        <option value="">Selecione uma sala</option>
        <option value="1">Sala Executiva</option>
        <option value="2">Sala de Treinamento</option>
        <option value="3">Sala Pequena</option>
        <option value="4">Auditório</option>
        <option value="5">Sala de Videoconferência</option>
    `;
    
    const dataFormatada = startDate.split('T')[0];
    const horaInicio = startDate.includes('T') ? startDate.split('T')[1].substring(0, 5) : '09:00';
    const horaFim = endDate && endDate.includes('T') ? endDate.split('T')[1].substring(0, 5) : '10:00';
    
    const modal = document.createElement('div');
    modal.className = 'modal-overlay';
    modal.innerHTML = `
        <div class="modal-content" style="max-width: 600px;">
            <div class="modal-header">
                <h3><i class="fas fa-calendar-plus"></i> Agendar Sala</h3>
                <button class="modal-close" onclick="this.closest('.modal-overlay').remove()">×</button>
            </div>
            <div class="modal-body">
                <form id="quick-booking-form" style="display: flex; flex-direction: column; gap: 1rem;">
                    <div class="form-group">
                        <label for="quick-sala">Sala *</label>
                        <select id="quick-sala" name="sala_id" class="form-control" required>
                            ${salasOptions}
                        </select>
                    </div>
                    
                    <div class="form-group">
                        <label for="quick-titulo">Título da Reunião *</label>
                        <input type="text" id="quick-titulo" name="titulo" class="form-control" 
                               placeholder="Ex: Reunião de Planejamento" required minlength="5">
                    </div>
                    
                    <div class="form-group">
                        <label for="quick-descricao">Descrição</label>
                        <textarea id="quick-descricao" name="descricao" class="form-control" 
                                  rows="3" placeholder="Detalhes da reunião (opcional)"></textarea>
                    </div>
                    
                    <div class="form-row" style="display: grid; grid-template-columns: 1fr 1fr; gap: 1rem;">
                        <div class="form-group">
                            <label for="quick-data">Data *</label>
                            <input type="date" id="quick-data" name="data" class="form-control" 
                                   value="${dataFormatada}" required>
                        </div>
                        
                        <div class="form-group">
                            <label for="quick-hora-inicio">Hora Início *</label>
                            <input type="time" id="quick-hora-inicio" name="hora_inicio" 
                                   class="form-control" value="${horaInicio}" required>
                        </div>
                    </div>
                    
                    <div class="form-group">
                        <label for="quick-hora-fim">Hora Término *</label>
                        <input type="time" id="quick-hora-fim" name="hora_fim" 
                               class="form-control" value="${horaFim}" required>
                    </div>
                    
                    <div id="quick-disponibilidade-status" style="margin: 0.5rem 0;"></div>
                    
                    <div class="form-actions" style="display: flex; gap: 1rem; justify-content: flex-end; margin-top: 1rem;">
                        <button type="button" class="btn btn-outline" 
                                onclick="this.closest('.modal-overlay').remove()">
                            Cancelar
                        </button>
                        <button type="submit" class="btn btn-primary">
                            <i class="fas fa-check"></i> Confirmar Agendamento
                        </button>
                    </div>
                </form>
            </div>
        </div>
    `;
    
    document.body.appendChild(modal);
    
    // Fechar ao clicar fora
    modal.addEventListener('click', function(e) {
        if (e.target === modal) {
            modal.remove();
        }
    });
    
    // Verificar disponibilidade em tempo real
    const form = document.getElementById('quick-booking-form');
    const salaInput = form.querySelector('#quick-sala');
    const dataInput = form.querySelector('#quick-data');
    const horaInicioInput = form.querySelector('#quick-hora-inicio');
    const horaFimInput = form.querySelector('#quick-hora-fim');
    const statusDiv = document.getElementById('quick-disponibilidade-status');
    
    const checkDisp = debounce(async function() {
        if (salaInput.value && dataInput.value && horaInicioInput.value && horaFimInput.value) {
            const disponivel = await verificarDisponibilidade(
                salaInput.value, 
                dataInput.value, 
                horaInicioInput.value, 
                horaFimInput.value
            );
            
            if (disponivel) {
                statusDiv.innerHTML = '<span class="badge badge-success"><i class="fas fa-check"></i> Horário disponível</span>';
            } else {
                statusDiv.innerHTML = '<span class="badge badge-danger"><i class="fas fa-times"></i> Horário indisponível</span>';
            }
        }
    }, 500);
    
    salaInput.addEventListener('change', checkDisp);
    dataInput.addEventListener('change', checkDisp);
    horaInicioInput.addEventListener('change', checkDisp);
    horaFimInput.addEventListener('change', checkDisp);
    
    // Submeter formulário
    form.addEventListener('submit', async function(e) {
        e.preventDefault();
        
        const formData = new FormData(form);
        const submitBtn = form.querySelector('button[type="submit"]');
        
        submitBtn.disabled = true;
        submitBtn.innerHTML = '<span class="loading"></span> Criando...';
        
        try {
            const response = await fetch('/agendar', {
                method: 'POST',
                body: formData
            });
            
            if (response.ok) {
                modal.remove();
                showAlert('Agendamento criado com sucesso!', 'success');
                
                // Recarregar eventos do calendário
                if (calendar) {
                    calendar.refetchEvents();
                }
                
                // Redirecionar após 1 segundo
                setTimeout(() => {
                    window.location.href = '/dashboard';
                }, 1000);
            } else {
                const text = await response.text();
                // Extrair mensagem de erro do HTML
                const errorMatch = text.match(/alert-danger[^>]*>([^<]+)</);
                const errorMsg = errorMatch ? errorMatch[1].trim() : 'Erro ao criar agendamento';
                showAlert(errorMsg, 'danger');
                submitBtn.disabled = false;
                submitBtn.innerHTML = '<i class="fas fa-check"></i> Confirmar Agendamento';
            }
        } catch (error) {
            showAlert('Erro ao criar agendamento: ' + error.message, 'danger');
            submitBtn.disabled = false;
            submitBtn.innerHTML = '<i class="fas fa-check"></i> Confirmar Agendamento';
        }
    });
}

// Exportar funções globais
window.confirmarCancelamento = confirmarCancelamento;
window.executarAutomacaoLua = executarAutomacaoLua;
window.showQuickBookingModal = showQuickBookingModal;
