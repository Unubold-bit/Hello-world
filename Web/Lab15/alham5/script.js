const nemeh = document.querySelector("#nemeh");
const avakh = document.querySelector("#avakh");
const zakhialakh = document.querySelector("#zakhialakh");
const medee = document.querySelector("#medee");
const zurag = document.querySelector("#zurag");
const toolol = document.querySelector("#toolol");

let khairtsag = JSON.parse(localStorage.getItem("khairtsag"));

if (khairtsag === null) {
 khairtsag = ["Бөмбөг", "Машин"];
}
function render() {
    zurag.innerHTML = "";
    khairtsag.forEach(function (togloom) {
    zurag.innerHTML += "<li>" + togloom + "</li>";
    });
    if (khairtsag.length === 0) {
    toolol.textContent = "Хайрцаг хоосон байна";
    } else {
    toolol.textContent = "Хайрцагт " + khairtsag.length + " тоглоом байна";
    }

    localStorage.setItem("khairtsag", JSON.stringify(khairtsag));
    console.log("Хайрцагт:", khairtsag);
}

nemeh.addEventListener("click", function () {
    khairtsag.push("Баавгай");
    render();
});

avakh.addEventListener("click", function () {
    khairtsag.pop();
    render();
});

zakhialakh.addEventListener("click", async function() {
    medee.textContent = "Захилга хүлээж байна...";

    try {
        const khariu = await fetch("delguur.json");

        if (!khariu.ok) {
            throw new Error("Дэлгүүр олдсонгүй");
        }

        const shine = await khariu.json();
        shine.forEach(function (togloom) {
            khairtsag.push(togloom);
        });

        medee.textContent = "Захиалга ирлээ!";
        render();
        
    } catch (aldaa) {
        medee.textContent = "Захиалга ирсэнгүй: " + aldaa.message;

    }
});

render();
