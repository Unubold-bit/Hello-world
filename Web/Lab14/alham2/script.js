const nemeh = document.querySelector("#nemeh");
const zurag = document.querySelector("#zurag");

let khairtsag = ["Ball", "Car"];

console.log("Ehend khairstag:", khairtsag);

// Not reaching the box, adding directly on the picture

function render() {
    zurag.innerHTML ="";
    khairtsag.forEach(function (togloom) {
        zurag.innerHTML += "<li>" + togloom + "</li>";
        
    });
    console.log("Khairstagt:", khairtsag);
}

nemeh.addEventListener("click", function (){
    khairtsag.push("Baavgai");
    render();
})

render();