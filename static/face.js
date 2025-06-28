document.addEventListener("DOMContentLoaded", () => {
  const video = document.querySelector("#video");
  const captureBtn = document.querySelector("#captureBtn");
  const canvas = document.querySelector("#canvas");

  // Exit if essential elements are missing
  if (!video || !captureBtn || !canvas) return;

  // Start webcam stream
  navigator.mediaDevices.getUserMedia({ video: true })
    .then(stream => {
      video.srcObject = stream;
    })
    .catch(err => {
      alert("📷 Camera access denied.");
      console.error("Camera Error:", err);
    });

  // Handle capture button click
  captureBtn.addEventListener("click", () => {
    const ctx = canvas.getContext("2d");
    ctx.drawImage(video, 0, 0, canvas.width, canvas.height);
    const imageData = canvas.toDataURL("image/png");

    fetch("/face-match", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ image: imageData })
    })
    .then(res => res.json())
    .then(data => {
      alert("✅ Match Result: " + data.result);
    })
    .catch(error => {
      console.error("❌ Error during face match:", error);
      alert("❌ Face match failed.");
    });
  });
});
