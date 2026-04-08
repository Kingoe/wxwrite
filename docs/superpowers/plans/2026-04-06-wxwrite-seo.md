# wxwrite SEO优化功能实现计划

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 为wxwrite公众号文章自动化系统增加完整的SEO优化功能，包括独立技能、发布准备集成、联网搜索、历史数据保存。

**Architecture:** 采用分阶段实现：先创建独立SEO技能，再集成到发布准备流程，最后添加联网搜索和历史数据功能。所有功能作为Claude Skills实现，保持与现有wxwrite技能一致的架构。

**Tech Stack:** Claude Code Skills (JavaScript templates), WebSearch tool, YAML config files, Python helper scripts (if needed)

---

## 文件结构映射

| 文件 | 操作 | 职责 |
|------|------|------|
| `.claude/skills/wxwrite-seo/SKILL.md` | Create | 独立SEO优化技能 |
| `.claude/skills/wxwrite-publish/SKILL.md` | Modify | 增加SEO检查步骤 |
| `.profile/seo_history.yaml` | Create | SEO历史数据存储 |
| `docs/superpowers/plans/2026-04-06-wxwrite-seo.md` | Create | 本计划文件 |

---

### Task 1: 创建wxwrite-seo技能目录和基础SKILL.md

**Files:**
- Create: `.claude/skills/wxwrite-seo/SKILL.md`

- [ ] **Step 1: 创建技能目录**

```bash
mkdir -p /Users/jinwu/work/claude-demo/wxwrite/.claude/skills/wxwrite-seo
```

- [ ] **Step 2: 编写基础SKILL.md frontmatter**

```yaml
---
name: wxwrite-seo
description: 公众号文章SEO优化 - 联网搜索关键词+完整优化方案
argument-hint: "[文章目录|文章内容]"
---
```

- [ ] **Step 3: 添加技能说明和流程**

```markdown
# 公众号SEO优化

请告诉我文章目录，或者直接粘贴文章内容。

例如："请帮我优化SEO：output/20260405-article-title"

或者直接粘贴文章内容。

---

让我先检查一下你的偏好和历史记录...

$$ Read: ".profile/user_profile.yaml" $$
$$ Read: ".profile/seo_history.yaml" $$

---

## SEO优化流程

### 第一步：读取文章

如果提供了文章目录，自动读取：
- `最终文章.md` - 文章内容
- `最终文章_带图.md` - 带图文章（如果存在）
- `发布信息.md` - 发布信息（如果存在）

### 第二步：联网搜索关键词

使用WebSearch搜索：
- 当前热门关键词
- 相关话题
- 关键词趋势

### 第三步：生成SEO优化方案

1. **关键词分析报告**
   - 主关键词推荐（3-5个）
   - 长尾关键词推荐（5-8个）
   - 关键词趋势分析

2. **标题优化方案**（3-5个）
   - 每个标题包含关键词
   - SEO分析说明

3. **内容优化建议**
   - 关键词布局建议
   - 修改建议
   - 关键词密度检查

4. **摘要优化方案**（2个版本）

5. **标签推荐**（3-5个）

6. **SEO评分**
   - 总分0-100
   - 分项得分
   - 改进建议

### 第四步：保存SEO报告

将优化方案保存到文章目录的 `SEO优化报告.md`

---

最后请输出完整的SEO优化方案，然后问："需要保存SEO报告吗？[保存/调整]"

如果选择保存，将报告保存到文章目录，并更新 `.profile/seo_history.yaml`。
```

- [ ] **Step 4: 提交初始技能文件**

```bash
cd /Users/jinwu/work/claude-demo/wxwrite
git add .claude/skills/wxwrite-seo/SKILL.md
git commit -m "feat: add wxwrite-seo skill foundation"
```

---

### Task 2: 创建seo_history.yaml配置文件

**Files:**
- Create: `.profile/seo_history.yaml`

- [ ] **Step 1: 创建初始seo_history.yaml**

```yaml
# SEO历史记录
keywords: []
articles: []
```

- [ ] **Step 2: 验证文件结构**

确保 `.profile/` 目录存在，如果不存在则创建：

```bash
mkdir -p /Users/jinwu/work/claude-demo/wxwrite/.profile
```

- [ ] **Step 3: 提交配置文件**

```bash
cd /Users/jinwu/work/claude-demo/wxwrite
git add .profile/seo_history.yaml
git commit -m "feat: add seo_history.yaml config file"
```

---

### Task 3: 实现wxwrite-seo技能核心逻辑（关键词分析）

**Files:**
- Modify: `.claude/skills/wxwrite-seo/SKILL.md`

- [ ] **Step 1: 添加文章读取逻辑到SKILL.md**

在技能中添加JavaScript模板代码来读取文章：

```javascript
{{
const args = _args || '';
let articleContent = '';
let articleTitle = '';
let articleDir = null;

if (args && args.includes('output/')) {
  // 文章目录模式
  articleDir = args.trim();
  const basePath = '/Users/jinwu/work/claude-demo/wxwrite/';
  
  // 尝试读取最终文章
  $$ Read: basePath + articleDir + "/最终文章.md" $$
  // 同时也尝试读取带图版本
  $$ Read: basePath + articleDir + "/最终文章_带图.md" $$
  
  return '# SEO优化：' + articleDir + '\n\n正在分析文章...';
} else if (args && args.trim()) {
  // 直接粘贴内容模式
  articleContent = args;
  return '# SEO优化\n\n正在分析文章内容...';
} else {
  return '# 公众号SEO优化\n\n请告诉我文章目录，或者直接粘贴文章内容。\n\n例如："请帮我优化SEO：output/20260405-article-title"';
}
}}
```

- [ ] **Step 2: 添加关键词AI推荐（不联网版本）**

在技能中添加基于文章内容的关键词推荐：

```markdown
## 关键词分析报告

### 主关键词推荐
基于文章内容，推荐以下关键词：

1. **[从文章标题提取关键词1]** - 相关度高，精准匹配
2. **[从文章标题提取关键词2]** - 搜索潜力大
3. **[从文章小标题提取关键词]** - 竞争较小

### 长尾关键词推荐
1. **如何[主关键词]** - 疑问式，搜索意图明确
2. **[主关键词]最佳实践** - 实用指南型
3. **[主关键词]技巧** - 技巧分享型
4. **[主关键词]怎么做** - 操作指南型
5. **[主关键词]完整指南** - 完整资源型
```

- [ ] **Step 3: 提交关键词分析功能**

```bash
cd /Users/jinwu/work/claude-demo/wxwrite
git add .claude/skills/wxwrite-seo/SKILL.md
git commit -m "feat: add keyword analysis to wxwrite-seo"
```

---

### Task 4: 实现标题和摘要优化

**Files:**
- Modify: `.claude/skills/wxwrite-seo/SKILL.md`

- [ ] **Step 1: 添加标题优化方案**

```markdown
## 二、标题优化方案

### 方案A（推荐）
**标题：** 《[原标题优化版，包含关键词]》
**SEO分析：** 包含主关键词，保持原意，吸引点击

### 方案B
**标题：** 《[数字]+[关键词]+[价值主张]》
**SEO分析：** 有具体数字，增加可信度，包含关键词

### 方案C
**标题：** 《[好奇感标题]+[关键词]》
**SEO分析：** 制造好奇感，包含关键词

### 方案D
**标题：** 《[实用指南式标题]》
**SEO分析：** 实用指南型，搜索排名好
```

- [ ] **Step 2: 添加摘要优化方案**

```markdown
## 四、摘要优化方案

### 版本A（简洁明了）
[提取文章开头100字，包含主关键词]

### 版本B（更有吸引力）
[制造好奇感的摘要，包含主关键词，100字左右]
```

- [ ] **Step 3: 提交标题和摘要优化**

```bash
cd /Users/jinwu/work/claude-demo/wxwrite
git add .claude/skills/wxwrite-seo/SKILL.md
git commit -m "feat: add title and summary optimization"
```

---

### Task 5: 实现内容优化建议和标签推荐

**Files:**
- Modify: `.claude/skills/wxwrite-seo/SKILL.md`

- [ ] **Step 1: 添加内容优化建议**

```markdown
## 三、内容优化建议

### 关键词布局建议
- [x] 开头前100字出现主关键词
- [ ] 建议在小标题中包含关键词
- [ ] 建议在正文自然分布关键词2-3次

### 建议修改
- 在第[X]部分增加关键词相关内容
- 在结尾总结中重复主关键词
- 考虑在某个小标题中加入关键词

### 关键词密度检查
当前关键词密度：约[X]%（建议1-2%）
```

- [ ] **Step 2: 添加标签推荐**

```markdown
## 五、标签推荐

1. **[主关键词]** - 核心标签
2. **[相关关键词1]** - 相关标签
3. **[相关关键词2]** - 相关标签
4. **[领域通用标签]** - 通用标签
5. **[热门标签]** - 热门标签
```

- [ ] **Step 3: 提交内容优化和标签推荐**

```bash
cd /Users/jinwu/work/claude-demo/wxwrite
git add .claude/skills/wxwrite-seo/SKILL.md
git commit -m "feat: add content optimization and tag recommendations"
```

---

### Task 6: 实现SEO评分功能

**Files:**
- Modify: `.claude/skills/wxwrite-seo/SKILL.md`

- [ ] **Step 1: 添加SEO评分模板**

```markdown
## 六、SEO评分

### 总分：[计算总分]/100

### 分项得分
- 标题优化：[15-20]/20 [✓/⚠️]
- 摘要优化：[15-20]/20 [✓/⚠️]
- 内容关键词：[15-20]/20 [✓/⚠️]
- 标签推荐：[15-20]/20 [✓/⚠️]
- 整体结构：[10-20]/20 [✓/⚠️]

### 改进建议
1. [具体改进建议1]
2. [具体改进建议2]
3. [具体改进建议3]
```

- [ ] **Step 2: 添加评分说明**

评分标准说明：
- 标题优化（20分）：包含关键词、长度适中、有吸引力
- 摘要优化（20分）：包含关键词、长度合适（100字左右）
- 内容关键词（20分）：关键词自然分布、密度合理
- 标签推荐（20分）：标签相关度高、数量适中
- 整体结构（20分）：小标题清晰、段落合理

- [ ] **Step 3: 提交SEO评分功能**

```bash
cd /Users/jinwu/work/claude-demo/wxwrite
git add .claude/skills/wxwrite-seo/SKILL.md
git commit -m "feat: add SEO scoring feature"
```

---

### Task 7: 实现SEO报告保存功能

**Files:**
- Modify: `.claude/skills/wxwrite-seo/SKILL.md`

- [ ] **Step 1: 添加保存报告的引导**

在技能末尾添加：

```markdown
---

需要保存SEO报告吗？[保存/调整]

如果选择"保存"，我会：
1. 将报告保存到文章目录的 `SEO优化报告.md`
2. 更新 `.profile/seo_history.yaml` 历史记录
```

- [ ] **Step 2: 添加SEO报告模板**

创建完整的报告模板（与设计文档中的格式一致）。

- [ ] **Step 3: 提交保存功能**

```bash
cd /Users/jinwu/work/claude-demo/wxwrite
git add .claude/skills/wxwrite-seo/SKILL.md
git commit -m "feat: add SEO report save functionality"
```

---

### Task 8: 添加WebSearch联网搜索功能

**Files:**
- Modify: `.claude/skills/wxwrite-seo/SKILL.md`

- [ ] **Step 1: 在关键词分析前添加WebSearch调用**

```markdown
## 联网搜索关键词趋势

正在搜索相关热门关键词...

$$ WebSearch: "[文章主题] 公众号热门关键词 2026" $$
$$ WebSearch: "微信公众号SEO技巧 2026" $$

根据搜索结果，更新关键词分析...
```

- [ ] **Step 2: 更新关键词分析以包含搜索结果**

在关键词分析中添加搜索到的热门关键词。

- [ ] **Step 3: 提交联网搜索功能**

```bash
cd /Users/jinwu/work/claude-demo/wxwrite
git add .claude/skills/wxwrite-seo/SKILL.md
git commit -m "feat: add WebSearch for keyword trends"
```

---

### Task 9: 修改wxwrite-publish技能，添加SEO检查

**Files:**
- Modify: `.claude/skills/wxwrite-publish/SKILL.md`

- [ ] **Step 1: 读取当前wxwrite-publish/SKILL.md**

- [ ] **Step 2: 在开头添加SEO检查步骤**

在"第一步：自动读取文章"之前添加：

```markdown
## 第0步：SEO优化检查

检查是否已经做过SEO优化：
$$ Glob: "[文章目录]/SEO优化报告.md" $$

如果找到SEO优化报告 → 跳过此步
如果未找到 → 询问："需要先做SEO优化吗？[优化/跳过]"

如果选择"优化" → $$ Skill: wxwrite-seo "[文章目录]" $$
```

- [ ] **Step 3: 在发布信息中增加SEO信息**

在发布信息部分添加：

```markdown
## SEO信息
- 主关键词：xxx
- 长尾关键词：xxx, xxx, xxx
- SEO评分：85/100
- 优化建议：[列表]
```

- [ ] **Step 4: 提交wxwrite-publish修改**

```bash
cd /Users/jinwu/work/claude-demo/wxwrite
git add .claude/skills/wxwrite-publish/SKILL.md
git commit -m "feat: add SEO check step to wxwrite-publish"
```

---

### Task 10: 实现历史数据更新功能

**Files:**
- Modify: `.claude/skills/wxwrite-seo/SKILL.md`

- [ ] **Step 1: 添加更新seo_history.yaml的逻辑**

在保存报告时，添加更新历史记录的功能：

```yaml
keywords:
  - keyword: "[主关键词]"
    date: "2026-04-06"
    trend: "stable"

articles:
  - title: "[文章标题]"
    date: "2026-04-06"
    seo_score: 85
    keywords_used: ["keyword1", "keyword2"]
    tags: ["tag1", "tag2"]
```

- [ ] **Step 2: 提交历史数据功能**

```bash
cd /Users/jinwu/work/claude-demo/wxwrite
git add .claude/skills/wxwrite-seo/SKILL.md
git commit -m "feat: add SEO history tracking"
```

---

### Task 11: 创建示例SEO优化报告

**Files:**
- Create: `docs/examples/SEO优化报告示例.md`

- [ ] **Step 1: 创建示例报告目录**

```bash
mkdir -p /Users/jinwu/work/claude-demo/wxwrite/docs/examples
```

- [ ] **Step 2: 编写示例报告**

使用设计文档中的完整报告模板作为示例。

- [ ] **Step 3: 提交示例报告**

```bash
cd /Users/jinwu/work/claude-demo/wxwrite
git add docs/examples/SEO优化报告示例.md
git commit -m "docs: add example SEO report"
```

---

### Task 12: 最终测试和验证

**Files:**
- Test: All files

- [ ] **Step 1: 测试wxwrite-seo技能**

手动测试：
1. 调用 `/wxwrite-seo` 传入文章内容
2. 验证关键词分析生成
3. 验证标题优化方案
4. 验证SEO评分

- [ ] **Step 2: 测试wxwrite-publish集成**

手动测试：
1. 调用 `/wxwrite-publish`
2. 验证SEO检查提示
3. 验证可以跳过或调用SEO

- [ ] **Step 3: 运行完整端到端测试**

使用一篇测试文章，完整走一遍流程：
1. 选题 → 初稿 → 润色 → 排版 → 配图 → SEO优化 → 发布准备

- [ ] **Step 4: 提交最终测试验证**

```bash
cd /Users/jinwu/work/claude-demo/wxwrite
git commit -m "test: verify SEO feature end-to-end" --allow-empty
```

---

## 实现完成检查清单

- [ ] Task 1: 创建wxwrite-seo技能目录和基础SKILL.md
- [ ] Task 2: 创建seo_history.yaml配置文件
- [ ] Task 3: 实现wxwrite-seo技能核心逻辑（关键词分析）
- [ ] Task 4: 实现标题和摘要优化
- [ ] Task 5: 实现内容优化建议和标签推荐
- [ ] Task 6: 实现SEO评分功能
- [ ] Task 7: 实现SEO报告保存功能
- [ ] Task 8: 添加WebSearch联网搜索功能
- [ ] Task 9: 修改wxwrite-publish技能，添加SEO检查
- [ ] Task 10: 实现历史数据更新功能
- [ ] Task 11: 创建示例SEO优化报告
- [ ] Task 12: 最终测试和验证
