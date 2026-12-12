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

questButton.addEventListener("click", () => {
  const taskIndex = Math.floor(Math.random() * QUEST_TASKS.length);
  questText.textContent = QUEST_TASKS[taskIndex];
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
