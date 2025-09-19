document.addEventListener('DOMContentLoaded', function() {
    const form = document.getElementById('api-form');
    const exampleBtn = document.getElementById('fill-example');
    const modelSelect = document.getElementById('model');
    const inputArea = document.getElementById('input');

    // Example data for each model
    const EXAMPLES = {
        'salary': '{"0": 0.5, "1": 0.7}',
        'resume_screen': '{"experience": 3, "skills": "Python, SQL", "education": "Master"}',
        'job_fit': '{"job_id": 123, "candidate_id": 456, "score": 0.8}',
        'candidate_priority': '{"priority": 2, "score": 0.9}'
    };

    if (exampleBtn) {
        exampleBtn.addEventListener('click', function() {
            let model = modelSelect ? modelSelect.value : 'salary';
            inputArea.value = EXAMPLES[model] || '';
        });
    }

    if (form) {
        form.addEventListener('submit', async function(e) {
            e.preventDefault();
            const formData = new FormData(form);
            const model = formData.get('model');
            const input = formData.get('input');
            const resultDiv = document.getElementById('result');
            resultDiv.innerHTML = '<em>Traitement...</em>';
            try {
                const response = await fetch('/predict', {
                    method: 'POST',
                    body: formData
                });
                const data = await response.json();
                if (data && data.result !== undefined) {
                    let formatted = data.result;
                    // Try to format if it's a number or array of numbers
                    if (typeof formatted === 'number') {
                        formatted = formatted.toLocaleString('fr-FR', { maximumFractionDigits: 2 });
                    } else if (Array.isArray(formatted) && formatted.length === 1 && typeof formatted[0] === 'number') {
                        formatted = formatted[0].toLocaleString('fr-FR', { maximumFractionDigits: 2 });
                    }
                    resultDiv.innerHTML = `<strong>Résultat :</strong> <br>${formatted}`;
                } else {
                    resultDiv.innerHTML = '<span style="color:#ffb3b3">Erreur de réponse API.</span>';
                }
            } catch (err) {
                resultDiv.innerHTML = '<span style="color:#ffb3b3">Erreur lors de la requête.</span>';
            }
        });
    }
});
