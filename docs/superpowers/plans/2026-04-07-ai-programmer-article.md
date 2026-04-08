# AI 程序员淘汰主题公众号文章 - 实施计划

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 基于"AI 只会淘汰不用 AI 的程序员"主题，创作一篇 1000-1500 字的公众号短文，使用 baoyu-skills 生成封面图和文中插图

**Architecture:** wxwrite 主流程完成写作，配图环节替换为 baoyu-cover-image + baoyu-article-illustrator

**Tech Stack:** wxwrite skills, baoyu-skills, Claude Code

---

## Task 1: 选题阶段

**Files:**
- Use: `.claude/skills/wxwrite-topic/SKILL.md`
- Output: `output/[文章ID]/` 目录创建

- [ ] **Step 1: 调用 wxwrite-topic 生成选题**

Run:
```
/wxwrite "基于'AI 只会淘汰不用 AI 的程序员'写一篇公众号文章"
```
或直接:
```
/wxwrite-topic "AI 只会淘汰不用 AI 的程序员"
```

Expected: 3-5 个差异化选题方案，包含标题、角度、切入点

- [ ] **Step 2: 选择一个选题**

Review the options and select one. Confirm:
- 符合"紧迫感+焦虑营销"基调
- 适合全年龄段程序员
- 标题吸引人

- [ ] **Step 3: 记录文章 ID**

Note the article ID (格式: `2026-04-07-xxxxx`) for future reference.

---

## Task 2: 资料收集阶段

**Files:**
- Use: `.claude/skills/wxwrite-research/SKILL.md`
- Input: 选定的标题
- Output: `output/[文章ID]/` 下的素材文件

- [ ] **Step 1: 调用 wxwrite-research**

Run:
```
/wxwrite-research "[选定的标题]"
```

Expected:
- 相关热点和趋势
- 案例和数据
- 技术要点（AI IDE、Cursor、Trae 等）
- 竞品观点

- [ ] **Step 2: 确认资料完整度**

Verify:
- 包含紧迫感相关素材
- 有具体工具推荐
- 适合 1000-1500 字篇幅

---

## Task 3: 初稿写作阶段

**Files:**
- Use: `.claude/skills/wxwrite-draft/SKILL.md`
- Input: 资料 + 标题
- Output: `output/[文章ID]/最终文章.md`

- [ ] **Step 1: 调用 wxwrite-draft**

Run:
```
/wxwrite-draft "[选定的标题]"
```

Expected:
- 1000-1500 字
- 紧迫感+焦虑营销基调
- 结构完整（开头、主体、结尾）
- 有具体工具推荐
- 适合全年龄段

- [ ] **Step 2: 确认初稿质量**

Check:
- 字数在 1000-1500 范围内
- 基调正确（紧迫感）
- 有明确的"不用 AI 就会被淘汰"的核心观点
- 包含具体工具使用建议

---

## Task 4: 润色优化阶段

**Files:**
- Use: `.claude/skills/wxwrite-refine/SKILL.md`
- Input: 初稿
- Output: 润色后的文章

- [ ] **Step 1: 调用 wxwrite-refine**

Run:
```
/wxwrite-refine "[粘贴初稿内容]"
```

Expected: 3 种润色方案（轻度/中度/深度）

- [ ] **Step 2: 选择润色方案**

Select one option (推荐中度润色)

- [ ] **Step 3: 确认润色后的文章**

Verify:
- 保持紧迫感基调
- 语言更流畅
- 金句突出
- 字数仍在范围内

---

## Task 5: 排版优化阶段

**Files:**
- Use: `.claude/skills/wxwrite-format/SKILL.md`
- Input: 润色后的文章
- Output: 手机友好排版的文章

- [ ] **Step 1: 调用 wxwrite-format**

Run:
```
/wxwrite-format "[粘贴润色后的文章]"
```

Expected:
- 短段落（2-3 行）
- 小标题样式统一
- 重点内容强调
- Markdown 格式正确

- [ ] **Step 2: 保存排版后的文章**

Save to `output/[文章ID]/最终文章.md` (overwrite or keep both versions)

---

## Task 6: 封面图生成（baoyu-cover-image）

**Files:**
- Use: `.claude/skills/baoyu-cover-image/SKILL.md`
- Input: 排版后的完整文章
- Output: `output/[文章ID]/images/01_封面.png`

- [ ] **Step 1: 调用 baoyu-cover-image**

Run:
```
/skill baoyu-cover-image "[粘贴排版后的文章]"
```

Expected:
- AI 自主推荐风格组合（类型×调色板×渲染×文字×情绪）
- 1 张公众号封面图
- 风格匹配"紧迫感"基调

- [ ] **Step 2: 确认封面图**

Verify:
- 视觉上有紧迫感（颜色、构图）
- 标题清晰可读
- 符合公众号封面尺寸

- [ ] **Step 3: 保存封面图**

Save to `output/[文章ID]/images/01_封面.png`

---

## Task 7: 文中插图生成（baoyu-article-illustrator）

**Files:**
- Use: `.claude/skills/baoyu-article-illustrator/SKILL.md`
- Input: 文章 + 已生成的封面图
- Output: `output/[文章ID]/images/02_xx.png`, `03_xx.png`, etc.

- [ ] **Step 1: 调用 baoyu-article-illustrator**

Run:
```
/skill baoyu-article-illustrator "[粘贴文章内容]"
```

Parameters:
- `--preset`: 让 AI 自动推荐
- `--density`: `balanced` (3-5 张) 或 `per-section`
- `--style`: AI 自主选择，与封面风格一致

Expected:
- 插图位置分析
- 3-5 张文中插图
- 自动插入 Markdown 图片引用

- [ ] **Step 2: 确认插图质量**

Verify:
- 3-5 张图，数量合适
- 位置合理（章节后、重点内容旁）
- 风格与封面一致
- 内容与段落相关

- [ ] **Step 3: 保存插图**

Save all images to `output/[文章ID]/images/`

---

## Task 8: 整合带图文章

**Files:**
- Input: 最终文章.md + 封面图 + 文中插图
- Output: `output/[文章ID]/最终文章_带图.md`

- [ ] **Step 1: 插入封面图**

Add at beginning:
```markdown
![封面](images/01_封面.png)
```

- [ ] **Step 2: 插入文中插图**

Add images at appropriate positions in the article.

- [ ] **Step 3: 保存带图文章**

Save as `output/[文章ID]/最终文章_带图.md`

---

## Task 9: 发布准备阶段

**Files:**
- Use: `.claude/skills/wxwrite-publish/SKILL.md`
- Input: 带图文章
- Output: `output/[文章ID]/发布信息.md`

- [ ] **Step 1: 调用 wxwrite-publish**

Run:
```
/wxwrite-publish "output/[文章ID]"
```

Expected:
- 标题选项（3-5 个）
- 摘要（120 字内）
- 标签
- 互动内容（开头/结尾引导）

- [ ] **Step 2: 确认发布物料**

Verify:
- 标题 <= 64 字
- 摘要 <= 120 字
- 标签相关
- 互动内容有紧迫感

- [ ] **Step 3: 保存发布信息**

Save to `output/[文章ID]/发布信息.md`

---

## Task 10: 最终验证

**Files:**
- Check: `output/[文章ID]/` 完整目录

- [ ] **Step 1: 验证所有产出**

Checklist:
- [ ] `最终文章.md` 存在，1000-1500 字
- [ ] `最终文章_带图.md` 存在
- [ ] `创作总结.md` 存在
- [ ] `发布信息.md` 存在
- [ ] `images/` 目录存在
- [ ] `images/01_封面.png` 存在
- [ ] 文中插图 3-5 张存在

- [ ] **Step 2: 验证 baoyu 技能使用**

Confirm:
- baoyu-cover-image was called successfully
- baoyu-article-illustrator was called successfully

- [ ] **Step 3: 验证可发布状态**

Confirm:
- 文章完整
- 配图齐全
- 发布物料准备好
- 标题和摘要符合微信限制

---

## 回退方案（如果 baoyu 技能失败）

### 回退任务 6a: 封面图生成（回退方案）

**If baoyu-cover-image fails:**

- [ ] **Step 1: 调用 wxwrite-image 替代**

Run:
```
/wxwrite-image "[粘贴文章内容]"
```

- [ ] **Step 2: 生成封面图用 Python 脚本**

Run:
```bash
python3 generate_and_replace_images.py
```

---

### 回退任务 7a: 文中插图生成（回退方案）

**If baoyu-article-illustrator fails:**

- [ ] **Step 1: 使用 wxwrite-image + Python 脚本**

Run:
```bash
python3 generate_and_replace_images.py
```
