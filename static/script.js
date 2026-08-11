const form = document.querySelector("#chat-form");
const input = document.querySelector("#message-input");
const messages = document.querySelector("#messages");

const suggestions = document.querySelectorAll(
  ".suggestions button"
);

function addMessage(
  text,
  role,
  handoff = false
) {
  const message = document.createElement("div");

  message.className =
    `message ${role}${handoff ? " handoff" : ""}`;

  message.textContent = text;

  messages.appendChild(message);
  messages.scrollTop = messages.scrollHeight;

  return message;
}

async function sendMessage(text) {
  const cleanText = text.trim();

  if (!cleanText) {
    return;
  }

  addMessage(cleanText, "user");

  input.value = "";
  input.disabled = true;

  const typing = addMessage(
    "Digitando...",
    "bot typing"
  );

  try {
    const response = await fetch("/api/chat", {
      method: "POST",

      headers: {
        "Content-Type": "application/json",
      },

      body: JSON.stringify({
        message: cleanText,
      }),
    });

    const data = await response.json();

    typing.remove();

    addMessage(
      data.answer
        || data.error
        || "Não foi possível responder.",
      "bot",
      data.handoff
    );
  } catch (error) {
    typing.remove();

    addMessage(
      "O serviço está indisponível. "
        + "Tente novamente em alguns instantes.",
      "bot"
    );
  } finally {
    input.disabled = false;
    input.focus();
  }
}

form.addEventListener(
  "submit",
  (event) => {
    event.preventDefault();
    sendMessage(input.value);
  }
);

suggestions.forEach((button) => {
  button.addEventListener(
    "click",
    () => sendMessage(button.textContent)
  );
});