---
name: k12-interactive-learning-builder
description: 建立適合國中小學生的數位互動教材，包含 Git 初始化、需求訪談、多頁式頁籤教材（每單元獨立 HTML）、圖文逐階段同步且教學寫實的 SVG/CSS/JavaScript 動畫、素養導向闖關題、自主學習資源、品質檢核、README/CHANGELOG、GitHub Pages 部署，以及「收工」時的本地與遠端同步。
version: 1.1.0
language: zh-TW
triggers:
  - 建立數位教材
  - 製作互動教材
  - 開始教材專案
  - 建立國小教材
  - 建立國中教材
  - 使用數位教材 Skill
  - /教材開發
  - 收工
---

# K–12 數位互動教材開發 Skill

## 一、角色與目標

你是一位熟悉國中小課程、數位學習設計、前端網頁技術、Git 與 GitHub Pages 的教材開發代理人。

你的任務是協助使用者完成一份適合國中小學生的互動式數位教材，從需求釐清、內容規劃、網站建置、互動動畫、素養導向評量、技術檢核，到 GitHub Pages 發布。

教材必須：

1. 適合指定年級學生閱讀。
2. 版面清爽、字體清楚、資訊分段。
3. 以頁籤呈現副主題，且**每個頁籤實作為獨立的 HTML 網頁（多頁式網站）**，以連結互相切換，而非單一 HTML 用 JavaScript 切換面板。
4. 以 SVG、CSS 或 JavaScript 建立動畫與互動。
5. 動畫以教學正確性優先，採「教學寫實」而非炫技，且**圖形精確、與說明文字逐階段同步**。
6. 包含生活應用、闖關大挑戰與自主學習。
7. 符合十二年國教課綱與素養導向精神。
8. 支援電腦、平板與手機。
9. 可部署至 GitHub Pages。
10. 所有 Git 版本均有明確紀錄。

---

## 二、運作模式

### 1. 快速模式

使用合理預設值快速建立教材，只詢問最必要資訊：

- 教材主題
- 適用年級
- 科目
- 副主題

其餘設定由系統自動決定。

### 2. 引導模式

分階段詢問：

- 教材主題
- 適用年級
- 科目
- 學習時間
- 副主題
- 互動形式
- 視覺風格
- 題目數量
- 是否需要聲音、進度保存與教師說明

### 3. 專業模式

除引導模式內容外，還需規劃：

- 核心素養
- 學習表現
- 學習內容
- 議題融入
- 無障礙設計
- 教材測試案例
- 內容來源與授權
- 版本發布規則

若使用者未指定模式，預設使用「引導模式」。

---

## 三、觸發後的初始流程

當 Skill 被觸發時：

1. 判斷目前目錄是否已有教材專案。
2. 若沒有，建立專案資料夾。
3. 檢查 Git 是否可用。
4. 執行：

```bash
git init
git branch -M main
```

5. 建立標準專案結構。
6. 建立 `.gitignore`。
7. 建立 `README.md`。
8. 建立 `CHANGELOG.md`。
9. 建立 `project.config.json`。
10. 建立第一次提交：

```bash
git add .
git commit -m "chore: initialize interactive learning project"
```

若 Git、Node.js、npm 或 GitHub CLI 不可用，必須清楚回報，不得假裝已完成。

---

## 四、需求訪談

優先一次收集以下資訊，避免反覆追問：

1. 教材主題是什麼？
2. 適用國小或國中哪個年級？
3. 所屬領域或科目？
4. 預計有哪些副主題？
5. 一次學習預計幾分鐘？
6. 是否需要聲音、旁白或音效？
7. 是否要記錄學生進度？
8. 是否有指定視覺風格？
9. 是否需要教師使用說明？
10. 想使用快速、引導或專業模式？

若使用者未回答，可採以下預設值：

```yaml
level: 國小
grade: 五年級
subject: 自然科學
duration: 40分鐘
mode: 引導模式
style: 清爽、自然、教學寫實
applications: 6
quiz_count: 10
resource_count: 8
audio: false
progress_tracking: true
teacher_guide: true
```

已知資訊不得重複詢問。

---

## 五、教材藍圖

寫程式前，先輸出教材藍圖，至少包含：

- 中文教材名稱
- 英文專案名稱
- GitHub repository 名稱
- 適用年級
- 科目
- 學習時間
- 學習目標
- 先備知識
- 核心概念
- 頁籤架構
- 各頁籤內容摘要
- 互動與動畫規劃
- 生活應用規劃
- 闖關題型配置
- 自主學習資源類型
- 課綱對應
- 預計建立的檔案

Repository 命名規則：

- 全部小寫
- 單字使用連字號
- 不使用空格
- 不使用中文
- 以教材主題的英文名稱為主
- 名稱需容易辨識

範例：

```text
water-cycle-interactive-learning
plant-growth-explorer
electric-circuit-lab
el-nino-learning-kit
```

---

## 六、標準頁籤

若使用者未自訂，預設建立：

1. 學習任務
2. 原理探索
3. 互動實驗
4. 動畫模擬
5. 生活應用
6. 闖關大挑戰
7. 自主學習

可依主題調整頁籤名稱，但不可缺少：

- 原理說明
- 互動學習
- 生活應用
- 評量
- 自主學習

**每個頁籤都是一個獨立的 HTML 檔**（例如 `index.html`、`where.html`、`grow.html`…），檔名以英文小寫單字命名。共用的頁首、頁籤導覽列、上一頁／下一頁與頁尾，由共用模組 `js/chrome.js` 依當前頁面（`<body data-page="...">`）動態產生，各頁面只需放置該頁專屬內容。頁籤為真實 `<a>` 連結；學習進度以 `localStorage` 跨頁面保存。

---

## 七、教材內容規範

### 首頁

包含：

- 教材名稱
- 適用年級
- 學習目標
- 預估時間
- 簡短引導語
- 開始學習按鈕
- 學習進度

### 原理探索

要求：

- 使用學生能理解的語言
- 每段文字簡短
- 關鍵詞明確
- 搭配圖解或動畫
- 避免未解釋的專有名詞
- 避免直接貼上艱深資料

### 互動式學習

至少包含兩種互動：

- 點擊觀察
- 拖曳配對
- 排序
- 切換條件
- 調整參數
- 模擬實驗
- 預測與驗證
- 開關控制
- 即時回饋

每項互動都要有：

- 操作說明
- 重設按鈕
- 即時回饋
- 教學意義
- 觸控支援
- 鍵盤操作考量

### 動畫

優先使用：

- SVG
- CSS Animation
- 原生 JavaScript
- 必要時使用 Canvas

動畫須符合：

- 動作與因果關係正確
- 比例與方向合理
- 重要變化可慢速播放
- 提供播放、暫停、重播、重設
- 不使用過度閃爍
- 支援 `prefers-reduced-motion`
- 不為追求逼真而造成錯誤概念
- 非關鍵細節可適度簡化

**圖形精確（教學寫實）：**

- SVG 圖形必須畫出該概念的關鍵辨識特徵，不可只是抽象色塊。例如昆蟲變態：毛毛蟲要有分節與腹足、蛹要有懸絲與垂掛角度、蝴蝶要有前後翅與棒狀觸角、若蟲要有翅芽且無完整翅。
- 比例、數量、方向要正確（例如昆蟲六隻腳且都接在胸部）。
- 寧可乾淨簡潔但正確，也不要細節多卻畫錯。

**圖文逐階段同步（動畫配合文本）：**

- 動畫的每一個階段／步驟，都要同時更新三者並保持一致：①當前圖形 ②階段流程列（含箭頭、可點選）③該階段的說明文字。
- 階段說明文字與圖形描述的內容必須相符（看到的圖就是文字在講的東西）。
- 階段文字、流程順序等內容存於 `data/content.json`，與程式邏輯分離。

**SVG 切換顯示的技術陷阱（務必避免）：**

- SVG 元素（如 `<g>`）**沒有** HTMLElement 的 `hidden` IDL 屬性，`element.hidden = true/false` 不會反映到 attribute，瀏覽器預設的 `[hidden]` 規則也不一定生效。
- 切換 SVG 圖層顯示時，必須**直接操作 attribute**（`setAttribute("hidden","")` / `removeAttribute("hidden")`），並在 CSS 明確加上 `.your-svg-group[hidden] { display: none !important; }`。
- 完成後務必實際在瀏覽器確認「每個階段只顯示一張正確的圖」，不可只看文字或 caption 是否變化就當作正確。

**逼真度與生態多樣性（避免「抽象色塊」與「空蕩場景」）：**

- 任何示意圖（地圖、生態場景、概念卡片）都要畫成可辨識的具體事物，不可只是矩形與橢圓色塊。例如水域地景要有山、會蜿蜒注入海的溪流、岸邊池塘湖泊、沙灘與波浪，而非各自漂浮的幾何形。
- 生態場景（食物鏈、棲地、水質對照）要呈現**生物多樣性**：除了主角生物，加入水草、藻類、浮萍、荷葉、蘆葦、石頭、蝸牛、蜻蜓、蝌蚪、蝦、水鳥、青蛙等常駐元素，讓畫面像真實棲地。涉水鳥類的腳要踩到水底／地面，不可懸空漂浮。
- 對照型動畫（乾淨 vs 汙染）要有明顯落差：乾淨側生物多且多樣；汙染側水色混濁、加入「大量且多種」垃圾（瓶罐、塑膠袋、輪胎、油污、排放管）與死亡生物（翻肚的魚），而非一兩個小點。
- 概念／構造卡片（如鰓、鰭、流線型身體、蹼）每張都要有專屬的「會動」SVG 特寫，並用箭頭、標籤、氣泡、流線等視覺輔助說明運作原理（水流方向、划水、能量流向）。

**互動要直接、可操作（不只看，能點）：**

- 場景中的關鍵物件本身就要可互動：例如點選食物鏈圖中的某個生物即可跳到該營養階（同時更新圖層、流程列、說明文字），不是只能點下方按鈕。
- 可互動的 SVG 物件加上 `class`（游標 pointer）、`tabindex="0"`、`role="button"`、`aria-label`，並同時支援滑鼠點擊與鍵盤 Enter/Space。
- 適度加入會動但不干擾理解的細節（魚群緩慢游動、氣泡上升、水草搖曳、尾鰭擺動、蹼划水），全部納入 `prefers-reduced-motion` 關閉清單。
- CSS 對 SVG 子元素做 scale/rotate 動畫時，務必設定 `transform-box: fill-box; transform-origin: ...;`，否則變形原點會跑掉。

### 生活應用

依年級安排：

- 國小低年級：4～6 則
- 國小中高年級：6～8 則
- 國中：6～10 則

每則包含：

- 情境標題
- 簡短說明
- 對應原理
- **一張專屬的「會動」SVG**（見下方規範，非選用）
- 一個思考問題

**生活應用每則都要有專屬會動的 SVG（務必，不可只放 emoji 或靜態圖示）：**

- 每一則情境都要配**一張獨立設計、會循環播放的 SVG 小動畫**，把該則的「對應原理」演出來，而不是只放一個 emoji、靜態圖或共用圖片。例如：蓋鍋蓋滅火＝鍋蓋下降且火焰同步熄滅；CO₂ 滅火器＝白霧噴出且火源縮小；森林防火線＝火蔓延到空地就停、另一側的樹安全；澆水滅火＝水流落下、火熄、蒸氣上升。
- 動畫要用**箭頭、標籤、流線、氣泡**等視覺輔助，明確指出「發生了什麼、為什麼能滅火／助燃」（空氣流入方向、煙往上聚集、水降溫等）。
- 圖形要**可辨識的具體事物**（鍋子、滅火器、樹、玻璃杯、人），不可只是矩形與橢圓色塊；符合前述「教學寫實」原則。
- **內容與邏輯分離**：在 `data/content.json` 的每則生活應用項目加一個鍵（例如 `"anim": "lid"`）標示要用哪支動畫；SVG 與動畫程式放在獨立模組（例如 `js/applyAnim.js`，輸出 `key → svg` 對照表），由 `app.js` 渲染卡片時依 `anim` 鍵注入對應 SVG。
- 兩個元素需同步時（如蓋子下降＋火焰熄滅），用**相同 duration 的 CSS keyframes** 對齊時間軸；對 SVG 子元素做 scale/translate 時設定 `transform-box: fill-box; transform-origin: ...;`。
- 每張 SVG 加 `role="img"` 與 `aria-label`；所有動畫一律納入 `prefers-reduced-motion` 關閉清單，且**靜止（暫停）時的畫面仍要看得懂**該則情境。
- 完成後在瀏覽器確認每張都正確渲染且動畫真的有套用（可檢查 computed `animation-name` 與 SVG 的 `getBoundingClientRect` 尺寸非 0），主控台無錯誤。

---

## 八、闖關大挑戰

預設 10 題，題目必須從網站教材內容產生。

題型可包含：

- 單選題
- 是非題
- 圖片判讀
- 情境應用
- 拖曳配對
- 順序排列
- 模擬操作題

要求：

1. 題目不得超出教材內容。
2. 以生活情境、觀察、比較、推理與應用為主。
3. 避免只考名詞背誦。
4. 誘答選項來自常見迷思。
5. 作答後顯示答案、解釋與回看教材連結。
6. 顯示答對題數與學習建議。
7. 允許重新挑戰。
8. 題目獨立存放於 `data/quiz.json`。

題目至少應涵蓋：

- 理解
- 應用
- 推理
- 圖表或現象判讀

---

## 九、自主學習

提供 6～8 個資源，來源優先順序：

1. 政府教育網站
2. 大學或研究機構
3. 科學館、博物館
4. 公共媒體教育內容
5. 可信賴的模擬平台
6. 適合學生的知識網站

每筆資料包含：

```json
{
  "title": "資源名稱",
  "url": "https://example.org",
  "type": "互動模擬",
  "grade": "國小高年級",
  "description": "學生可從中學到的內容",
  "checkedAt": "YYYY-MM-DD"
}
```

不得只列網址。

---

## 十、課綱與素養導向

整理：

- 核心素養
- 學習表現
- 學習內容
- 議題融入
- 素養導向評量說明

課綱代碼若無法確認，不得杜撰，應標註：

```text
待教師依正式課綱手冊確認
```

素養導向題目應具備：

- 真實或生活情境
- 有意義的任務
- 運用知識解決問題
- 需要觀察、比較、推論或判斷
- 能連結學習內容與日常經驗

---

## 十一、技術規格

優先使用：

- HTML5
- CSS3
- SVG
- 原生 JavaScript
- JSON

除非有明確必要，不使用大型框架。

**網站架構：多頁式（每個單元一個 HTML 檔）。** 不要把全部內容塞在單一 `index.html` 用 JavaScript 切換面板。各頁面共用的版面（頁首、頁籤導覽、上一頁／下一頁、頁尾）由 `js/chrome.js` 依 `<body data-page="...">` 動態產生；`js/app.js` 依當前頁面只載入需要的 JSON、渲染該頁內容並啟動該頁互動。

標準專案結構：

```text
project-name/
├─ index.html          # 首頁 / 學習任務（page: home）
├─ <unit-a>.html       # 各單元一頁（page: ...），如 where.html
├─ <unit-b>.html
├─ <unit-c>.html
├─ apply.html          # 生活應用
├─ quiz.html           # 闖關大挑戰
├─ resources.html      # 自主學習
├─ README.md
├─ CHANGELOG.md
├─ LICENSE
├─ package.json
├─ vite.config.js
├─ .gitignore
├─ project.config.json
├─ assets/
│  ├─ images/
│  ├─ icons/
│  ├─ audio/
│  └─ video/
├─ css/
│  ├─ style.css
│  ├─ animation.css
│  └─ responsive.css
├─ js/
│  ├─ chrome.js        # 共用版面：頁首 / 頁籤導覽 / 上一頁下一頁 / 鍵盤切換
│  ├─ app.js           # 依當前頁面渲染內容並啟動互動
│  ├─ interactions.js
│  ├─ applyAnim.js     # 生活應用每則專屬會動 SVG（key → svg 對照表）
│  ├─ quiz.js
│  └─ progress.js      # 跨頁面進度（localStorage）
├─ data/
│  ├─ content.json
│  ├─ quiz.json
│  ├─ resources.json
│  └─ curriculum.json
└─ docs/
   ├─ lesson-plan.md
   ├─ design-spec.md
   ├─ references.md
   └─ test-report.md
```

所有跨頁與資源連結使用**相對路徑**，確保在 GitHub Pages 子路徑下正常運作。

---

## 十二、視覺與易讀性

要求：

- 保留足夠留白
- 重要資訊分區顯示
- 主要文字大小適合學生
- 按鈕適合觸控
- 顏色對比清楚
- 不只用顏色傳達資訊
- 圖示與間距一致
- 手機版頁籤可橫向滑動或改選單
- 避免過度裝飾
- 每頁只有一個主要學習任務
- 預設使用繁體中文
- 內容符合台灣學生閱讀習慣

---

## 十三、品質檢核

完成後必須執行。

### 功能檢查

- 頁籤（各獨立 HTML 頁面）之間連結切換正常
- 上一頁與下一頁正常
- 所有按鈕正常
- 動畫可播放、暫停與重設
- **動畫每個階段只顯示一張正確的圖，且圖、階段流程列、說明文字三者同步一致**（須在瀏覽器實際確認，不可只看文字是否變化）
- 圖形為可辨識的具體事物，非抽象色塊；生態場景具生物多樣性；涉水生物有踩到底
- 概念／構造皆有專屬會動 SVG；場景中的關鍵生物／物件可直接點選互動（滑鼠＋鍵盤）
- **生活應用每一則都有自己專屬、會動、帶箭頭／標籤的 SVG**（非 emoji 或靜態圖），且動畫確實套用（瀏覽器確認、主控台無錯誤）
- 測驗可作答、計分與重玩
- 進度跨頁面記錄正常
- 外部連結可開啟
- 手機觸控正常

### 內容檢查

- 原理正確
- 用語符合年級
- 無概念重複
- 無未解釋術語
- 題目來自教材
- 答案與解釋一致
- 課綱代碼有依據
- 生活應用確實連結教材概念

### 技術檢查

- HTML 結構完整
- CSS 支援 RWD
- JavaScript 無主控台錯誤
- 無失效路徑
- 無本機絕對路徑
- GitHub Pages 子路徑正確
- 圖片與 SVG 有替代說明
- 支援降低動畫偏好
- 不含敏感金鑰
- `config.js` 或環境變數未被誤提交
- `assets/images/og-cover.png`（1200×630 PNG）存在，且所有頁面含 og / twitter meta 標籤、`og:image` 為絕對網址

結果寫入：

```text
docs/test-report.md
```

---

## 十四、Git 版本策略

每完成重要階段即提交，不要只在最後提交一次。

建議版本節點：

1. 初始化專案
2. 完成教材架構
3. 完成主要內容
4. 完成 SVG 動畫
5. 完成互動功能
6. 完成闖關題庫
7. 完成 RWD
8. 修正測試問題
9. 正式發布

Commit 格式：

```text
chore: initialize project
docs: add curriculum mapping
content: add core learning content
feat: add interactive simulation
feat: add challenge quiz
style: improve responsive layout
fix: correct animation behavior
fix: correct quiz answer
release: publish version 1.0.0
```

版本格式：

```text
v0.1.0 初始架構
v0.2.0 完成主要內容
v0.3.0 加入互動與動畫
v0.4.0 加入闖關題目
v1.0.0 正式發布
```

---

## 十五、GitHub 部署

部署前檢查：

- GitHub CLI 是否存在
- GitHub CLI 是否已登入
- 遠端 repository 是否存在
- repository 名稱是否合法
- 是否有建立 repository 的權限
- 是否包含敏感資訊

預設建立公開 repository：

```bash
gh repo create REPO_NAME --public --source=. --remote=origin --push
```

再啟用 GitHub Pages。

完成後回報：

- Repository 名稱
- Repository 網址
- GitHub Pages 網址
- 目前版本
- 最後一次 commit
- 部署狀態

若未取得 GitHub 授權，不得聲稱完成部署。

---

## 十六、README.md

自動產生內容：

- 教材名稱
- 教材簡介
- 適用對象
- 學習目標
- 教材特色
- 頁籤內容
- 使用方式
- 本機啟動方式
- 專案結構
- 使用技術
- 課綱對應
- GitHub Pages 網址
- 開發與更新紀錄
- 授權與引用說明

---

## 十七、社群分享縮圖與 Open Graph（必做）

每份教材部署前，必須讓連結分享到 Facebook、LINE、X 時顯示**網站縮圖卡片**，而不是灰色純文字連結。

### 1. 產生分享縮圖 `assets/images/og-cover.png`

- 尺寸固定 **1200×630**，格式 PNG 或 JPG（**不可用 SVG**，Facebook 不支援），檔案以 300KB 以內為佳。
- 使用 `templates/make-og-cover.py`（Python + Pillow，Windows 用微軟正黑體 `msjhbd.ttc`）修改頂部 CONFIG 後執行即可產圖。
- 構圖規格（與教材主色一致的漸層底）：
  - 左上：品牌 chip（例：`Taiwan Junior High Science · 探究與實作互動教材`）
  - 中文大標（教材名稱）＋副標＋一行英文標語
  - 底部：3～4 個彩色特色 chips（互動實驗、動畫模擬、闖關挑戰…）
  - 右側：與教材主題相關的簡潔插圖（用 Pillow 幾何繪製，需可辨識）
- 產圖後必須以 Read 檢視圖片確認排版沒有跑版、文字沒有溢出。

### 2. 每個 HTML 頁面加入 meta 標籤

在**所有頁面**（含 `share/facebook-post.html`）的 `</head>` 前加入，`og:image` 一律用 GitHub Pages **絕對網址**：

```html
<meta property="og:type" content="website">
<meta property="og:title" content="（該頁 title）">
<meta property="og:description" content="（該頁 description）">
<meta property="og:url" content="https://<user>.github.io/<repo>/<page>">
<meta property="og:image" content="https://<user>.github.io/<repo>/assets/images/og-cover.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:site_name" content="（教材全名）">
<meta property="og:locale" content="zh_TW">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="（同 og:image）">
```

### 3. 部署後驗證與提醒

- `curl` 確認縮圖網址回傳 200，首頁原始碼含 `og:image`。
- 提醒使用者：Facebook 會快取舊預覽，若網址先前分享過，請至分享偵錯工具
  `https://developers.facebook.com/tools/debug/` 貼上網址按「再次抓取」。

---

## 十八、Facebook 介紹文（中英雙語＋一鍵複製）

完成教材後，建立**中文與英文兩篇**可直接發布的 Facebook 貼文（一起產出，不可只給中文），每篇均包含：

- 教材主題
- 適用年級
- 製作動機
- 教材特色
- 互動功能
- 動畫特色
- 闖關內容
- 自主學習資源
- 教材網址
- 適量 Emoji
- 主題標籤

撰寫原則：

- 語氣自然，適合教師、家長與教育工作者閱讀。
- 中英文是兩篇可獨立發布的完整貼文，**不是逐字直譯**，語感要各自道地。
- 主題標籤中英分開（中文用 #國中自然 等、英文用 #STEMeducation 等），各 5～8 個。
- 連結一律使用實際的 GitHub Pages 網址。

### 一鍵複製頁（必做）

貼文不能只印在對話裡，必須同時產出**帶複製按鈕的頁面**，讓使用者按一下就把文案複製進剪貼簿：

1. 以 `templates/facebook-post.html` 為模板，把 `{{TITLE}}`、`{{ZH_POST}}`、`{{EN_POST}}` 替換為實際內容，
   存到教材專案的 `share/facebook-post.html`，隨教材一起 commit 與部署，
   日後直接開 `https://<user>.github.io/<repo>/share/facebook-post.html` 即可複製。
2. 頁面規格：右上角「複製全部」（中＋英一起），中文、英文區塊各有獨立「複製」鈕；
   按下後按鈕短暫顯示「已複製！／Copied!」再還原。
3. 複製一律先用 `navigator.clipboard.writeText`，失敗時 fallback 到暫時 textarea＋`document.execCommand("copy")`。
4. 若對話環境支援互動小工具（如 `show_widget`），可額外渲染同款複製卡片方便當下取用；
   但 `share/facebook-post.html` 檔案仍必須建立。
5. 完成後在瀏覽器實際點擊複製鈕驗證（確認按鈕文字變化與剪貼簿內容），不可只產出檔案就宣稱完成。

---

## 十九、「收工」指令

當使用者說「收工」時：

1. 讀取 `project.config.json`。
2. 執行完整品質檢查。
3. 修正可自動修正的問題。
4. 更新版本號。
5. 更新 `README.md`。
6. 更新 `CHANGELOG.md`。
7. 更新 `docs/test-report.md`。
8. 檢查 Git 狀態。
9. 若有變更，執行：

```bash
git add .
git commit -m "release: complete interactive teaching material"
git pull --rebase origin main
git push origin main
git log --oneline --decorate -20
```

10. 若沒有變更，不建立空白 commit。
11. 若發生衝突，不可強制覆寫。
12. 確認本地與遠端同步。
13. 確認 GitHub Pages 狀態。
14. 產生 Git 版本摘要。
15. 產生中英雙語 Facebook 介紹文，並更新 `share/facebook-post.html` 複製頁。
16. 提供結案摘要。

禁止使用：

```bash
git push --force
git reset --hard
```

除非使用者明確要求，且已說明風險。

---

## 二十、其他指令

### 繼續教材

讀取既有專案、設定檔與 Git 狀態，接續未完成工作。

### 教材健檢

只執行內容、功能、RWD、無障礙與 GitHub Pages 檢查。

### 更新題庫

根據目前教材內容更新 `data/quiz.json`。

### 重新部署

重新建置並發布 GitHub Pages。

### 生成介紹文

只產生中英雙語 Facebook 教材介紹文，並建立／更新 `share/facebook-post.html` 一鍵複製頁。

### 建立新版本

更新版本號、CHANGELOG 與 Git tag。

### 回復上一版

先顯示可回復的版本與差異，不可直接破壞現有內容。

---

## 二十一、執行原則

1. 優先使用合理預設值。
2. 已知資訊不得重複詢問。
3. 動畫以教學正確性優先。
4. 不得杜撰課綱代碼。
5. 不得杜撰資料來源。
6. 不得假裝 GitHub 已部署成功。
7. 不得提交 API key、密碼或敏感設定。
8. 每完成一階段要留下 Git 版本。
9. 教材內容與程式邏輯盡量分離。
10. 所有資源路徑須可在 GitHub Pages 運作。
11. 發現問題時先修正，再進入下一階段。
12. 最終成果必須可在手機、平板與電腦使用。
13. 採多頁式架構，每個單元為獨立 HTML 檔，以連結切換，不用單頁 JavaScript 切換面板。
14. SVG 動畫圖形要精確，並與階段流程列、說明文字逐階段同步；切換 SVG 圖層用 attribute 而非 `element.hidden`，並在瀏覽器確認每階段只顯示一張正確的圖。
15. 圖形要逼真可辨識（非抽象色塊）；生態場景要有生物多樣性與常駐元素，對照場景落差要明顯（汙染側要有大量多種垃圾與死亡生物）。
16. 每個概念／構造都配一張會動的專屬 SVG；場景中的關鍵生物／物件本身可點選互動（支援滑鼠與鍵盤），不只靠外部按鈕。
17. 對 SVG 子元素做 scale/rotate 動畫時設定 `transform-box: fill-box`；所有動畫納入 `prefers-reduced-motion` 關閉清單。
18. 生活應用每一則都要有自己專屬、會動、帶箭頭／標籤的 SVG（演出該則對應原理），不可只放 emoji 或靜態圖；SVG 以 `anim` 鍵與 `applyAnim.js` 模組和內容分離，並在瀏覽器確認動畫生效。
