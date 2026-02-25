document.addEventListener("DOMContentLoaded", () => {
    const c = document.getElementById("riskChart");
    if (!c) return;

    const high = c.dataset.high;
    const medium = c.dataset.medium;
    const low = c.dataset.low;

    new Chart(c, {
        type: "doughnut", // Changed to Doughnut for modern look
        data: {
            labels: ["High Risk", "Medium Risk", "Low Risk"],
            datasets: [{
                data: [high, medium, low],
                backgroundColor: ["#dc2626", "#f59e0b", "#16a34a"],
                borderWidth: 0,
                hoverOffset: 4
            }]
        },
        options: {
            responsive: true,
            cutout: '70%',
            plugins: {
                legend: { position: 'bottom' }
            }
        }
    });
});