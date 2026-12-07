const choices = ["rock", "paper", "scissors"];
const playerDisplay = document.getElementById("playerDisplay");
const computerDisplay = document.getElementById("computerDisplay");
const resultDisplay = document.getElementById("resultDisplay");

function playGame(playerChoice) {
  const computerChoice = choices[Math.floor(Math.random() * 3)];
  let result = "";

  if (playerChoice === computerChoice) {
    result === "IT'S A TIE!";
  } else {
    switch (playerChoice) {
      case "rock":
        result = computerChoice === "scissors" ? "YOU WIN!" : "YOU LOST";
        break;
      case "paper":
        result = computerChoice === "rock" ? "YOU WIN!" : "YOU LOST";
        break;
      case "scissort":
        result = computerChoice === "paper" ? "YOU WIN!" : "YOU LOST";
        break;
    }
  }

  playerDisplay.textContent = `PLAYER: ${playerChoice}`;
  computerChoiceDisplay.textContent = `COMPUER: ${computerChoice}`;
  resultDisplay.textContent = result;
}
