const ner = document.querySelector("#ner");
const chukhal = document.querySelector("#chukhal");

const nemeh = document.querySelector("#nemeh");
const ustgah = document.querySelector("#ustgah");

const bugd = document.querySelector("#bugd");
const zuvhunChukhal = document.querySelector("#zuvhunChukhal");

const jagsaalt = document.querySelector("#jagsaalt");
const toolol = document.querySelector("#toolol");

let ajiluud = [
    { ner: "Даалгавар хийх", chukhal: true },
    { ner: "Ном унших", chukhal: false },
    { ner: "Код бичих", chukhal: true }
];

let shuultuur = "bugd";
function render() {

    let kharuulakh = ajiluud;

    if (shuultuur === "chukhal") {
        kharuulakh = ajiluud.filter(function(ajil) {
            return ajil.chukhal === true;
        });
    }

    jagsaalt.innerHTML = "";

    kharuulakh.forEach(function(ajil) {

        let temdeglel = ajil.chukhal ? "Чухал" : "Энгийн";

        jagsaalt.innerHTML +=
            "<li>" + ajil.ner + " (" + temdeglel + ")</li>";

    });

    let chukhalToo = ajiluud.filter(function(ajil) {
        return ajil.chukhal === true;
    }).length;

    toolol.textContent =
        "Нийт " + ajiluud.length + " ажил, " +
        "үүнээс " + chukhalToo + " нь чухал. " +
        "Дэлгэц дээр " + kharuulakh.length + " ажил харагдаж байна.";

    console.log("Ажлууд:", ajiluud);
}

nemeh.addEventListener("click", function() {

    let ajliinNer = ner.value.trim();

    if (ajliinNer === "") {
        alert("Ажлын нэрээ оруулна уу!");
        return;
    }

    ajiluud.push({
        ner: ajliinNer,
        chukhal: chukhal.checked
    });

    ner.value = "";
    chukhal.checked = false;

    render();
});

ustgah.addEventListener("click", function() {

    ajiluud.pop();

    render();
});

bugd.addEventListener("click", function() {

    shuultuur = "bugd";

    render();
});

zuvhunChukhal.addEventListener("click", function() {

    shuultuur = "chukhal";

    render();
});

render();
