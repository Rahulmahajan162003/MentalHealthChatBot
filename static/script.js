document.addEventListener("DOMContentLoaded", function() {
    // --- Element Selections ---
    const userInput = document.getElementById("user-input");
    const sendBtn = document.getElementById("send-btn");
    const chatBox = document.getElementById("chat-box");
    const themeToggle = document.getElementById('checkbox');
    const body = document.body;
    const moodEmojis = document.querySelectorAll('.mood-emoji');
    const quickActionButtons = document.querySelectorAll('.quick-actions__btn');

    // --- Core Chat Functionality ---
    function appendMessage(message, sender) {
        const messageDiv = document.createElement("div");
        messageDiv.classList.add("chat-message", `${sender}-message`);
        const messageP = document.createElement("p");
        messageP.innerHTML = message.replace(/\n/g, '<br>');
        messageDiv.appendChild(messageP);
        chatBox.appendChild(messageDiv);
        chatBox.scrollTop = chatBox.scrollHeight;
    }

    async function sendMessage() {
        const message = userInput.value.trim();
        if (message === "") return;

        appendMessage(message, "user");
        userInput.value = "";

        try {
            const response = await fetch(`/get?msg=${encodeURIComponent(message)}`);
            if (!response.ok) throw new Error("Network response was not ok.");
            const data = await response.json();
            
            setTimeout(() => {
                appendMessage(data.response, "bot");
            }, 500); // Simulate bot thinking
        } catch (error) {
            console.error("Error fetching bot response:", error);
            appendMessage("Sorry, I'm having trouble connecting. Please try again later.", "bot");
        }
    }

    sendBtn.addEventListener("click", sendMessage);
    userInput.addEventListener("keypress", (event) => {
        if (event.key === "Enter") sendMessage();
    });

    // --- Dark Mode Functionality ---
    const switchTheme = (e) => {
        if (e.target.checked) {
            body.classList.add('dark-mode');
            localStorage.setItem('theme', 'dark-mode');
        } else {
            body.classList.remove('dark-mode');
            localStorage.setItem('theme', 'light-mode');
        }
    }
    themeToggle.addEventListener('change', switchTheme);

    const savedTheme = localStorage.getItem('theme');
    if (savedTheme === 'dark-mode') {
        body.classList.add('dark-mode');
        themeToggle.checked = true;
    }

    // --- Mood Tracker & Quick Actions Functionality ---
    function handleQuickButtonClick(event) {
        const messageText = event.target.getAttribute('data-mood') || event.target.textContent.trim();
        userInput.value = messageText;
        sendMessage();
    }

    moodEmojis.forEach(emoji => {
        emoji.addEventListener('click', handleQuickButtonClick);
    });

    quickActionButtons.forEach(button => {
        button.addEventListener('click', handleQuickButtonClick);
    });

});