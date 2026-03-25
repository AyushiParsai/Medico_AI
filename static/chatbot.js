document.addEventListener("DOMContentLoaded", function () {
  const sendBtn = document.getElementById("sendBtn");
  const userInput = document.getElementById("userInput");
  const chatOutput = document.getElementById("chatOutput");

  sendBtn.addEventListener("click", sendMessage);
  userInput.addEventListener("keypress", function (e) {
    if (e.key === "Enter") sendMessage();
  });

  function sendMessage() {
    const message = userInput.value.trim();
    if (!message) return;

    const userDiv = document.createElement("div");
    userDiv.classList.add("user-message");
    userDiv.textContent = "🧑 " + message;
    chatOutput.appendChild(userDiv);

    userInput.value = "";

    fetch("/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message: message }),
    })
      .then((res) => res.json())
      .then((data) => {
        const botDiv = document.createElement("div");
        botDiv.classList.add("bot-message");
        botDiv.textContent = "🤖 " + data.response;
        chatOutput.appendChild(botDiv);
        chatOutput.scrollTop = chatOutput.scrollHeight;
      })
      .catch(() => {
        const errDiv = document.createElement("div");
        errDiv.classList.add("bot-message");
        errDiv.textContent = "⚠️ Unable to connect to the chatbot.";
        chatOutput.appendChild(errDiv);
      });
  }
});
