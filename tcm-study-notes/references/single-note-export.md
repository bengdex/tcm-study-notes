# V3.2 單章筆記匯出（Skill 主流程）

公開版網頁離線示例僅保留概述分類摘要；CLI 讓 Agent 對實際完成、已核來源且經使用者確認的任意目錄病種／章節匯出一張卡。無需 API、GPU 或重寫 HTML。先出一張，使用者滿意才逐章擴展。

1. 使用者選定病種與章節，先依指定教材整理文字、清楚列來源及待核事項，將筆記顯示給使用者確認。
2. 確認後，Agent 將該章整理成以下 JSON，保留 canonical 繁體病名、章節；question/answer 可用繁體或簡體。**JSON 是資料不是授權，也不能代替來源核對**。不得自行將使用者未確認或無法查核內容標為 confirmed/verified。
3. 執行 `python scripts/export_note.py reviewed-note.json --out chapter.csv`。
4. 提供 CSV 與實際來源；匯入設定參考 workflow.md。拒絕覆蓋既有 CSV；試用時新建獨立牌組。匯出不是匯入成功。

資料格式（下方是欄位結構而非已核學習素材）：

```json
{
  "schema": "tcm-study-note-v1",
  "disease": "咳嗽",
  "section": "概述",
  "language": "zh-Hant",
  "review_status": "pending",
  "content_status": "needs_review",
  "question": "咳嗽｜概述：主要表現及教材複習重點？",
  "answer": "",
  "sources": [{"title": "", "locator": "", "status": "needs_review"}],
  "scope_note": ""
}
```

- 每次僅一章及一張卡。若來源及內容有待核主張，不能匯出；紙本版次未提供而已核其他課程來源時，可在 scope_note 明確說明範圍，不得聲稱核過指定紙本。
- 病名／章節以 catalog.json 標準名稱為準。ID 語言無關；咳嗽維持 V3.1 原 ID，其他病名以 canonical 名稱的 SHA-256 前24位建立穩定 ID。繁簡版會使用相同 ID。
- 純文字內容按 HTML 安全跳脫；標籤及欄位與 V3.1 相容。不存在或空白、未確認、未核來源的章節不輸出。
