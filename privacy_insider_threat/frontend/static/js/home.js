function simulate() {
    const users = ["Alice", "Bob", "Charlie", "David", "Eve"];
    const devices = ["Office PC", "Mobile", "Laptop"];
    
    // 1. Start Animation
    document.getElementById("scanner").classList.add("active");
    document.getElementById("riskBox").innerText = "ANALYZING...";
    document.getElementById("riskBox").style.background = "#ddd";
    document.getElementById("riskBox").style.color = "#555";
    document.getElementById("reason").innerText = "Processing metadata...";

    // 2. Delay for 1 second (to look like it's thinking)
    setTimeout(() => {
        document.getElementById("scanner").classList.remove("active");

        let user = users[Math.floor(Math.random() * users.length)];
        let time = Math.floor(Math.random() * 24);
        let files = Math.floor(Math.random() * 1200);
        let device = devices[Math.floor(Math.random() * devices.length)];

        document.getElementById("user").innerText = user;
        document.getElementById("time").innerText = time + ":00";
        document.getElementById("files").innerText = files;
        document.getElementById("device").innerText = device;

        let risk = "Low";
        let reason = "Normal user behavior.";

        // --- THE LOGIC ---
        if (time < 6 || time > 22) { 
            risk = "Medium"; 
            reason = "Anomaly: Unusual login hours detected."; 
        }
        if (files > 500) { 
            risk = "High"; 
            reason = "Anomaly: Massive file exfiltration attempt."; 
        }
        if (device !== "Office PC" && files > 300) { 
            risk = "Medium"; 
            reason = "Anomaly: High access on untrusted device."; 
        }

        const box = document.getElementById("riskBox");
        box.innerText = risk.toUpperCase() + " RISK DETECTED";
        box.style.color = "white";

        if (risk === "Low") box.style.background = "#16a34a"; // Green
        if (risk === "Medium") box.style.background = "#f59e0b"; // Orange
        if (risk === "High") box.style.background = "#dc2626"; // Red

        document.getElementById("reason").innerText = reason;

    }, 1000);
}