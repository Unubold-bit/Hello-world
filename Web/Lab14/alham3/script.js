const nemeh = document.querySelector("#nemeh");
const zurag = document.querySelector("#zurag");
const avakh = document.querySelector("#avakh");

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

avakh.addEventListener("click", function() {
    khairtsag.pop();
    render();
})
render();