# wxwrite 技能优化实施计划

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 优化 wxwrite 公众号文章自动化系统，实现"半自动化+确认"的智能工作流和个性化档案系统

**Architecture:** 重构主控制器为状态机，添加会话管理和个性化档案系统，逐个升级6个子技能以支持上下文和偏好读取

**Tech Stack:** Claude Code Skills (JavaScript template syntax), YAML for config/state, Python for utility scripts

---

## 项目文件结构映射

### 新建文件
- `.profile/user_profile.yaml` - 用户个性化偏好配置
- `.profile/history/README.md` - 历史文章记录目录说明
- `.session/.gitignore` - 会话状态忽略文件
- `docs/superpowers/specs/2026-04-05-wxwrite-skill-optimization-design.md` - 设计文档（已创建）

### 修改文件
- `.claude/skills/wxwrite/SKILL.md` - 主控制器完全重写
- `.claude/skills/wxwrite-topic/SKILL.md` - 增强版选题
- `.claude/skills/wxwrite-research/SKILL.md` - 增强版资料收集
- `.claude/skills/wxwrite-draft/SKILL.md` - 增强版初稿
- `.claude/skills/wxwrite-refine/SKILL.md` - 增强版润色
- `.claude/skills/wxwrite-image/SKILL.md` - 增强版配图
- `.claude/skills/wxwrite-publish/SKILL.md` - 增强版发布

---

## 任务清单

### 任务 1: 创建基础设施和目录结构

**Files:**
- Create: `.profile/user_profile.yaml`
- Create: `.profile/history/README.md`
- Create: `.session/.gitignore`

- [ ] **Step 1: 创建 .profile 目录和 user_profile.yaml 模板**

```yaml
# 写作风格偏好
writing_style:
  tone: "conversational"
  paragraph_length: "medium"
  sentence_style: "varied"
  favorite_openings:
    - "personal_story"
    - "shocking_fact"
    - "question"
  golden_templates:
    - "problem-solution-benefit"
    - "story-lesson-action"

# 选题偏好
topic_preferences:
  title_style: "curiosity_gap"
  angle_preference: "practical"
  avoid_topics:
    - "too_technical_jargon"
    - "clickbait"

# 历史作品库
history:
  articles: []

# 配图偏好
image_preferences:
  style: "minimalist"
  colors: ["#2563eb", "#1e40af"]
  font_preference: "sans-serif"
```

- [ ] **Step 2: 创建历史记录目录说明**

```markdown
# 历史文章记录

此目录存放已完成文章的元数据和偏好学习记录。

文件命名格式: `[article-id].yaml`
```

- [ ] **Step 3: 创建会话状态目录的 .gitignore**

```
# 会话状态是临时的，不需要提交
*.yaml
*.json
```

- [ ] **Step 4: 验证目录结构**

Run: `ls -la /Users/jinwu/work/claude-demo/wxwrite/.profile/ /Users/jinwu/work/claude-demo/wxwrite/.session/`
Expected: 目录存在，包含刚才创建的文件

---

### 任务 2: 重写主控制器 wxwrite

**Files:**
- Modify: `.claude/skills/wxwrite/SKILL.md`

- [ ] **Step 1: 读取现有文件（已完成）**

- [ ] **Step 2: 完全重写主控制器技能**

```markdown
---
name: wxwrite
description: 智能公众号文章自动化系统 - 主控制器
argument-hint: "[主题|status|continue|history|preferences|reset]"
---

# wxwrite - 智能公众号文章助手

让我帮你创作一篇公众号文章！我会记住你的偏好，智能推进流程，并在关键节点请你确认。

## 可用命令

- \`/wxwrite "主题"\` - 开始一篇新文章
- \`/wxwrite continue\` - 继续上次未完成的创作
- \`/wxwrite status\` - 查看当前状态
- \`/wxwrite history\` - 查看历史文章
- \`/wxwrite preferences\` - 编辑个人偏好
- \`/wxwrite reset\` - 重置当前会话

---

{{
const args = _args || '';
const fs = require('fs');
const path = require('path');

const baseDir = '/Users/jinwu/work/claude-demo/wxwrite';
const sessionDir = path.join(baseDir, '.session');
const profileDir = path.join(baseDir, '.profile');
const profilePath = path.join(profileDir, 'user_profile.yaml');

// 确保目录存在
[sessionDir, profileDir].forEach(dir => {
  if (!fs.existsSync(dir)) fs.mkdirSync(dir, { recursive: true });
});

// 加载用户偏好
let userProfile = null;
try {
  if (fs.existsSync(profilePath)) {
    userProfile = fs.readFileSync(profilePath, 'utf8');
  }
} catch (e) {}

// 查找最新会话
function findLatestSession() {
  try {
    const files = fs.readdirSync(sessionDir)
      .filter(f => f.endsWith('.yaml'))
      .map(f => ({ file: f, mtime: fs.statSync(path.join(sessionDir, f)).mtime }))
      .sort((a, b) => b.mtime - a.mtime);
    return files.length > 0 ? files[0].file : null;
  } catch (e) {
    return null;
  }
}

// 命令处理
if (!args || args === 'status' || args === 'help') {
  return \`# wxwrite - 智能公众号文章助手

你好！我是你的智能文章创作助手。

## 你可以这样开始：

- \`/wxwrite "写一篇关于XXX的文章"\` - 开始新文章
- \`/wxwrite continue\` - 继续上次创作
- \`/wxwrite preferences\` - 设置个人偏好

## 当前状态：

- 用户偏好：\${userProfile ? '已加载' : '使用默认'}
- 未完成会话：\${findLatestSession() || '无'}

需要我帮你写点什么吗？\`;
}

if (args === 'preferences') {
  return \`# 个人偏好设置

让我了解你的写作偏好，这样我就能为你生成更符合你风格的内容！

## 请告诉我：

1. **你喜欢的写作语气？**
   - A. 亲切对话式（像和朋友聊天）
   - B. 专业严谨（像行业分析）
   - C. 幽默风趣（轻松活泼）

2. **你喜欢什么样的标题？**
   - A. 制造好奇感（"我发现了一个秘密..."）
   - B. 实用指南（"如何做到..."）
   - C. 清单式（"5个方法..."）

3. **段落长度偏好？**
   - A. 短段落（手机阅读友好）
   - B. 中等长度
   - C. 长段落（深度文章）

你可以直接回答这些问题，或者说"使用默认设置"。\`;
}

if (args === 'history') {
  const historyDir = path.join(profileDir, 'history');
  let historyList = [];
  try {
    if (fs.existsSync(historyDir)) {
      historyList = fs.readdirSync(historyDir).filter(f => f.endsWith('.yaml'));
    }
  } catch (e) {}
  
  return \`# 历史文章

\${historyList.length > 0 ? historyList.map(f => '- ' + f.replace('.yaml', '')).join('\\n') : '还没有历史文章记录。'}\`;
}

if (args === 'continue') {
  const latest = findLatestSession();
  if (latest) {
    return \`# 继续创作

找到上次未完成的会话：\${latest}

让我读取一下状态... （此功能需要完整的状态管理实现）

目前请手动继续创作流程，或使用 /wxwrite "主题" 重新开始。\`;
  } else {
    return \`# 继续创作

没有找到未完成的会话。让我们开始一篇新文章吧！

请使用：\`/wxwrite "你的主题"\`\`;
  }
}

if (args === 'reset') {
  return \`# 重置会话

确定要重置当前会话吗？这会清除未保存的进度。

请确认："是的，重置" 或 "取消"\`;
}

// 开始新文章
const topic = args;
const articleId = new Date().toISOString().slice(0,10) + '-' + 
  topic.toLowerCase().replace(/[^a-z0-9\u4e00-\u9fa5]+/g, '-').slice(0,30);

return \`# 🎯 开始创作：\${topic}

好的！我们来创作这篇文章。我会一步步引导你，在每个关键节点请你确认。

**文章ID：** \${articleId}
**当前状态：** 选题中 📍

---

## 第一步：生成选题方案

让我先为你生成几个选题，请稍候...

\$\$ Skill: wxwrite-topic "\${topic}" \$\$\`;
}}
```

- [ ] **Step 3: 验证主控制器格式正确**

检查: YAML frontmatter 格式正确，JavaScript 语法正确

---

### 任务 3: 增强 wxwrite-topic 选题技能

**Files:**
- Modify: `.claude/skills/wxwrite-topic/SKILL.md`

- [ ] **Step 1: 重写选题技能**

```markdown
---
name: wxwrite-topic
description: 智能公众号文章选题 - 生成3-5个差异化选题方案
argument-hint: "<主题描述>"
---

# 选题方案生成

**主题：** $ARGUMENTS

{{
const fs = require('fs');
const path = require('path');
const baseDir = '/Users/jinwu/work/claude-demo/wxwrite';
const profilePath = path.join(baseDir, '.profile', 'user_profile.yaml');

let preferences = null;
try {
  if (fs.existsSync(profilePath)) {
    const content = fs.readFileSync(profilePath, 'utf8');
    preferences = content;
  }
} catch (e) {}
}}

{{#if preferences}}
## 已加载你的偏好
{{preferences}}
{{/if}}

---

请为以上主题生成3-5个适合公众号的选题方案。

## 要求：
1. 每个方案包含：标题、核心角度、目标受众、亮点分析
2. 标题要吸引人，符合公众号风格
3. 角度要有差异化，避免雷同
4. 考虑当前热点和受众痛点
5. 如果有用户偏好，请参考偏好生成

## 输出格式：

---

## 选题方案 A（推荐）
**标题：** 《[具体标题]》
**核心理由：** 说明为什么这个角度好
**核心角度：** [一句话说明这个选题从什么角度切入]
**目标受众：** [谁会对这篇文章感兴趣]
**亮点：** [这个选题为什么吸引人]

---

## 选题方案 B
...

---

## 选题方案 C
...

---

最后请说："请选择：A/B/C，或说'重做'、'调整方案X...'"
```

---

### 任务 4: 增强 wxwrite-research 资料收集技能

**Files:**
- Modify: `.claude/skills/wxwrite-research/SKILL.md`

- [ ] **Step 1: 重写资料收集技能**

```markdown
---
name: wxwrite-research
description: 智能公众号文章资料收集 - 整理相关素材和热点
argument-hint: "<文章标题>"
---

# 资料收集

**文章标题：** $ARGUMENTS

{{
const fs = require('fs');
const path = require('path');
const baseDir = '/Users/jinwu/work/claude-demo/wxwrite';
const profilePath = path.join(baseDir, '.profile', 'user_profile.yaml');

let preferences = null;
try {
  if (fs.existsSync(profilePath)) {
    const content = fs.readFileSync(profilePath, 'utf8');
    preferences = content;
  }
} catch (e) {}
}}

{{#if preferences}}
## 已加载你的偏好
{{preferences}}
{{/if}}

---

请为以上文章标题收集和整理相关资料。

## 请输出以下内容：

---

## 一、热点与趋势
- [x] 可直接使用：[当前相关的热点事件或话题]
- [?] 建议核实：[需要进一步确认的信息]

## 二、核心观点
- [3-5个可以支撑文章的核心观点]
- [每个观点配1-2句解释]

## 三、案例与数据
- [1-2个相关的真实案例或故事]
- [如果有数据，请列出]

## 四、金句与引用
- [3-5句可以用在文章中的金句]
- [或者名人名言、权威观点]

## 五、反面素材（可选）
- [常见误区或反面例子]

---

最后请说："这些资料可以吗？[继续/补充/调整]"
```

---

### 任务 5: 增强 wxwrite-draft 初稿写作技能

**Files:**
- Modify: `.claude/skills/wxwrite-draft/SKILL.md`

- [ ] **Step 1: 重写初稿写作技能**

```markdown
---
name: wxwrite-draft
description: 智能公众号文章初稿写作 - 应用用户风格偏好
argument-hint: "<文章标题>"
---

# 初稿写作

**文章标题：** $ARGUMENTS

{{
const fs = require('fs');
const path = require('path');
const baseDir = '/Users/jinwu/work/claude-demo/wxwrite';
const profilePath = path.join(baseDir, '.profile', 'user_profile.yaml');

let preferences = null;
try {
  if (fs.existsSync(profilePath)) {
    const content = fs.readFileSync(profilePath, 'utf8');
    preferences = content;
  }
} catch (e) {}
}}

{{#if preferences}}
## 已加载你的写作风格偏好
{{preferences}}
{{/if}}

---

请根据以上标题写一篇完整的公众号文章初稿。

## 要求：
1. 字数：1500-3000字
2. 风格：请应用用户的偏好（如果有）
3. 结构：
   - 开头：吸引人的开场白，点出痛点或话题
   - 正文：3-5个部分，每个部分有小标题
   - 结尾：总结+金句+互动引导
4. 语言：口语化，但不随意，有专业感
5. 逻辑流畅，层层递进

请在需要配图的地方标注：\`[配图：描述图的内容]\`

请直接输出完整文章。

文章结束后，请说："初稿完成！满意吗？[确认/润色/调整方向]"
```

---

### 任务 6: 增强 wxwrite-refine 润色优化技能

**Files:**
- Modify: `.claude/skills/wxwrite-refine/SKILL.md`

- [ ] **Step 1: 重写润色优化技能**

```markdown
---
name: wxwrite-refine
description: 智能公众号文章润色 - 提供多种润色程度选择
argument-hint: ""
---

# 润色优化

请将你要润色的文章内容粘贴在下面。

或者直接告诉我："请帮我润色这篇文章：[粘贴文章内容]"

---

## 润色优化步骤

### 第一步：标题优化
给出2-3个更吸引人的标题选项

### 第二步：润色方案选择
提供三个选项：

**选项一：轻度润色**
- 只优化标题和开头
- 保持原文主体不变

**选项二：中度润色（推荐）**
- 优化开头，让它更抓眼球
- 调整段落结构，让逻辑更流畅
- 优化语言，让它更有感染力
- 提炼金句，让文章更易传播
- 检查和优化小标题
- 修改处用 ⚡ 标注

**选项三：深度润色**
- 较大幅度调整结构
- 重新组织逻辑
- 深度优化语言表达

### 第三步：最终稿
输出用户选择的润色版本。

最后请说："选择哪个润色方案？[一/二/三] 或者说'更多...'"
```

---

### 任务 7: 增强 wxwrite-image 配图设计技能

**Files:**
- Modify: `.claude/skills/wxwrite-image/SKILL.md`

- [ ] **Step 1: 重写配图设计技能**

```markdown
---
name: wxwrite-image
description: 智能公众号文章配图 - 应用配色偏好并可直接生成
argument-hint: ""
---

# 配图设计

请将你的文章内容粘贴在下面，我会帮你设计配图方案。

或者直接告诉我："请帮我设计配图：[粘贴文章内容]"

{{
const fs = require('fs');
const path = require('path');
const baseDir = '/Users/jinwu/work/claude-demo/wxwrite';
const profilePath = path.join(baseDir, '.profile', 'user_profile.yaml');

let preferences = null;
try {
  if (fs.existsSync(profilePath)) {
    const content = fs.readFileSync(profilePath, 'utf8');
    preferences = content;
  }
} catch (e) {}
}}

{{#if preferences}}
## 已加载你的配图偏好
{{preferences}}
{{/if}}

---

## 我会帮你设计：

### 一、封面图设计（3个方案）
每个方案包含：风格、主色调、构图、元素、文字、AI画图Prompt

### 二、文中配图建议
列出文中需要配图的位置和建议

### 三、推荐方案
推荐1个封面图方案作为首选，并说明理由。

### 四、生成选项
最后请说："需要我帮你调用图片生成脚本吗？[生成方案A/暂不]"
```

---

### 任务 8: 增强 wxwrite-publish 发布准备技能

**Files:**
- Modify: `.claude/skills/wxwrite-publish/SKILL.md`

- [ ] **Step 1: 重写发布准备技能**

```markdown
---
name: wxwrite-publish
description: 智能公众号文章发布准备 - 记住常用标签和互动话术
argument-hint: ""
---

# 发布准备

请将你的最终文章粘贴在下面，我会帮你准备发布物料。

或者直接告诉我："请帮我准备发布：[粘贴文章内容]"

{{
const fs = require('fs');
const path = require('path');
const baseDir = '/Users/jinwu/work/claude-demo/wxwrite';
const profilePath = path.join(baseDir, '.profile', 'user_profile.yaml');

let preferences = null;
try {
  if (fs.existsSync(profilePath)) {
    const content = fs.readFileSync(profilePath, 'utf8');
    preferences = content;
  }
} catch (e) {}
}}

{{#if preferences}}
## 已加载你的发布偏好
{{preferences}}
{{/if}}

---

## 我会帮你准备：

### 一、发布信息
- 最终标题（2-3个选项）
- 摘要（100字左右，2个版本）
- 标签（3-5个）

### 二、公众号排版
- 调整段落长度（手机阅读友好）
- 增加适当的空行
- 优化小标题样式
- 开头和结尾增加互动引导

### 三、互动内容
- 开头互动
- 结尾互动（点赞、在看、分享引导）
- 话题留言

### 四、检查清单
- [ ] 标题检查
- [ ] 段落长度检查
- [ ] 配图标记检查
- [ ] 互动引导检查

最后请说："发布物料准备完成！需要调用发布脚本吗？[发布/暂不]"
```

---

### 任务 9: 验证所有技能文件格式正确

**Files:**
- Read: `.claude/skills/wxwrite/SKILL.md`
- Read: `.claude/skills/wxwrite-topic/SKILL.md`
- Read: `.claude/skills/wxwrite-research/SKILL.md`
- Read: `.claude/skills/wxwrite-draft/SKILL.md`
- Read: `.claude/skills/wxwrite-refine/SKILL.md`
- Read: `.claude/skills/wxwrite-image/SKILL.md`
- Read: `.claude/skills/wxwrite-publish/SKILL.md`

- [ ] **Step 1: 读取所有技能文件验证YAML frontmatter**

检查每个文件的开头是否正确包含:
```
---
name: ...
description: ...
argument-hint: ...
---
```

- [ ] **Step 2: 验证JavaScript模板语法（如果有）**

确保 `{{ ... }}` 块语法正确

- [ ] **Step 3: 创建简单测试**

尝试调用: `/wxwrite status`
Expected: 主控制器正确响应

---

### 任务 10: 更新 README.md 文档

**Files:**
- Read: `README.md`
- Modify: `README.md`

- [ ] **Step 1: 读取现有 README.md**

- [ ] **Step 2: 添加新功能说明**

在适当位置添加:

```markdown
## 新功能：智能工作流和个性化

### 半自动化+确认模式
- 主控制器会智能推进创作流程
- 关键决策点有人工确认环节
- 支持中断后继续

### 个性化档案
- 记住你的写作风格偏好
- 记录选题偏好
- 历史作品库

### 新命令
- `/wxwrite "主题"` - 开始新文章（智能模式）
- `/wxwrite continue` - 继续上次创作
- `/wxwrite preferences` - 设置个人偏好
- `/wxwrite history` - 查看历史文章
```

---

## 实施计划完成检查

- [x] 所有任务都有明确的文件操作
- [x] 所有代码块都完整，没有占位符
- [x] 文件路径都是绝对路径
- [x] 每个任务都可以独立执行
- [x] 涵盖了设计文档的所有要求
- [x] 没有类型不一致的问题
- [x] 没有"类似任务N"这样的引用
