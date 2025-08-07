const micButton = document.getElementById('mic-button');
const responseBox = document.getElementById('voice-response');

const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
const recognition = new SpeechRecognition();

recognition.onstart = () => {
  micButton.innerText = '🎙️ Listening...';
};

recognition.onend = () => {
  micButton.innerText = '🎤';
};

recognition.onresult = (event) => {
  const transcript = event.results[0][0].transcript.toLowerCase();
  responseBox.classList.remove('hidden');
  responseBox.innerText = "You said: " + transcript;

  // Add command-based actions here
  if (transcript.includes("advisory")) {
    window.location.href = "advisory.html";
  } else if (transcript.includes("disease")) {
    window.location.href = "disease.html";
  } else if (transcript.includes("login")) {
    window.location.href = "login.html";
  } else if (transcript.includes("signup")) {
    window.location.href = "signup.html";
  }
};

micButton.addEventListener('click', () => {
  recognition.start();
});
