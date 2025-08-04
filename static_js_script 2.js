function runPipeline() {
    const logOutput = document.getElementById('log-output');
    logOutput.innerHTML = 'Iniciando pipeline...';

    fetch('/run_pipeline', { method: 'POST' })
        .then(response => response.json())
        .then(data => {
            logOutput.innerHTML = data.log.join('\n');
            if (data.status === 'success') {
                alert('Pipeline concluído com sucesso!');
            } else {
                alert('Erro no pipeline. Verifique os logs.');
            }
            updateLogs();
        })
        .catch(error => {
            logOutput.innerHTML = `Erro: ${error}`;
        });
}

function updateLogs() {
    fetch('/get_log')
        .then(response => response.json())
        .then(data => {
            const logOutput = document.getElementById('log-output');
            logOutput.innerHTML = data.logs.join('');
        });
}

// Atualizar logs ao carregar a página
document.addEventListener('DOMContentLoaded', updateLogs);