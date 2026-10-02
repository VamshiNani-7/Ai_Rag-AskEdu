const csrfToken = document.querySelector('[name=csrfmiddlewaretoken]').value;
const feed = document.querySelector('#chat-feed');
const questionInput = document.querySelector('#question');
const askButton = document.querySelector('#ask-button');
const errorBanner = document.querySelector('#error-banner');

function escapeHtml(value) {
  return value.replace(/[&<>"']/g, (char) => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#039;'}[char]));
}

function renderAnswer(text) {
  const escaped = escapeHtml(text);
  const withCode = escaped.replace(/```(?:python|javascript|java|html|css|sql|c|cpp)?\n?([\s\S]*?)```/g, '<pre><code>$1</code></pre>');
  return withCode
    .replace(/^## (.+)$/gm, '<h2>$1</h2>')
    .replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>')
    .replace(/`([^`]+)`/g, '<code>$1</code>')
    .split(/\n\n+/).map((part) => part.startsWith('<h2>') || part.startsWith('<pre>') ? part : `<p>${part.replace(/\n/g, '<br>')}</p>`).join('');
}

function addMessage(role, text, meta = '') {
  const isAssistant = role === 'assistant';
  const article = document.createElement('article');
  article.className = `message ${isAssistant ? 'assistant-message' : 'user-message'}`;
  article.innerHTML = `<div class="avatar ${isAssistant ? 'tutor-avatar' : 'user-avatar'}">${isAssistant ? '✦' : '⌁'}</div><div class="message-body"><div class="message-meta"><strong>${isAssistant ? 'CodeMentor' : 'You'}</strong><span>${meta || 'now'}</span></div><div class="message-content">${isAssistant ? renderAnswer(text) : `<p>${escapeHtml(text).replace(/\n/g, '<br>')}</p>`}</div></div>`;
  feed.appendChild(article);
  feed.scrollTop = feed.scrollHeight;
  return article;
}

function showError(message) {
  errorBanner.textContent = message;
  errorBanner.classList.add('visible');
}
function clearError() { errorBanner.classList.remove('visible'); }

async function postJson(url, body) {
  const response = await fetch(url, { method: 'POST', headers: {'Content-Type': 'application/json', 'X-CSRFToken': csrfToken}, body: JSON.stringify(body) });
  const data = await response.json();
  if (!response.ok) throw new Error(data.message || 'Something went wrong.');
  return data;
}

document.querySelector('#ask-form').addEventListener('submit', async (event) => {
  event.preventDefault();
  const question = questionInput.value.trim();
  if (!question) { showError('Ask a coding question first.'); questionInput.focus(); return; }
  clearError();
  addMessage('user', question);
  questionInput.value = '';
  questionInput.style.height = 'auto';
  askButton.disabled = true;
  askButton.textContent = '…';
  const loading = addMessage('assistant', 'Thinking', 'now');
  loading.querySelector('.message-content').classList.add('loading-dots');
  try {
    const data = await postJson('/ask/', {question});
    loading.remove();
    const answer = addMessage('assistant', data.answer, data.used_notes ? 'notes used' : 'general knowledge');
    if (data.used_notes) answer.querySelector('.message-content').insertAdjacentHTML('beforeend', '<div class="tiny" style="color:var(--green);margin-top:12px">✦ Answer grounded in your uploaded notes</div>');
  } catch (error) {
    loading.remove();
    showError(error.message);
  } finally {
    askButton.disabled = false;
    askButton.textContent = '↗';
  }
});

document.querySelector('.sample-question').addEventListener('click', (event) => {
  questionInput.value = event.currentTarget.dataset.question;
  questionInput.focus();
});

questionInput.addEventListener('input', () => { questionInput.style.height = 'auto'; questionInput.style.height = `${Math.min(questionInput.scrollHeight, 150)}px`; });
questionInput.addEventListener('keydown', (event) => { if (event.key === 'Enter' && !event.shiftKey) { event.preventDefault(); document.querySelector('#ask-form').requestSubmit(); } });

document.querySelector('#upload-form').addEventListener('submit', async (event) => {
  event.preventDefault();
  const file = document.querySelector('#notes-file').files[0];
  const message = document.querySelector('#upload-message');
  if (!file) { message.textContent = 'Choose a PDF or TXT file first.'; message.className = 'form-message error'; return; }
  const formData = new FormData(event.currentTarget);
  message.textContent = 'Reading your notes…'; message.className = 'form-message';
  try {
    const response = await fetch('/upload/', {method: 'POST', headers: {'X-CSRFToken': csrfToken}, body: formData});
    const data = await response.json();
    if (!response.ok) throw new Error(data.message);
    document.querySelector('#notes-name').textContent = data.filename;
    document.querySelector('#notes-state').classList.add('active');
    document.querySelector('#context-copy').textContent = 'Relevant passages will be included automatically.';
    message.textContent = 'Notes loaded for this session.';
  } catch (error) { message.textContent = error.message; message.className = 'form-message error'; }
});

document.querySelector('#clear-notes').addEventListener('click', async () => {
  await fetch('/clear-notes/', {method: 'POST', headers: {'X-CSRFToken': csrfToken}});
  document.querySelector('#notes-name').textContent = 'No notes loaded';
  document.querySelector('#notes-state').classList.remove('active');
  document.querySelector('#context-copy').textContent = 'I will answer from general coding knowledge.';
  document.querySelector('#upload-message').textContent = 'Notes removed.';
});
