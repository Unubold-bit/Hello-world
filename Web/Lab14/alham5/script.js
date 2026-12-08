const nemeh = document.querySelector("#nemeh");
const zurag = document.querySelector("#zurag");
const avakh = document.querySelector("#avakh");
const toolol = document.querySelector("#toolol");
const ulaan = document.querySelector("#ulaan");
const bugd = document.querySelector("#bugd");

let khairtsag = [
    { ner: "Ball", ongo: "red" },
    { ner: "Car", ongo: "blue" },
    { ner: "Tereg", ongo: "red" }
];

let shuultuur = "bugd";
function render() {

    let kharuulakh = khairtsag;

    if (shuultuur === "red") {
        kharuulakh = khairtsag.filter(function(togloom) {
            return togloom.ongo === "red";
        });
    }

    zurag.innerHTML = "";

    kharuulakh.forEach(function(togloom) {
        zurag.innerHTML +=
            "<li>" + togloom.ner + " (" + togloom.ongo + ")</li>";
    });

    toolol.textContent =
        "Хайрцагт " + khairtsag.length + " тоглоом байна. " +
        "Дэлгэц дээр " + kharuulakh.length + " нь харагдаж байна.";

    console.log("Хайрцагт:", khairtsag);
}

nemeh.addEventListener("click", function() {
    khairtsag.push({ ner: "Баавгай", ongo: "бор" });
    render();
});

avakh.addEventListener("click", function() {
    khairtsag.pop();
    render();
});

bugd.addEventListener("click", function() {
    shuultuur = "bugd";
    render();
});

ulaan.addEventListener("click", function() {
    shuultuur = "red";
    render();
});

render();
