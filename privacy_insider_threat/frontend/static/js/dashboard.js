new Chart(document.getElementById("riskChart"), {
    type: "bar",
    data: {
        labels: ["High", "Medium", "Low"],
        datasets: [{
            data: [1,1,6],
            backgroundColor: ["red","orange","green"]
        }]
    }
});
