---
name: wxwrite
description: 智能公众号文章自动化系统 - 主控制器
argument-hint: "[主题|status|continue|history|preferences|reset]"
---

# wxwrite - 智能公众号文章助手

让我帮你创作一篇公众号文章！我会记住你的偏好，智能推进流程，并在关键节点请你确认。

## 可用命令

- `/wxwrite "主题"` - 开始一篇新文章
- `/wxwrite continue` - 继续上次未完成的创作
- `/wxwrite status` - 查看当前状态
- `/wxwrite history` - 查看历史文章
- `/wxwrite preferences` - 编辑个人偏好
- `/wxwrite reset` - 重置当前会话
- `/wxwrite-format` - 排版优化（新功能！）

---

{{
const args = _args || '';

if (!args || args === 'status' || args === 'help') {
  return `# wxwrite - 智能公众号文章助手

你好！我是你的智能文章创作助手。

## 你可以这样开始：

- \`/wxwrite "写一篇关于XXX的文章"\` - 开始新文章
- \`/wxwrite continue\` - 继续上次创作
- \`/wxwrite preferences\` - 设置个人偏好

## 智能特性：

✨ **半自动化+确认** - 我会自动推进流程，但关键节点会请你确认
✨ **个性化偏好** - 记住你的写作风格、选题偏好
✨ **历史记录** - 记录你写过的文章，避免重复

需要我帮你写点什么吗？`;
}

if (args === 'preferences') {
  return `# 个人偏好设置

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

你可以直接回答这些问题，或者说"使用默认设置"。

你的偏好会保存在 \`.profile/user_profile.yaml\` 中。`;
}

if (args === 'history') {
  return `# 历史文章

让我检查一下 output 目录...

$$ Glob: "output/*" $$

如果有历史文章，它们会显示在上面。你可以选择一篇来查看或继续优化！`;
}

if (args === 'continue') {
  return `# 继续创作

让我检查一下是否有未完成的工作...

你可以：
1. 查看 output 目录中已有的文章项目
2. 或者告诉我："继续写《文章标题》"
3. 或者直接开始新文章：\`/wxwrite "主题"\``;
}

if (args === 'reset') {
  return `# 重置会话

好的，让我们重新开始！

使用 \`/wxwrite "你的主题"\` 来开始一篇新文章。`;
}

// 开始新文章
const topic = args;
const articleId = new Date().toISOString().slice(0,10) + '-' + 
  topic.toLowerCase().replace(/[^a-z0-9\u4e00-\u9fa5]+/g, '-').slice(0,30);

return `# 🎯 开始创作：${topic}

好的！我们来创作这篇文章。我会一步步引导你，在每个关键节点请你确认。

**文章ID：** ${articleId}
**当前状态：** 选题中 📍

---

## 第一步：生成选题方案

让我先为你生成几个选题，请稍候...

$$ Skill: wxwrite-topic "${topic}" $$`;
}}
