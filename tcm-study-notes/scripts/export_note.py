"""Export exactly one reviewed internal-medicine chapter to Anki CSV."""
import argparse
import csv
import hashlib
import html
import json
import pathlib
import sys

CAT = pathlib.Path(__file__).resolve().parents[1] / "references/catalog.json"
KEYS = dict(zip(
    ("概述", "病機", "證方對應", "證候與舌脈", "診斷要點", "相似病鑑別", "辨證要點／治法", "轉歸與調護", "經典原文與出處"),
    ("overview", "pathogenesis", "patterns", "signs", "diagnosis", "differential", "principles", "care", "classics")
))
HEADER = ("#separator:Comma", "#html:true", "#columns:ID,Question,Answer,Tags",
          "#tags column:4", "#notetype:TCM Study Notes")

def nonempty(value, label):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{label} 不可空白")
    return value.strip()

def disease_key(name):
    # Preserve the existing V3.1 咳嗽 ID; canonical names never depend on display language.
    return "cough" if name == "咳嗽" else "d-" + hashlib.sha256(name.encode("utf-8")).hexdigest()[:24]

def esc(value):
    return html.escape(value, quote=True).replace("\r\n", "\n").replace("\r", "\n").replace("\n", "<br>")

def row(note):
    c = json.loads(CAT.read_text(encoding="utf-8"))
    if not isinstance(note, dict) or note.get("schema") != "tcm-study-note-v1":
        raise ValueError("筆記格式不合法")
    if note.get("review_status") != "confirmed":
        raise ValueError("筆記尚未確認")
    d, s = note.get("disease"), note.get("section")
    if not isinstance(d, str) or d not in c["core"] + c["elective"] or not isinstance(s, str) or s not in KEYS:
        raise ValueError("請使用內科目錄中的繁體標準病名及章節")
    if note.get("language") not in ("zh-Hant", "zh-Hans"):
        raise ValueError("語言不合法")
    question = nonempty(note.get("question"), "問題")
    body = nonempty(note.get("answer"), "答案")
    sources = note.get("sources")
    if not isinstance(sources, list) or not sources:
        raise ValueError("缺可核對來源")
    lines = []
    for source in sources:
        if not isinstance(source, dict) or source.get("status") != "verified":
            raise ValueError("來源未核，不能匯出")
        lines.append(nonempty(source.get("title"), "來源名稱") + "｜" +
                     nonempty(source.get("locator"), "來源定位"))
    # Pending content cannot be turned into a learning card. Optional notes can say
    # a specified paper edition wasn't provided; they are not unverified study claims.
    if note.get("content_status") != "verified":
        raise ValueError("內容待核，不能匯出")
    caution = "教材學習用，非個人診療。" if note["language"] == "zh-Hant" else "教材学习用，非个人诊疗。"
    note_text = note.get("scope_note", "")
    if not isinstance(note_text, str):
        raise ValueError("範圍附註格式不合法")
    label = "出處：" if note["language"] == "zh-Hant" else "出处："
    answer = body + "\n\n" + label + "\n" + "\n".join(lines) + "\n\n" + caution
    if note_text.strip():
        answer += "\n" + note_text.strip()
    dk, sk = disease_key(d), KEYS[s]
    return (f"tcm-internal-{dk}-{sk}", esc(question), esc(answer),
            f"TCM_Internal::{dk} TCM_Section::{sk} TCM_Education")

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("note", type=pathlib.Path)
    p.add_argument("--out", type=pathlib.Path, required=True)
    a = p.parse_args()
    try:
        r = row(json.loads(a.note.read_text(encoding="utf-8-sig")))
        if a.out.suffix.lower() != ".csv":
            raise ValueError("輸出須為 CSV")
        with a.out.open("x", encoding="utf-8", newline="") as f:
            f.write("\r\n".join(HEADER) + "\r\n")
            csv.writer(f, quoting=csv.QUOTE_ALL).writerow(r)
    except (OSError, ValueError, TypeError) as e:
        print(str(e), file=sys.stderr)
        return 1
    print("1 card exported; not imported into Anki.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
