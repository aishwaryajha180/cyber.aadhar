function initMap(lat, lon) {
  const map = L.map('map').setView([lat, lon], 13);

  L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
    maxZoom: 19,
    attribution: '&copy; OpenStreetMap contributors'
  }).addTo(map);

  L.marker([lat, lon])
    .addTo(map)
    .bindPopup('📍 You are here!')
    .openPopup();
}

function fetchLocation() {
  if (navigator.geolocation) {
    navigator.geolocation.getCurrentPosition(
      (position) => {
        const { latitude, longitude } = position.coords;
        initMap(latitude, longitude);
      },
      (error) => {
        console.error("❌ Location Error:", error);
        alert("❌ Location access denied.");
      }
    );
  } else {
    alert("❌ Geolocation not supported.");
  }
}

document.addEventListener("DOMContentLoaded", fetchLocation);
