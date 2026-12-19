const tg = window.Telegram?.WebApp || null;

if (tg) {
  tg.ready();
  tg.expand();
}

const QUEST_TASKS = [
  "Знайди стародавній символ, захований біля найвищого дерева.",
  "Пройди стежкою до водоспаду й розгадай загадку мандрівника.",
  "Збери три світлячки, щоб освітити шлях до таємної печери.",
  "Відшукай загублену мапу в руїнах старої вежі.",
  "Допоможи лісовому охоронцю відновити магічний компас."
];

const INVENTORY_POOL = [
  "Смолоскип",
  "Мотузка",
  "Компас",
  "Аптечка",
  "Фляга з водою",
  "Стародавній ключ"
];

const questText = document.getElementById("quest-text");
const questButton = document.getElementById("quest-button");
const inventoryList = document.getElementById("inventory-list");
const inventoryButton = document.getElementById("inventory-button");
const diceResult = document.getElementById("dice-result");
const diceButton = document.getElementById("dice-button");

let currentTask = "";
let sendQuestButton;

questButton.addEventListener("click", () => {
  const taskIndex = Math.floor(Math.random() * QUEST_TASKS.length);
  currentTask = QUEST_TASKS[taskIndex];
  questText.textContent = currentTask;

  if (!sendQuestButton) {
    sendQuestButton = document.createElement("button");
    sendQuestButton.id = "send-quest-button";
    sendQuestButton.type = "button";
    sendQuestButton.textContent = "Надіслати завдання в Telegram";
    questButton.insertAdjacentElement("afterend", sendQuestButton);
    sendQuestButton.addEventListener("click", () => {
      if (!tg || typeof tg.sendData !== "function") {
        window.alert("Відкрий Mini App через Telegram, щоб надіслати завдання.");
        return;
      }

      tg.sendData(JSON.stringify({ type: "quest", task: currentTask }));
    });
  }
});

inventoryButton.addEventListener("click", () => {
  const availableItems = [...INVENTORY_POOL];
  const selectedItems = [];

  for (let i = 0; i < 3; i += 1) {
    const itemIndex = Math.floor(Math.random() * availableItems.length);
    selectedItems.push(availableItems.splice(itemIndex, 1)[0]);
  }

  inventoryList.replaceChildren();
  selectedItems.forEach((item) => {
    const listItem = document.createElement("li");
    listItem.textContent = item;
    inventoryList.appendChild(listItem);
  });
});

diceButton.addEventListener("click", () => {
  const roll = Math.floor(Math.random() * 6) + 1;
  diceResult.textContent = `🎲 Кубик долі показав: ${roll}! Твоя удача зростає.`;
});
