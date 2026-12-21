# PPT Master 速查（首选模型）

> 仓库：https://github.com/hugohe3/ppt-master （85,824 star，MIT，2026-12-20 活跃）
> 数据来自 GitHub REST API，快照见 `../data/repos-snapshot.json`。

## 一、安装

三种方式任选其一：

```bash
# 方式 1：Git clone
git clone https://github.com/hugohe3/ppt-master.git

# 方式 2：下载 ZIP
# 打开 https://github.com/hugohe3/ppt-master → Code → Download ZIP

# 方式 3：技能市场
# 在 WorkBuddy 技能市场搜索 ppt-master / qh-ppt-master-zh 安装
```

本机已安装中文适配技能 `qh-ppt-master-zh`（位于 `~/.workbuddy/skills/`），可直接调用。

## 二、调用话术

在 WorkBuddy 中直接说需求即可，模型会自动走「导入素材 → 设计规格 → 逐页生成 → 质量检查 → 导出 PPTX」流程。

### 课程课件

```
用 PPT Master 做一份《食用菌栽培学》课程课件，共 20 页，
面向本科农学专业学生，要求重点突出、图文并茂，
导出可编辑的 PPTX。
```

### 教学比赛 / 说课

```
用 PPT Master 把这份教学创新报告改成比赛汇报 PPT，
主线：真实问题 → 创新举措 → 教学成效，
视觉风格要适合评审现场，导出可编辑 PPTX。
```

### 学位点 / 项目申报汇报

```
用 PPT Master 做一份学位授权点申报汇报 PPT，
结构：需求背景 → 建设基础 → 成效与特色 → 未来规划，
数据用表格和图表呈现，导出可编辑 PPTX。
```

## 三、注意事项

- 图表、表格需原生可编辑时，导出环节加参数 `--native-charts-and-tables`。
- 视觉重构路线会重新设计版式，但不会新增事实或编造数据；所有数字来自原始素材。
- 需要演讲备注时不要用 `--no-notes`；不需要时用该参数可精简文件。
- 字体建议：标题宋体（SimSun），正文微软雅黑（Microsoft YaHei），避免评审机缺字体。
- 画布默认 16:9（1280 × 720），与主流比赛投影一致。

## 四、相关模型

- `helloo1568/slidemuse`：明确面向教学培训、竞赛答辩，star 335，MIT。
- `zLanqing/codex-claude-academic-skills`、`icip-cas/PPTAgent`：学术汇报场景。
- `ningzimu/image-to-editable-ppt-skill`：图片转可编辑 PPT。

完整清单见 `../README.md`。
