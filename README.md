# 中醫師承筆記助手｜TCM Study Notes

[简体中文](README.zh-CN.md) · [開啟內科設定與 CSV 示範](tcm-study-notes/assets/index.html)

**V3.4｜內科公開源碼版**

以 AI Agent 協助中醫師承學習者規劃篇幅可控、來源可追溯的學習筆記，並將確認後的單章筆記轉為 Anki 記憶卡。繁體中文為作者維護版，簡體中文為 AI 轉換版。

## 功能

- 80 個候選病證／學習主題：20 必選、60 可選候選中取20，合計40。
- 概述、病機、證方對應為必選；另選證候與舌脈、診斷要點、相似病鑑別、辨證要點／治法、轉歸與調護、經典原文與出處。
- 可先閱讀一章範例，再確認；設定頁下載待辦 JSON，須另由 Agent 依有權使用的教材整理，不會自動生成40篇。
- 可由 Agent 將已確認、有可核來源的任一目錄病種與章節匯出一張 Anki CSV；繁簡共用穩定 ID。

## 安裝 Skill（常見 Agent）

先[下載本倉庫 ZIP](https://github.com/bengdex/tcm-study-notes/archive/refs/heads/main.zip)並解壓，取出內層 `tcm-study-notes/` 技能資料夾（其中直接含有 `SKILL.md`、`assets/`、`references/`、`scripts/`、`tests/`）。不要把整個倉庫當成單一 Skill 上傳，也不要只複製 SKILL.md。先閱讀技能和腳本，同名技能先備份，不覆蓋。

| Agent | 安裝方式 | 如何使用 |
| --- | --- | --- |
| Codex（CLI／桌面版） | 將完整技能資料夾複製到專案的 `.agents/skills/` 或個人的 `~/.agents/skills/`；本版先前亦於 `$CODEX_HOME/skills/`（通常 `~/.codex/skills/`）驗過技能辨識。重新開啟會話確認可選。 | `$tcm-study-notes` |
| Claude Code | 複製到 `~/.claude/skills/tcm-study-notes/` 或專案內 `.claude/skills/tcm-study-notes/`，保留資料夾結構。 | `/tcm-study-notes` |
| Claude（網頁／Cowork） | 啟用程式執行與檔案建立功能（如方案支援），將完整技能資料夾壓成 ZIP（ZIP 內第一層為 `tcm-study-notes/`），從技能管理頁新增並上傳。 | 啟用後指名使用 |
| 豆包工作（電腦版） | 將技能資料夾內的所有檔案與子目錄壓成 ZIP，使 `SKILL.md` 位於壓縮包根目錄；在「插件 · 技能 → 添加 → 上传技能」選擇此 ZIP，管理頁確認已匯入。 | 新任務選擇技能或指名使用 |
| WorkBuddy（電腦版） | 將技能包 ZIP 準備好，進入「专家·技能·连接器 → 技能 → 添加技能 → 上传技能」，選取本地包，再確認已安裝且啟用；若匯入器要求根目錄形式，依提示使用上述任一 ZIP 結構。 | 新任務選擇技能或指名使用 |

官方操作參考：[Codex](https://developers.openai.com/codex/skills) · [Claude Code](https://code.claude.com/docs/en/skills) · [Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude) · [豆包工作](https://docs.volcengine.com/docs/veknow-private/knowledge-compilation-skill-guide?lang=zh) · [WorkBuddy](https://wb.tencentbuddy.com/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market)。

**相容性說明：** Codex 先前已通過原生隔離技能辨識測試，其他平台為依官方安裝流程提供的操作指引，本 Skill 尚未逐一完成實機匯入與呼叫驗收；選單名稱、帳號與工作區權限可能有差異。若不支援技能匯入，可在有檔案存取能力的工作模式提供完整技能資料夾，明確要求依 SKILL.md 執行。CSV 匯出需要可執行 Python 3 並可寫入輸出檔案的環境。不必公開上架技能，也不要為了載入技能額外提供憑證。

## 先試一病、一章、一張卡

1. 完成上方任一平台安裝，或提供完整技能資料夾供 Agent 讀取。
2. 提供有權處理的教材節錄、版本與頁碼；先請 Agent 展示一章並核對來源。
3. 確認後僅匯出一張 CSV，先在獨立 Anki 牌組試匯，不動原進度。

非 Codex 平台可將以下提示詞中的 `$tcm-study-notes` 改成「中醫師承筆記助手（tcm-study-notes）」，或先在介面選取技能。

**提示詞 A：先預覽**
```text
使用 $tcm-study-notes。依我提供的教材，先整理咳嗽「概述」一章，繁體中文，以2至4個重點呈現。請核對內容及來源，列出教材版本、章節／頁碼或可核公開來源；不能核實處標為待核。只展示筆記，不批量、不匯出、不給個人診療建議。
```

**提示詞 B：確認後匯出**
```text
我已確認上一則已核來源的咳嗽概述。使用 $tcm-study-notes，將此一章匯出一張繁體 Anki CSV；保留來源、正反面、穩定 ID 與標籤。若內容或來源待核，停止並指出，不自行補猜。不批量或匯入既有牌組。
```

## 離線示範及技術入口

雙擊 [設定頁](tcm-study-notes/assets/index.html) 即可在本地瀏覽器操作。頁面只保留一條咳嗽分類的自撰摘要（[北京中醫藥大學公開教學大綱](https://jxjyxb.bucm.edu.cn/ibucm/zhengwen/update/1_14a.htm)，肺系病證／咳嗽），其餘章節待核，不生成或匯出。這不是40病資料庫，也不是指定紙本教材。

Python 3 標準庫，CLI 不需 GPU 或付費 API；使用 AI Agent 仍依平台服務條件。

```sh
python tcm-study-notes/scripts/export_note.py reviewed-note.json --out chapter.csv
```

資料格式：[單章匯出](tcm-study-notes/references/single-note-export.md)。

Anki 匯入時建立獨立試用牌組及筆記類型 TCM Study Notes，依次設定 ID、Question、Answer（ID 第一欄），正面 `{{Question}}`、背面 `{{FrontSide}}<hr id=answer>{{Answer}}`。CSV 選 UTF-8、逗號分隔、HTML、4欄 Tags，先預覽1張再匯入；繁簡共用 ID，如需並存請分開筆記類型。[Anki 官方說明](https://docs.ankiweb.net/importing/text-files.html)

## 範圍及隱私

僅作師承學習，非臨床診療工具、不生成虛構病歷或老師評語。此公開源碼版不包含舊醫學範例 CSV、私人資料、教材掃描或題庫。不能核對來源的主張一律待核、不匯出。請勿上傳真實病歷、私人課本、憑證或其他個資；本地 HTML 與腳本不會自行上傳，惟使用雲端 Agent 時須確認資料可由其服務處理。

[試用回饋](試用回饋.md)可自願填寫；不自動上報。公開源碼並不等於使用或再發布授權，**目前未指定 LICENSE**。第三方內容仍受各自權利規範。

驗收範圍見 [VALIDATION.md](VALIDATION.md)。
