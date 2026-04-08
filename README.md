# 公众号文章自动化系统

基于 Claude Code Skills 的智能公众号文章创作流水线。

## ✨ 新功能：智能工作流和个性化

### 半自动化+确认模式
- 主控制器会智能推进创作流程
- 关键决策点有人工确认环节
- 支持中断后继续创作

### 个性化档案
- 记住你的写作风格偏好
- 记录选题偏好和标题风格
- 历史作品库，避免重复

### 新命令
- `/wxwrite "主题"` - 开始新文章（智能模式）
- `/wxwrite continue` - 继续上次创作
- `/wxwrite preferences` - 设置个人偏好
- `/wxwrite history` - 查看历史文章
- `/wxwrite status` - 查看当前状态

## 系统架构

```
用户输入 → 选题 → 资料收集 → 初稿 → 润色 → 配图 → 发布准备
            ↓        ↓         ↓      ↓      ↓      ↓
         wxwrite-  wxwrite-  wxwrite- wxwrite- wxwrite- wxwrite-
          topic    research   draft   refine   image   publish
```

## Skill 列表

| Skill | 功能 | 使用方法 |
|-------|------|----------|
| `/wxwrite` | 智能主控制器 | `/wxwrite "写一篇关于XX的文章"` |
| `/wxwrite-topic` | 智能选题（支持偏好） | `/wxwrite-topic "主题描述"` |
| `/wxwrite-research` | 智能资料收集 | `/wxwrite-research "文章标题"` |
| `/wxwrite-draft` | 智能初稿写作 | `/wxwrite-draft "文章标题"` |
| `/wxwrite-refine` | 多选项润色优化 | `/wxwrite-refine "初稿内容"` |
| `/wxwrite-image` | 智能配图设计 | `/wxwrite-image "文章内容"` |
| `/wxwrite-publish` | 智能发布准备 | `/wxwrite-publish "最终文章"` |

## 完整使用流程

### 第一步：选题
```bash
/wxwrite-topic "写一篇关于AI写作工具的文章，面向新媒体人"
```

从生成的3-5个选题方案中选择一个。

### 第二步：资料收集
```bash
/wxwrite-research "《实测5款AI写作工具，这一款最适合公众号》"
```

系统会整理相关热点、观点、案例等素材。

### 第三步：写初稿
```bash
/wxwrite-draft "《实测5款AI写作工具，这一款最适合公众号》"
```

如果有收集好的资料，也可以一起传入：
```bash
/wxwrite-draft title="标题" research="资料内容"
```

### 第四步：润色优化
```bash
/wxwrite-refine "初稿内容..."
```

系统会优化标题、调整结构、润色语言。

### 第五步：配图设计
```bash
/wxwrite-image "最终文章内容..."
```

系统会给出封面图方案（3个可选）和文中配图建议。

### 第六步：发布准备
```bash
/wxwrite-publish "文章内容"
```

系统会生成公众号排版、摘要、标签、互动内容等。

## 目录结构

```
wxwrite/
├── .claude/
│   └── skills/
│       ├── wxwrite/          # 主控制器
│       ├── wxwrite-topic/    # 选题
│       ├── wxwrite-research/ # 资料收集
│       ├── wxwrite-draft/    # 初稿
│       ├── wxwrite-refine/   # 润色
│       ├── wxwrite-image/    # 配图
│       └── wxwrite-publish/  # 发布
├── wxwrite-work/              # 工作目录（手动创建）
└── wxwrite-output/            # 输出目录（手动创建）
```

## 工作建议

1. **保存中间结果**：每一步的输出可以复制保存到文件中
2. **灵活调整**：任何一步都可以重做，不用拘泥于顺序
3. **人机协作**：AI 给出方案后，人工做最终决策和微调
4. **迭代优化**：可以多次润色，直到满意为止

## 示例

### 完整示例

假设你想写一篇关于"AI写作工具"的文章：

1. **选题** → 3个方案，选第2个
2. **资料** → 整理AI工具的对比、用户痛点等
3. **初稿** → 写出2000字文章
4. **润色** → 优化标题，调整结构
5. **配图** → 设计科技风格封面
6. **发布** → 准备好公众号格式

然后就可以去公众号后台发布了！
