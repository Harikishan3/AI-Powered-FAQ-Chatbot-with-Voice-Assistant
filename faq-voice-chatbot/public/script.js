const chat = document.getElementById('chat');
const input = document.getElementById('user-input');
const sendBtn = document.getElementById('send');
const micBtn = document.getElementById('mic');

function addMessage(text, who='user') {
  const wrap = document.createElement('div');
  wrap.className = `message ${who}`;
  const bubble = document.createElement('div');
  bubble.className = 'bubble';
  bubble.textContent = text;
  wrap.appendChild(bubble);
  chat.appendChild(wrap);
  chat.scrollTop = chat.scrollHeight;
}

async function askServer(query) {
  const res = await fetch('/api/ask', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ query })
  });
  return await res.json();
}

function speak(text) {
  if (!('speechSynthesis' in window)) return;
  const u = new SpeechSynthesisUtterance(text);
  u.rate = 1; u.pitch = 1; u.volume = 1;
  window.speechSynthesis.cancel();
  window.speechSynthesis.speak(u);
}

sendBtn.addEventListener('click', async () => {
  const q = input.value.trim();
  if (!q) return;
  input.value = '';
  addMessage(q, 'user');
  const resp = await askServer(q);
  addMessage(resp.answer, 'bot');
  speak(resp.answer);
});

input.addEventListener('keydown', async (e) => {
  if (e.key === 'Enter') {
    sendBtn.click();
  }
});

// Voice: Web Speech API
let recognition;
if ('webkitSpeechRecognition' in window) {
  recognition = new webkitSpeechRecognition();
  recognition.continuous = false;
  recognition.interimResults = false;
  recognition.lang = 'en-US';

  recognition.onstart = () => micBtn.classList.add('listening');
  recognition.onend = () => micBtn.classList.remove('listening');
  recognition.onerror = () => micBtn.classList.remove('listening');

  recognition.onresult = (event) => {
    const transcript = event.results[0][0].transcript;
    input.value = transcript;
    sendBtn.click();
  };

  micBtn.addEventListener('click', () => {
    try { recognition.start(); } catch (e) {}
  });
} else {
  micBtn.disabled = true;
  micBtn.title = 'Speech recognition not supported in this browser.';
}
