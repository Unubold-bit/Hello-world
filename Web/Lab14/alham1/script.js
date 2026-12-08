const nemeh = document.querySelector("#nemeh");
const zurag = document.querySelector("#zurag");

let khairtsag = ["Ball", "Car"];

console.log("Ehend khairstag:", khairtsag);

// Not reaching the box, adding directly on the picture
nemeh.addEventListener("click", function() {
    zurag.innerHTML += "<li>Bear</li>";
    console.log("Khairtsag:", khairtsag);
});