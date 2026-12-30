# 中医师承笔记助手｜TCM Study Notes

[繁體中文](README.md) · [打开内科设置与 CSV 演示](tcm-study-notes/assets/index.html)

**V3.4｜内科公开源码版**

以 AI Agent 辅助中医师承学习者规划篇幅可控、来源可追溯的学习笔记，将确认后的单章笔记转为 Anki 记忆卡。繁体中文为作者维护版，简体中文为 AI 转换版。

## 功能
- 80 个候选病证／学习主题：20 必选、60 个自选候选中取20，合计40。
- 概述、病机、证方对应必选；另有证候与舌脉、诊断要点、相似病鉴别、辨证要点／治法、转归与调护、经典原文与出处六个可选章节。
- 先预览、再确认；设置页下载待办 JSON，不会直接生成40篇笔记。
- Agent 可以把已确认且来源可核实的单章笔记导出一张 Anki CSV，繁简共用稳定 ID。

## 先试一病、一章、一张卡
1. 下载／解压本仓库，将完整 `tcm-study-notes` 文件夹提供给 Codex。
2. 如需安装，复制至 `$CODEX_HOME/skills/`（通常为 `~/.codex/skills/`）。同名技能先备份、不覆盖；重新打开会话确认技能可选。
3. 提供允许本次处理的教材节录及版本、页码。先看一章，核实后确认，再导出一张 CSV。
4. 首次使用独立 Anki 牌组试导入，不动原学习进度。其他 Agent 尚未逐一实测。

**提示词 A：先预览**
```text
使用 $tcm-study-notes。依我提供的教材，先整理咳嗽“概述”一章，简体中文，以2至4个重点呈现。核实内容和来源，列出教材版本、章节／页码或可核实的公开来源；无法核实处标为待核。仅展示笔记，不批量、不导出、不提供个人诊疗建议。
```

**提示词 B：确认后导出**
```text
我已确认上一则已核来源的咳嗽概述。使用 $tcm-study-notes，将此一章导出一张简体 Anki CSV；保留来源、正反面、稳定 ID 和标签。如果内容或来源待核，请停止并指出，不自行猜测。不批量或导入已有牌组。
```

## 离线演示及技术入口
打开[设置页](tcm-study-notes/assets/index.html)，不需要登录。公开版只保留一条咳嗽分类的自撰摘要（[北京中医药大学公开教学大纲](https://jxjyxb.bucm.edu.cn/ibucm/zhengwen/update/1_14a.htm)，肺系病证／咳嗽），其他章节待核，不可导出。不是40病数据库，不等于核对过指定纸本教材。

Python 3 标准库，不需要 GPU 或付费 API；使用 Agent 仍取决于平台服务条件。
```sh
python tcm-study-notes/scripts/export_note.py reviewed-note.json --out chapter.csv
```
格式见[单章导出](tcm-study-notes/references/single-note-export.md)。

Anki 新建独立牌组及笔记类型 TCM Study Notes，依次设置 ID、Question、Answer（ID 第一栏）；正面 `{{Question}}`，背面 `{{FrontSide}}<hr id=answer>{{Answer}}`。CSV 选择 UTF-8、逗号分隔、HTML、第4栏 Tags，预览仅一张再导入。繁简共用 ID；若需并存应采用不同笔记类型。[Anki 官方说明](https://docs.ankiweb.net/importing/text-files.html)

## 范围与隐私
仅供学习，不用于临床诊疗，不生成虚构病历或老师评语。不得上传真实病历、私人教材或凭证。本地页面和脚本不会自行上传；云端 Agent 的数据处理须另外确认。不得把公开可读视为转载授权。

[试用反馈](试用回饋.md)自愿填写、不自动上报。本版公开源码，**暂未指定 LICENSE**；第三方权利仍需遵守。验收以 [VALIDATION.md](VALIDATION.md) 为准。
