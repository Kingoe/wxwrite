---
name: AI 程序员淘汰主题公众号文章设计
description: 基于"AI 只会淘汰不用 AI 的程序员"主题，使用 wxwrite 主流程 + baoyu 配图技能创作公众号文章
date: 2026-04-07
---

# AI 程序员淘汰主题公众号文章 - 设计文档

## 概述

基于掘金文章《AI 只会淘汰不用 AI 的程序员🥚》主题，使用 wxwrite 主流程完成写作，在配图环节使用新安装的 baoyu-skills（baoyu-cover-image 和 baoyu-article-illustrator）。

## 需求背景

- **原文来源**：https://juejin.cn/post/7585022810181222463
- **原文作者**：Karl_wei（掘金签约作者，CVTE）
- **原文发布时间**：2025-12-19

## 用户需求确认

| 需求项 | 选择 |
|--------|------|
| 目标读者 | 全年龄段程序员 |
| 核心基调 | 紧迫感+焦虑营销 |
| baoyu 技能使用方式 | 在配图环节用 baoyu 替代 /wxwrite-image |
| 文章长度 | 1000-1500 字短文 |
| 配图风格 | AI 自动推荐 |

## 方案选择

**选定方案：方案一（"纯 wxwrite + 配图环节替换"）**

### 理由
- 流程完整，改动最小
- wxwrite 负责写作，baoyu 专门负责配图，各司其职
- 快速验证 baoyu 配图效果

## 完整执行流程

| 阶段 | 使用技能/工具 | 输入 | 输出 |
|------|--------------|------|------|
| 1. 选题 | `/wxwrite-topic` | 原文主题："AI 只会淘汰不用 AI 的程序员" | 3-5 个选题方案 |
| 2. 资料收集 | `/wxwrite-research` | 选定的标题 | 素材、热点、案例 |
| 3. 初稿写作 | `/wxwrite-draft` | 资料 + 标题 | 1000-1500 字短文 |
| 4. 润色优化 | `/wxwrite-refine` | 初稿 | 润色后的文章 |
| 5. 排版优化 | `/wxwrite-format` | 润色文 | 手机友好排版 |
| 6. **封面生成** | **`baoyu-cover-image`** | 排版后的文章 | 公众号封面图 |
| 7. **文中配图** | **`baoyu-article-illustrator`** | 文章 + 封面 | 文中插图 |
| 8. 发布准备 | `/wxwrite-publish` | 带图文章 | 标题/摘要/标签 |

## 配图环节详细设计

### 6. 封面生成（baoyu-cover-image）

**输入**：排版后的完整文章

**调用方式**：
```
/skill baoyu-cover-image "粘贴文章内容"
```

**预期输出**：
- 54 种组合中的推荐方案（类型×调色板×渲染×文字×情绪）
- 生成的封面图（保存到 `output/[文章ID]/images/01_封面.png`）

### 7. 文中配图（baoyu-article-illustrator）

**输入**：文章 + 已生成的封面图

**调用方式**：
```
/skill baoyu-article-illustrator "粘贴文章内容"
```

**关键参数**：
- `--preset`：让 AI 根据文章自动推荐
- `--density`：`per-section`（推荐，每节一张图）或 `balanced`（3-5 张）
- `--style`：AI 自主选择，与封面风格保持一致

**预期输出**：
- 插图位置分析
- 3-5 张文中插图（保存到 `output/[文章ID]/images/`）
- 自动插入 Markdown 图片引用

## 输出目录结构

```
output/2026-04-07-ai-programmer/
├── 最终文章.md
├── 最终文章_带图.md      # 插入配图后的版本
├── 创作总结.md
├── 发布信息.md
└── images/
    ├── 01_封面.png
    ├── 02_xxxx.png
    ├── 03_xxxx.png
    └── ...
```

## 成功标准

| 检查项 | 验收标准 |
|--------|----------|
| 文章完成度 | 1000-1500 字，结构完整 |
| 封面图生成 | 1 张，风格与文章基调匹配（紧迫感） |
| 文中插图 | 3-5 张，位置合理，与内容相关 |
| 技能调用 | baoyu-cover-image 和 baoyu-article-illustrator 都成功运行 |
| 可发布状态 | 生成最终文章_带图.md + 发布信息.md |

## 回退方案

如果 baoyu 技能使用遇到问题，随时回退到原有方式：

| 风险 | 回退方案 |
|------|----------|
| baoyu-cover-image 失败 | 改用 `/wxwrite-image` 生成封面设计方案，再用 Python 脚本生成 |
| baoyu-article-illustrator 失败 | 改用 `/wxwrite-image` + `generate_and_replace_images.py` |
| 任何环节卡住 | 用已有输出继续，不阻塞整体流程 |

## 核心设计思想

**"技能插拔"**：wxwrite 主流程不变，只在配图环节做替换，用 baoyu 替换原有的 `/wxwrite-image`，保持流程的连贯性。
