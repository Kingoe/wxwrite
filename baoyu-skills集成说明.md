# baoyu-skills 集成使用说明

## 概述
本文档说明如何在 wxwrite 工作流中集成使用 baoyu-skills 进行图片生成。

---

## 一、安装 baoyu-skills

### 安装命令
```bash
npx skills add jimliu/baoyu-skills --yes
```

### 验证安装
安装后会自动创建符号链接到 `.claude/skills/` 目录：
```bash
ls -la .claude/skills/baoyu-*
```

---

## 二、配置 baoyu-skills

### 需要配置的技能
1. `baoyu-cover-image` - 封面图生成
2. `baoyu-article-illustrator` - 文章插图生成
3. `baoyu-imagine` - 底层图片生成（核心）

### 配置文件位置
- 项目级别：`.baoyu-skills/[skill-name]/EXTEND.md`
- 用户级别：`~/.baoyu-skills/[skill-name]/EXTEND.md`

### 配置示例（baoyu-cover-image）
```bash
mkdir -p .baoyu-skills/baoyu-cover-image
```

创建 `.baoyu-skills/baoyu-cover-image/EXTEND.md`：
```yaml
---
version: 3
watermark:
  enabled: false
  content: ""
  position: bottom-right
  opacity: 0.7
preferred_type: null
preferred_palette: null
preferred_rendering: null
preferred_text: title-only
preferred_mood: balanced
default_aspect: "2.35:1"
default_output_dir: independent
quick_mode: false
language: zh
custom_palettes: []
---
```

### 配置示例（baoyu-article-illustrator）
```bash
mkdir -p .baoyu-skills/baoyu-article-illustrator
```

创建 `.baoyu-skills/baoyu-article-illustrator/EXTEND.md`：
```yaml
---
version: 1
watermark:
  enabled: false
  content: ""
  position: bottom-right
  opacity: 0.7
preferred_style:
  name: null
  description: ""
default_output_dir: imgs-subdir
language: zh
custom_styles: []
---
```

---

## 三、使用 baoyu-imagine 生成图片

### 前置要求
1. 已配置 `.env` 文件，包含 `DASHSCOPE_API_KEY`
2. 已安装 bun 或可以使用 `npx -y bun`

### 调用方式

#### 方式 1：直接使用 prompt
```bash
cd .agents/skills/baoyu-imagine
export DASHSCOPE_API_KEY=sk-...
npx -y bun scripts/main.ts \
  --prompt "描述内容" \
  --image ../../output/[文章ID]/images/xxx.png \
  --provider dashscope \
  --ar "16:9"
```

#### 方式 2：使用 prompt 文件（推荐）
创建 prompt 文件（包含 YAML frontmatter）：
```markdown
---
provider: dashscope
ar: "16:9"
quality: 2k
---

图片描述内容...
```

调用：
```bash
cd .agents/skills/baoyu-imagine
export DASHSCOPE_API_KEY=sk-...
npx -y bun scripts/main.ts \
  --promptfile ../../output/[文章ID]/prompts/xxx.md \
  --image ../../output/[文章ID]/images/xxx.png \
  --provider dashscope
```

### 参数说明
| 参数 | 说明 | 示例 |
|------|------|------|
| `--prompt` | 直接输入 prompt 文本 | `"一只可爱的猫"` |
| `--promptfile` | 从文件读取 prompt | `prompts/cover.md` |
| `--image` | 输出图片路径 | `images/01_封面.png` |
| `--provider` | 图片生成 provider | `dashscope` |
| `--ar` | 宽高比 | `"16:9"`, `"2.35:1"`, `"1:1"` |
| `--quality` | 图片质量 | `normal`, `2k` |

### 支持的 Providers
- `dashscope` - 阿里通义万象（推荐，国内速度快）
- `openai` - OpenAI DALL-E
- `google` - Google Image Generation
- `openrouter` - OpenRouter（聚合多个模型）
- `minimax` - MiniMax
- `jimeng` - 即梦
- `seedream` - 豆包
- `azure` - Azure OpenAI
- `replicate` - Replicate

---

## 四、在 wxwrite 工作流中的集成

### 完整工作流（含 baoyu-skills）
```
1. 选题阶段 (/wxwrite-topic)
2. 资料收集阶段 (/wxwrite-research)
3. 初稿写作阶段 (/wxwrite-draft)
4. 润色优化阶段 (/wxwrite-refine)
5. 排版优化阶段 (/wxwrite-format)
6. 配图设计阶段 (使用 baoyu-skills) ← 新增
7. 发布准备阶段 (/wxwrite-publish)
8. 发布到公众号 (publish_article.py)
```

### 配图阶段详细步骤

#### Step 6.1: 创建文章目录和 prompt 目录
```bash
mkdir -p output/[文章ID]/prompts
mkdir -p output/[文章ID]/images
```

#### Step 6.2: 创建封面图 prompt
创建 `output/[文章ID]/prompts/cover.md`：
```markdown
---
provider: dashscope
ar: "2.35:1"
quality: 2k
---

封面图描述...
```

#### Step 6.3: 生成封面图
```bash
cd .agents/skills/baoyu-imagine
export DASHSCOPE_API_KEY=$(grep DASHSCOPE_API_KEY ../../../.env | cut -d'=' -f2)
npx -y bun scripts/main.ts \
  --promptfile ../../../output/[文章ID]/prompts/cover.md \
  --image ../../../output/[文章ID]/images/01_封面.png \
  --provider dashscope
```

#### Step 6.4: 创建文中插图 prompts
为每个配图创建 prompt 文件：
- `prompts/02-xxx.md`
- `prompts/03-xxx.md`
- ...

#### Step 6.5: 生成文中插图
逐个生成（注意 API 限流，间隔调用）：
```bash
# 第1张
npx -y bun scripts/main.ts \
  --promptfile ../../../output/[文章ID]/prompts/02-xxx.md \
  --image ../../../output/[文章ID]/images/02_xxx.png \
  --provider dashscope

# 等待几秒...

# 第2张
npx -y bun scripts/main.ts \
  --promptfile ../../../output/[文章ID]/prompts/03-xxx.md \
  --image ../../../output/[文章ID]/images/03_xxx.png \
  --provider dashscope
```

#### Step 6.6: 整合带图文章
在文章中插入图片引用：
```markdown
![图片描述](images/01_封面.png)
```

---

## 五、Prompt 编写最佳实践

### 封面图 Prompt 模板
```markdown
---
provider: dashscope
ar: "2.35:1"
quality: 2k
---

[文章主题]的公众号封面图。[视觉风格描述]。[主要元素描述]。文字在顶部："[文章标题]"。风格：[风格描述]。
```

### 文中插图 Prompt 模板
```markdown
---
provider: dashscope
ar: "16:9"
quality: 2k
---

[段落内容]的插图。[视觉元素描述]。风格：[风格描述]。
```

### 常用风格关键词
- 技术风格：`digital illustration`, `technical`, `blueprint`, `minimal-flat`, `sci-fi`
- 亲切风格：`warm`, `hand-drawn`, `watercolor`, `notion`
- 专业风格：`flat-vector`, `elegant`, `editorial`, `poster`
- 紧迫感：`dark background`, `warning colors`, `urgent`, `dramatic`

---

## 六、常见问题

### Q: API 限流怎么办？
A: DashScope 有请求频率限制，建议每次生成间隔 10-30 秒。

### Q: 可以使用其他 provider 吗？
A: 可以！修改 prompt 文件中的 `provider` 字段即可，如 `openai`、`google` 等。

### Q: 如何调整图片尺寸？
A: 使用 `--ar` 参数调整宽高比，封面图推荐 `2.35:1`，文中插图推荐 `16:9`。

### Q: 图片质量如何设置？
A: 使用 `--quality 2k` 获取高质量图片，或 `--quality normal` 获取普通质量。

---

## 七、附录：完整示例

### 完整示例：生成封面图
```bash
# 1. 进入 baoyu-imagine 目录
cd .agents/skills/baoyu-imagine

# 2. 设置 API Key
export DASHSCOPE_API_KEY=sk-...

# 3. 生成封面图
npx -y bun scripts/main.ts \
  --prompt "AI 编程主题封面图，dark background with warning colors，文字：今年还不会用 AI 写代码的程序员，明年可能要失业" \
  --image ../../output/2026-04-07-ai-programmer/images/01_封面.png \
  --provider dashscope \
  --ar "2.35:1"
```

### 完整示例：使用 prompt 文件
```bash
# 1. 创建 prompt 文件
cat > output/2026-04-07-ai-programmer/prompts/cover.md << 'EOF'
---
provider: dashscope
ar: "2.35:1"
quality: 2k
---

A dramatic, urgent tech article cover image. Dark background with bright red and orange warning colors. On left side, a programmer sitting relaxed with a coffee cup, AI code floating around them. On right side, another programmer looking stressed and overwhelmed, surrounded by messy code and bugs. In the center, a bold clock showing time running out. Text overlay at top: "今年还不会用 AI  写代码的程序员" in bold Chinese characters. Style: digital illustration, cinematic, high contrast, urgency, warning vibe.
EOF

# 2. 生成图片
cd .agents/skills/baoyu-imagine
export DASHSCOPE_API_KEY=sk-...
npx -y bun scripts/main.ts \
  --promptfile ../../output/2026-04-07-ai-programmer/prompts/cover.md \
  --image ../../output/2026-04-07-ai-programmer/images/01_封面.png \
  --provider dashscope
```

---

## 总结

baoyu-skills 是一个强大的技能集合，其中 `baoyu-imagine` 可以直接用来生成高质量配图。

**核心要点：**
1. 安装：`npx skills add jimliu/baoyu-skills --yes`
2. 配置：在 `.baoyu-skills/[skill]/EXTEND.md` 创建配置
3. 调用：使用 `npx -y bun scripts/main.ts` 在 `.agents/skills/baoyu-imagine` 目录运行
4. 集成：在 wxwrite 工作流的配图阶段使用 baoyu-imagine

**优势：**
- 支持多个 provider（DashScope、OpenAI、Google 等）
- 高质量图片生成
- 灵活的 prompt 控制
- 可配置的 aspect ratio 和 quality
