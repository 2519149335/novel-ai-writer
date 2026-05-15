# AI Novel Writer

一个基于Python的AI驱动小说生成系统，支持多个AI模型（OpenAI、Claude、Gemini、小米MIMO等）。

## 功能特性

- ✨ 支持多个AI模型（可配置切换）
- 📖 自动生成小说内容、章节管理
- 💾 支持多格式导出（TXT、PDF、EPUB、DOCX）
- 🔄 断点续写，保存进度
- ⚙️ 灵活的提示词管理
- 📊 生成历史和统计
- 🎭 角色和世界观设定系统

## 快速开始

### 环境要求

- Python 3.8+
- pip

### 安装

```bash
git clone https://github.com/2519149335/novel-ai-writer.git
cd novel-ai-writer
pip install -r requirements.txt
```

### 配置

1. 复制配置模板：
```bash
cp config/models.example.yaml config/models.yaml
```

2. 编辑 `config/models.yaml`，填入您的API密钥：

```yaml
models:
  openai:
    enabled: true
    api_key: "sk-xxxxxxxxxxxxxxxxxxxx"
    model_name: "gpt-3.5-turbo"
    temperature: 0.7
    max_tokens: 2000

  mimo:
    enabled: true
    api_key: "your-mimo-api-key"
    api_base: "https://api.mimo.xiaomi.com/v1"
    model_name: "mimo-large"

default_model: "openai"
```

### 使用示例

```python
from src.app import NovelWriter

# 创建写手实例
writer = NovelWriter(model="openai")  # 或 "mimo", "claude", "gemini"

# 创建新小说
novel = writer.create_novel(
    title="龙吟九天",
    author="AI作家",
    description="一个关于少年修仙成神的故事",
    genre="幻想冒险"
)

# 添加角色
writer.add_character(
    name="林云",
    role="protagonist",
    description="年轻的修仙者",
    personality="聪慧、坚强",
    background="来自隐世家族"
)

# 生成章节
chapter = writer.generate_chapter(
    chapter_number=1,
    title="开局穿越",
    context="林云意外穿越到一个充满魔法的异世界...",
    words=1500,
    style="热血、冒险"
)

# 保存小说
writer.save_novel("my_novel.json")

# 导出为不同格式
writer.export_novel("output.txt", format="txt")
writer.export_novel("output.pdf", format="pdf")
writer.export_novel("output.epub", format="epub")
writer.export_novel("output.html", format="html")
```

## 项目结构

```
novel-ai-writer/
├── config/
│   ├── models.example.yaml      # 模型配置模板
│   └── models.yaml              # 实际配置（需要填写API密钥）
├── src/
│   ├── models/                  # AI模型适配器
│   │   ├── __init__.py
│   │   ├── base.py             # 基础模型类
│   │   ├── openai_api.py       # OpenAI API集成
│   │   ├── claude_api.py       # Claude API集成
│   │   ├── gemini_api.py       # Google Gemini集成
│   │   └── xiaomi_mimo.py      # 小米MIMO集成
│   ├── core/
│   │   ├── __init__.py
│   │   ├── novel_generator.py  # 小说生成引擎
│   │   ├── chapter_manager.py  # 章节管理
│   │   ├── prompt_builder.py   # 提示词构建
│   │   └── character_manager.py# 角色管理
│   ├── storage/
│   │   ├── __init__.py
│   │   ├── database.py         # 数据持久化（SQLite）
│   │   └── export.py           # 多格式导出
│   ├── utils/
│   │   ├── __init__.py
│   │   ├── logger.py           # 日志管理
│   │   └── config_loader.py    # 配置加载
│   └── app.py                  # 主应用类
├── requirements.txt             # Python依赖
├── .gitignore
└── README.md
```

## 支持的AI模型

| 模型 | 提供商 | 状态 | 说明 |
|------|--------|------|------|
| GPT-4/3.5 | OpenAI | ✅ 支持 | 功能最强大 |
| Claude | Anthropic | ✅ 支持 | 擅长创意写作 |
| Gemini | Google | ✅ 支持 | 多模态支持 |
| MIMO | 小米 | ✅ 支持 | 国内大模型 |

## API配置指南

### OpenAI API

```yaml
openai:
  enabled: true
  api_key: "sk-xxxxxxxxxxxxxxxxxxxx"  # 从 https://platform.openai.com/api-keys 获取
  model_name: "gpt-3.5-turbo"  # 或 gpt-4
```

### Claude API

```yaml
claude:
  enabled: true
  api_key: "sk-ant-xxxxxxxxxxxxxxxxxxxx"  # 从 https://console.anthropic.com 获取
  model_name: "claude-3-opus-20240229"
```

### Google Gemini

```yaml
gemini:
  enabled: true
  api_key: "AIzaxxxxxxxxxxxxxxxxxxxxxxxxx"  # 从 https://aistudio.google.com/app/apikey 获取
  model_name: "gemini-pro"
```

### 小米MIMO

```yaml
mimo:
  enabled: true
  api_key: "your-mimo-api-key"
  api_base: "https://api.mimo.xiaomi.com/v1"  # 根据实际调整
  model_name: "mimo-large"
```

## 导出格式支持

- **TXT** - 纯文本格式
- **Markdown** - Markdown格式
- **JSON** - JSON结构化格式
- **HTML** - 网页格式
- **PDF** - PDF文档（需要 reportlab）
- **EPUB** - 电子书格式（需要 ebooklib）

## 主要类和方法

### NovelWriter（主类）

```python
writer = NovelWriter(model="openai", config_path="config/models.yaml")

# 创建小说
writer.create_novel(title, author, description, genre)

# 添加角色
writer.add_character(name, role, description, personality, background)

# 生成章节
writer.generate_chapter(chapter_number, title, context, words, style)

# 继续章节
writer.continue_chapter(chapter_number, additional_words)

# 保存和导出
writer.save_novel(filepath)
writer.export_novel(filepath, format)

# 获取摘要
writer.get_novel_summary()
```

### NovelGenerator（生成引擎）

```python
generator = NovelGenerator(model)

# 创建小说
novel = generator.create_novel(title, author, description, genre)

# 生成章节
chapter = generator.generate_chapter(chapter_number, title, context, words, style)

# 继续章节
continuation = generator.continue_chapter(chapter_number, additional_words)

# 获取摘要
summary = generator.get_novel_summary()
```

### CharacterManager（角色管理）

```python
char_manager = CharacterManager()

# 添加角色
char_manager.add_character(character)

# 获取角色
char = char_manager.get_character(name)

# 列表角色
chars = char_manager.list_characters(role)

# 更新角色
char_manager.update_character(name, **kwargs)

# 添加关系
char_manager.add_relationship(char1, char2, relationship)
```

### NovelExporter（导出功能）

```python
exporter = NovelExporter()

# 导出到各种格式
exporter.to_txt(novel_data, chapters, filepath)
exporter.to_markdown(novel_data, chapters, filepath)
exporter.to_json(novel_data, chapters, filepath)
exporter.to_html(novel_data, chapters, filepath)
exporter.to_pdf(novel_data, chapters, filepath)
exporter.to_epub(novel_data, chapters, filepath)

# 通用导出方法
exporter.export(novel_data, chapters, filepath, format="txt")
```

## 常见问题

### Q: 如何切换AI模型？
A: 在初始化时指定模型名称：
```python
writer = NovelWriter(model="mimo")  # 使用小米MIMO
```

### Q: 如何生成更长的内容？
A: 使用 `continue_chapter()` 方法逐步扩展：
```python
writer.generate_chapter(1, "第一章", "...", words=1000)
writer.continue_chapter(1, additional_words=500)  # 添加500字
```

### Q: 支持中文输出吗？
A: 是的，系统完全支持中文。系统提示词已包含中文指令。

### Q: 如何自定义提示词？
A: 修改 `src/core/prompt_builder.py` 中的提示词模板。

## 依赖安装

### 基础依赖
```bash
pip install -r requirements.txt
```

### 可选依赖

**PDF导出：**
```bash
pip install reportlab
```

**EPUB导出：**
```bash
pip install ebooklib
```

**Word导出：**
```bash
pip install python-docx
```

## 日志查看

日志文件保存在 `logs/novel_writer.log`

```python
from src.utils.logger import setup_logger

logger = setup_logger(__name__)
logger.info("This is an info message")
```

## 许可证

MIT License

## 贡献

欢迎提交 Issue 和 Pull Request！

## 路线图

- [ ] Web UI 界面
- [ ] 批量生成功能
- [ ] 更多AI模型支持
- [ ] 自动章节优化
- [ ] 故事情节分析
- [ ] 版本管理系统

## 技术支持

如有问题，请提交 Issue 或查看文档。
