const nemeh = document.querySelector("#nemeh");
const avakh = document.querySelector("#avakh");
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
        toolol.textContent = "Хайрцагт хоосон байна.";
    } else {
        toolol.textContent = "Хайрцагт " + khairtsag.length + " тоглоом байна.";
    }

    localStorage.setItem("khairstag", JSON.stringify(khairtsag));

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

render();