// script.js: client-side chat interactions
document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('chat-form');
    const input = document.getElementById('user-input');
    const chatbox = document.getElementById('chatbox');

    form.addEventListener('submit', function(e) {
        e.preventDefault();
        const userText = input.value.trim();
        if (!userText) return;
        addMessage(userText, 'user-message');
        input.value = '';
        fetch('/get_answer', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ question: userText })
        })
        .then(res => res.json())
        .then(data => {
            setTimeout(() => {
                addMessage(data.answer, 'bot-message');
            }, 600); // small delay to simulate thinking
        })
        .catch(err => {
            addMessage('Error: unable to reach server.', 'bot-message');
            console.error(err);
        });
    });

    function addMessage(message, className) {
        const div = document.createElement('div');
        div.className = className;
        div.textContent = message;
        chatbox.appendChild(div);
        chatbox.scrollTop = chatbox.scrollHeight;
    }
});