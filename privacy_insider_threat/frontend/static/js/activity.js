function previewRisk() {
    let time = document.getElementById("time").value;
    let files = document.getElementById("files").value;
    let device = document.getElementById("device").value;
    let card = document.getElementById("previewCard");
    let text = document.getElementById("preview");

    let risk = "Low";
    let color = "#16a34a"; // Green

    if (time && (time < 6 || time > 22)) { risk = "Medium"; color = "#ea580c"; }
    if (files > 500) { risk = "High"; color = "#dc2626"; }
    if (device !== "Office PC" && files > 300) { risk = "Medium"; color = "#ea580c"; }

    text.innerText = risk;
    text.style.color = color;
    card.style.borderLeftColor = color;
}