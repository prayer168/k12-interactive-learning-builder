const app = document.querySelector("#app");
const tabs = document.querySelectorAll(".tab");

const content = {
  mission: "<h2>學習任務</h2><p>請在這裡放入學習目標與任務說明。</p>",
  principle: "<h2>原理探索</h2><p>請在這裡放入核心原理。</p>",
  interaction: "<h2>互動實驗</h2><p>請在這裡建立互動活動。</p>",
  animation: "<h2>動畫模擬</h2><p>請在這裡加入 SVG 或 JavaScript 動畫。</p>",
  application: "<h2>生活應用</h2><p>請在這裡加入生活情境。</p>",
  challenge: "<h2>闖關大挑戰</h2><p>請從 data/quiz.json 載入題目。</p>",
  resources: "<h2>自主學習</h2><p>請從 data/resources.json 載入參考資源。</p>"
};

function render(tabName) {
  app.innerHTML = content[tabName] ?? content.mission;
  app.focus();
}

tabs.forEach((tab) => {
  tab.addEventListener("click", () => {
    tabs.forEach((item) => item.classList.remove("is-active"));
    tab.classList.add("is-active");
    render(tab.dataset.tab);
  });
});

render("mission");
