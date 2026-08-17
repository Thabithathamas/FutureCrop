/* FutureCrop Frontend Client Logic */
document.addEventListener("DOMContentLoaded", function () {
  console.log("FutureCrop JS Loaded.");
  
  // Initialize Chart.js if canvas element exists
  const forecastCanvas = document.getElementById("forecastChart");
  if (forecastCanvas && typeof Chart !== "undefined") {
    new Chart(forecastCanvas, {
      type: "line",
      data: {
        labels: ["May 14", "May 15", "May 16", "May 17", "May 18", "May 19", "May 20"],
        datasets: [{
          label: "Price Forecast (₹/kg)",
          data: [20.0, 22.5, 24.1, 26.8, 27.2, 27.8, 28.45],
          borderColor: "#16a34a",
          backgroundColor: "rgba(22, 163, 74, 0.1)",
          borderWidth: 3,
          tension: 0.3,
          fill: true,
          pointBackgroundColor: "#16a34a",
          pointRadius: 5
        }]
      },
      options: {
        responsive: true,
        plugins: {
          legend: { display: false }
        },
        scales: {
          y: { beginAtZero: false, min: 16, max: 32 }
        }
      }
    });
  }

  const marketTrendCanvas = document.getElementById("marketTrendChart");
  if (marketTrendCanvas && typeof Chart !== "undefined") {
    new Chart(marketTrendCanvas, {
      type: "line",
      data: {
        labels: ["May 7", "May 11", "May 15", "May 19", "May 23"],
        datasets: [
          {
            label: "Last 7 Days",
            data: [28, 32, 27, 33, 31],
            borderColor: "#16a34a",
            borderWidth: 2,
            tension: 0.3,
            pointRadius: 4
          },
          {
            label: "Last 30 Days",
            data: [20, 24, 21, 25, 20],
            borderColor: "#2563eb",
            borderWidth: 2,
            tension: 0.3,
            pointRadius: 4
          }
        ]
      },
      options: {
        responsive: true,
        plugins: { legend: { position: "top" } }
      }
    });
  }
});
