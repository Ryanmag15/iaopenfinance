const form = document.getElementById('loginForm');
const result = document.getElementById('result');

form.addEventListener('submit', async (event) => {
    event.preventDefault();
    result.style.display = 'none';

    const formData = new FormData(form);
    const body = {
        username: formData.get('username'),
        password: formData.get('password'),
    };

    const response = await fetch('/api/login', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(body),
    });

    const data = await response.json();
    result.textContent = data.message;
    result.className = `result ${data.success ? 'success' : 'error'}`;
    result.style.display = 'block';
});
