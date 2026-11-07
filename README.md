# Animal Guardians 動物守護者

兒童桌遊 - Print & Play 版本（132 張動物卡）

## 遊戲模式

### 合作闘關
- **玩家人數**：2-3 人（1 DM + 2 小玩家）
- **遊戲時間**：15-20 分鐘
- **規則書**：[`game/rulebook.md`](game/rulebook.md)

### 動物大對決
- **玩家人數**：2 人
- **遊戲時間**：5-15 分鐘
- **規則書**：[`game/battle-rules.md`](game/battle-rules.md)
- **數位版**：[`game/digital/`](game/digital/)（離線 Web App，瀏覽器即玩）

### 動物猜猜看
- **玩家人數**：1 人
- **遊戲時間**：5-10 分鐘
- **數位版**：[`game/quiz/`](game/quiz/)（離線 Web App，瀏覽器即玩）
- **玩法**：每題給 3 個提示，從 5 個選項猜動物，132 隻全收錄
- **全制霸模式**：132 題不重複，支援存檔接續

**適合年齡**：6-12 歲

## 快速開始

### 實體版

**需要準備**
- 每位玩家 2 顆六面骰（也可共用 2 顆輪流擲）
- 5 個愛心標記（硬幣、糖果皆可）
- 列印好的動物卡

**列印說明**
1. 開啟 [`card/final_cards.html`](card/final_cards.html)（132 張動物卡）
2. 使用瀏覽器列印功能
3. 目前已實測的原型做法是 A4 全頁、黑白雷射列印
4. 可先只列印 4、8 或 16 隻動物，不需一次製作全部 132 張

**放大版 Poker 尺寸測試**

- 暫定底卡為 122×175mm 放大版 Poker；正式卡面已縮為 117×170mm，使用 A4 黑白雷射標籤紙，每張 A4 橫式排 2 張。
- 目前已有 48 張 V2 完整動物卡可列印：首批 16 張使用 [`output/pdf/animal-fight-v2-first-16-half-label-a4.pdf`](output/pdf/animal-fight-v2-first-16-half-label-a4.pdf)，第二批 32 張使用 [`output/pdf/animal-fight-v2-second-32-half-label-a4.pdf`](output/pdf/animal-fight-v2-second-32-half-label-a4.pdf)。第二批不重複首批動物。
- 無圖測試版：[`card/print-size-test-122x175.html`](card/print-size-test-122x175.html)
- 可直接列印 PDF：[`output/pdf/animal-fight-card-size-test-122x175.pdf`](output/pdf/animal-fight-card-size-test-122x175.pdf)
- 目前試印大小可接受；重新取得放大版 Poker 後量測 3–5 張實物，再複核 117×170mm 卡面與貼歪容錯。

**團隊任務 v0.9 黑白列印原型**

- v0.9 規則與證據界線：[`docs/plans/2026-08-07-team-mission-v09-2d6-design-review.md`](docs/plans/2026-08-07-team-mission-v09-2d6-design-review.md)
- 現行原型規格：[`docs/plans/2026-07-19-team-mission-props-dm-web-design.md`](docs/plans/2026-07-19-team-mission-props-dm-web-design.md)
- 8 張寶物／後援／區域卡：[`output/pdf/team-mission-status-zone-cards-quarter-label-a4.pdf`](output/pdf/team-mission-status-zone-cards-quarter-label-a4.pdf)（A4 四分標籤 2 張；三件 v0.9 Boss 寶物、兩後援、三區域）
- 4 張大型揭露卡：[`output/pdf/storm-forest-rescue-reveal-cards-half-label-a4.pdf`](output/pdf/storm-forest-rescue-reveal-cards-half-label-a4.pdf)（A4 二分標籤 2 張；只顯示孩子可見的情境與目標）
- 揭露卡排版測試紀錄：[`output/pdf/reveal-card-stacked-layout-prototype-a4.pdf`](output/pdf/reveal-card-stacked-layout-prototype-a4.pdf)（單頁單／雙動物比較稿，正式列印請使用上一項完整套件）
- 家長逐關指南：[`game/dm/`](game/dm/)（Cloudflare Pages-ready Web App；含 tutorial-in-play、隱藏裁定、v0.9 Boss 流程與實玩摘要）
- 全部使用黑白雷射印表機，以 `100%`／「實際大小」列印；揭露卡沿虛線裁切後貼到放大版 Poker。

本版由 owner 核准直接製作 prototype，略過原訂最小兒童回歸；可供實玩，不代表已完成 v0.9 兒童驗證。

**目前實玩方式**

- 採 4 強、8 強或 16 強單淘汰
- 兩位玩家各自為自己的動物擲骰，讓雙方都有參與
- 每場一戰定勝負，只在平手時重骰
- 孩子已實際遊玩並喜歡這個版本

### 數位版（對決 + 猜猜看）

**最簡單**：雙擊專案根目錄的 `start-game.command`，選擇要玩的遊戲，自動啟動 server + 開瀏覽器。

手動啟動：

```bash
cd animal-fight
uv run python -m http.server 8080
# 動物大對決 http://localhost:8080/game/digital/
# 動物猜猜看 http://localhost:8080/game/quiz/
```

詳細說明見 [`game/digital/README.md`](game/digital/README.md)

## 圖片生成

圖片分兩套，分別供列印版和數位版使用：

| 目錄 | 用途 | 風格 | 生成方式 |
|------|------|------|---------|
| `card/images/` | 列印版（final_cards.html） | per-wave prompt 風格 | `generate_from_jsonl.py` 逐張生成 |
| `card/images-realistic/` | 數位版（game/digital/） | 寫實大頭照 | `batch_generate.py` Batch API 批次生成 |

**數位版圖片生成（寫實風格）：**

```bash
uv sync
# card/.env 放 OPENAI_API_KEY 的 op:// 引用（見 card/README.md），呼叫 API 的指令以 op run 執行

cd card
uv run python batch_generate.py generate --skip-existing  # 產生 JSONL
op run --env-file=.env -- uv run python batch_generate.py submit         # 提交 batch job
op run --env-file=.env -- uv run python batch_generate.py status --wait  # 等待完成
op run --env-file=.env -- uv run python batch_generate.py download       # 下載至 images-realistic/
```

## 專案結構

```
animal-fight/
├── card/
│   ├── final_cards.html      # A4 列印版（132 張動物卡）
│   ├── animal-cards-v2-first-16-half-label.html # 首批 16 張 V2 放大版 Poker 卡面
│   ├── animal-cards-v2-second-32-half-label.html # 第二批 32 張 V2 放大版 Poker 卡面
│   ├── print-size-test-122x175.html # 放大版 Poker 卡面尺寸測試
│   ├── batch_generate.py     # Batch API 批次生成寫實圖片
│   ├── generate_from_jsonl.py # 單張即時生成（舊版）
│   ├── data/                 # 結構化動物資料（per-wave JSON）
│   ├── images/               # 列印版圖片（per-wave prompt 風格）
│   └── images-realistic/     # 數位版圖片（寫實風格，Batch API 生成）
├── game/
│   ├── rulebook.md           # 合作闘關規則書
│   ├── battle-rules.md       # 動物大對決規則
│   ├── dm/                   # 團隊任務家長逐關指南（靜態 Web App）
│   ├── digital/              # 動物大對決數位版（離線 Web App）
│   └── quiz/                 # 動物猜猜看（離線 Web App）
├── docs/
│   ├── attributes.md         # 動物屬性數值表（v2.5）
│   └── plans/                # 現行規格與仍在使用的設計文件
├── archive/
│   ├── docs/                 # 舊規則、測試、handoff 與設計迭代
│   └── v0.6/output/pdf/      # v0.6 實體測試包
└── sim/
    ├── battle_sim_v5.py      # 對戰模擬器（64 隻，新版骰 6 規則）
    ├── battle_sim_v4.py      # 對戰模擬器（48 隻，3 強循環賽）
    └── battle_sim_v3.py      # 對戰模擬器（35 隻，原規則）
```

## 動物一覽（132 張）

### 第一波（16 張）
非洲獅、非洲象、大猩猩、灣鱷、蜜獾、蘇門答臘虎、海豚、科摩多龍、獵豹、北極狐、紅袋鼠、遊隼、黑斑羚、貓頭鷹、穿山甲、加拉巴哥象龜

### 第三波（19 張）
鬣狗、美洲野牛、山豬、犛牛、麋鹿、駱駝、非洲野犬、疣豬、水鹿、長臂猿、食蟻獸、豪豬、黃鼠狼、鴨嘴獸、大耳狐、狐獴、火雞、樹懶、藍鯨

### 第四波（13 張）
大白鯊、河馬、北極熊、犀牛、花豹、灰狼、狼獾、麝牛、長頸鹿、蟒蛇、人、鵜鶘、丹頂鶴

### 第五波（20 張）
虎鯨、鴕鳥、雪豹、白頭海鵰、電鰻、雪鴞、乳牛、擬態章魚、海獺、浣熊、蠍子、皇帝企鵝、犰狳、孔雀、箭毒蛙、蘭花螳螂、家豬、猞猁、雲豹、綠鬣蜥

### 第六波（16 張）
棕熊、美洲豹、海象、野馬、斑馬、大熊貓、牧羊犬、眼鏡蛇、螳螂蝦、兀鷲、羊駝、臭鼬、鈍尾毒蜥、巨嘴鳥、河豚、獨角仙

### 第七波（14 張，Creature Cases 系列）
象海豹、紅毛猩猩、鱷龜、郊狼、啄羊鸚鵡、水豚、安地斯神鷲、小貓熊、狼蛛、負鼠、針鼴、裸鼴鼠、喙頭蜥、糞金龜

### 第八波（8 張）
黑豹、日本獼猴、袋熊、喜馬拉雅塔爾羊、橡實啄木鳥、東部灰松鼠、公雞、鼷鹿

### 第九波（22 張）
長毛象、座頭鯨、黑猩猩、森蚺、眼鏡熊、大西洋劍魚、角鵰、短尾貓、食人魚、金剛鸚鵡、渡鴉、狐蝠、海龜、變色龍、刺蝟、北極兔、蜂鳥、水母、無尾熊、行軍蟻、竹節蟲、螢火蟲

### 第十波（4 張，上野動物園特區）
侏儒河馬、指猴、㺢㹢狓、鯨頭鸛

## 授權
個人使用，非商業用途
