# 高评价 PPT 生成模型 / Skill 归档

> 用途：课程课件、教学比赛、答辩汇报 PPT 的高评价开源方案清单，便于日后直接检索。
> 数据来源：GitHub REST API（`api.github.com/repos/{owner}/{repo}`），逐仓库实时抓取。
> 快照时间：2026-12-21T09:00:39。原始 JSON 见 [`data/repos-snapshot.json`](data/repos-snapshot.json)，可复核 star / fork / 许可证 / 更新时间。

## 结论先行

**首选 `hugohe3/ppt-master`**：star 最高（85,824）、MIT 许可、近期活跃（2026-12-20 推送），可生成可编辑 PPTX，适配课程课件与教学比赛。本机已安装其中文适配技能 `qh-ppt-master-zh`。

## 总榜（按 star 降序）

| # | 仓库 | 类别 | Star | Fork | 许可 | 最近推送 | 语言 |
|---|------|------|-----:|-----:|------|----------|------|
| 1 | [hugohe3/ppt-master](https://github.com/hugohe3/ppt-master) | Skill·首选 | 85,824 | 6,609 | MIT | 2026-12-20 | Python |
| 2 | [docling-project/docling](https://github.com/docling-project/docling) | 工具 | 72,226 | 5,670 | MIT | 2026-12-20 | Python |
| 3 | [zarazhangrui/frontend-slides](https://github.com/zarazhangrui/frontend-slides) | 模板 | 34,830 | 2,626 | MIT | 2026-06-23 | JavaScript |
| 4 | [iOfficeAI/OfficeCLI](https://github.com/iOfficeAI/OfficeCLI) | 工具 | 34,181 | 2,355 | Apache-2.0 | 2026-12-14 | C# |
| 5 | [op7418/guizang-ppt-skill](https://github.com/op7418/guizang-ppt-skill) | Skill | 31,557 | 2,150 | AGPL-3.0 | 2026-10-30 | HTML |
| 6 | [Anionex/banana-slides](https://github.com/Anionex/banana-slides) | Skill | 16,241 | 1,805 | AGPL-3.0 | 2026-12-20 | Python |
| 7 | [genspark-ai/genoffice](https://github.com/genspark-ai/genoffice) | 工具 | 15,517 | 2,059 | Apache-2.0 | 2026-12-18 | TypeScript |
| 8 | [tw93/Kami](https://github.com/tw93/Kami) | 工具 | 12,871 | 597 | MIT | 2026-12-05 | HTML |
| 9 | [presenton/presenton](https://github.com/presenton/presenton) | 工具 | 12,383 | 1,871 | Apache-2.0 | 2026-12-17 | TypeScript |
| 10 | [chuspeeism/dashi-ppt-skill](https://github.com/chuspeeism/dashi-ppt-skill) | Skill | 11,975 | 979 | AGPL-3.0 | 2026-11-06 | JavaScript |
| 11 | [pipipi-pikachu/PPTist](https://github.com/pipipi-pikachu/PPTist) | 工具 | 9,553 | 1,780 | AGPL-3.0 | 2026-12-20 | Vue |
| 12 | [lewislulu/html-ppt-skill](https://github.com/lewislulu/html-ppt-skill) | Skill | 9,485 | 788 | MIT | 2026-09-14 | HTML |
| 13 | [ningzimu/codex-ppt-skill](https://github.com/ningzimu/codex-ppt-skill) | Skill | 8,620 | 420 | MIT | 2026-11-16 | Python |
| 14 | [zLanqing/codex-claude-academic-skills](https://github.com/zLanqing/codex-claude-academic-skills) | Skill·学术 | 6,827 | 341 | MIT | 2026-05-14 | Python |
| 15 | [webslides/WebSlides](https://github.com/webslides/WebSlides) | 模板 | 6,327 | 583 | MIT | 2022-12-10 | JavaScript |
| 16 | [icip-cas/PPTAgent](https://github.com/icip-cas/PPTAgent) | Skill | 5,333 | 632 | MIT | 2026-12-20 | Python |
| 17 | [GordenSun/GordenPPTSkill](https://github.com/GordenSun/GordenPPTSkill) | Skill | 4,635 | 447 | NOASSERTION | 2026-06-22 | Python |
| 18 | [ningzimu/image-to-editable-ppt-skill](https://github.com/ningzimu/image-to-editable-ppt-skill) | Skill | 3,753 | 200 | MIT | 2026-12-12 | Python |
| 19 | [sligter/LandPPT](https://github.com/sligter/LandPPT) | Skill | 3,673 | 494 | NOASSERTION | 2026-12-18 | Python |
| 20 | [op7418/NanoBanana-PPT-Skills](https://github.com/op7418/NanoBanana-PPT-Skills) | Skill | 3,456 | 356 | — | 2026-01-19 | Python |
| 21 | [helloo1568/slidemuse](https://github.com/helloo1568/slidemuse) | Skill·教学 | 335 | 35 | MIT | 2026-12-17 | Python |

## 场景选型

| 需求 | 推荐 | 理由 |
|------|------|------|
| 课程课件 / 教学比赛 / 说课 | hugohe3/ppt-master | star 最高、MIT、可编辑 PPTX、中文适配完善 |
| 教学培训 / 竞赛答辩 | helloo1568/slidemuse | 明确面向教学培训、竞赛答辩、产品路演 |
| 学术汇报 / 论文配图转 PPT | zLanqing/codex-claude-academic-skills、icip-cas/PPTAgent | 学术场景导向、Agent 自动生成 |
| 图片转可编辑 PPT | ningzimu/image-to-editable-ppt-skill | 专攻图片→可编辑幻灯片 |
| 模板快速套用 | pipipi-pikachu/PPTist、webslides/WebSlides | 模板体系成熟、上手快 |
| 通用文档转 PPT | docling-project/docling、iOfficeAI/OfficeCLI、genspark-ai/genoffice | 文档解析与 Office 自动化能力强 |
| 网页式演示 | zarazhangrui/frontend-slides、lewislulu/html-ppt-skill | HTML 幻灯片，视觉表现力强 |

## 许可提示

- MIT / Apache-2.0：可商用，保留声明即可。
- AGPL-3.0（如 op7418/guizang-ppt-skill、Anionex/banana-slides、chuspeeism/dashi-ppt-skill、pipipi-pikachu/PPTist）：网络服务场景需注意开源义务。
- NOASSERTION / 未标注（如 GordenSun/GordenPPTSkill、sligter/LandPPT、op7418/NanoBanana-PPT-Skills）：商用前须核对仓库 LICENSE 文件。

## 目录结构

```
README.md                       本索引
docs/ppt-master-quickstart.md   首选模型速查与提示词
data/repos-snapshot.json        仓库原始快照（可复核）
scripts/refresh_snapshot.py     刷新 star / 更新时间
```

## 数据刷新

```bash
python scripts/refresh_snapshot.py
```

脚本读取 `data/repos-snapshot.json` 中的仓库列表，通过 GitHub REST API 重新拉取元数据，按 star 降序保存；失败项保留旧值，避免网络抖动清空快照。匿名访问限额 60 次/小时，建议设置 `GITHUB_TOKEN` 环境变量后运行（5000 次/小时）。
