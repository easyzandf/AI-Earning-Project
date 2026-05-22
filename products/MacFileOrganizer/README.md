# MacFileOrganizer - macOS智能文件整理工具

## 概述
MacFileOrganizer是一款基于AI的macOS文件自动整理工具，能够智能识别文件类型、自动分类归档，并提供可扩展的插件架构支持自定义规则。

## 功能特性

### 核心功能
- **智能分类**：基于文件类型、内容特征自动分类
- **自动归档**：根据预设规则自动移动文件到对应目录
- **规则引擎**：支持自定义整理规则和模板
- **预览模式**：执行前预览整理效果，确保安全
- **增量整理**：仅处理新增和变更文件，避免重复操作

### AI增强功能
- **智能识别**：通过AI模型识别文档、图片、代码等类型
- **内容分析**：分析文件内容推荐合适的分类
- **学习优化**：根据用户习惯自动优化分类规则
- **去重检测**：智能检测重复文件并建议清理

### 安全特性
- **预览确认**：所有操作前提供完整预览
- **备份机制**：移动文件前自动创建备份
- **回收站优先**：删除操作优先移至回收站
- **权限检查**：自动跳过系统保护和敏感文件

## 安装指南

### 系统要求
- macOS 12.0 或更高版本
- Python 3.9+
- Git

### 安装步骤

1. **克隆仓库**
```bash
git clone https://github.com/yourusername/MacFileOrganizer.git
cd MacFileOrganizer
```

2. **安装依赖**
```bash
pip install -r requirements.txt
```

3. **配置规则**
```bash
cp config.example.yaml config.yaml
# 编辑config.yaml自定义整理规则
```

4. **运行工具**
```bash
# 预览模式
python organizer.py --preview --path ~/Downloads

# 执行整理
python organizer.py --execute --path ~/Downloads
```

## 使用示例

### 基础用法

```bash
# 整理下载文件夹
python organizer.py --path ~/Downloads

# 整理桌面
python organizer.py --path ~/Desktop

# 指定输出目录
python organizer.py --path ~/Downloads --output ~/Organized
```

### 高级用法

```bash
# 使用自定义规则文件
python organizer.py --rules custom_rules.yaml

# 仅预览不执行
python organizer.py --preview --path ~/Downloads

# 启用AI智能分类
python organizer.py --ai-mode --path ~/Downloads

# 增量模式（仅处理新文件）
python organizer.py --incremental --path ~/Downloads
```

### Python API

```python
from mac_file_organizer import FileOrganizer

# 初始化整理器
organizer = FileOrganizer(
    source_path="~/Downloads",
    output_path="~/Organized",
    rules_path="custom_rules.yaml"
)

# 预览整理效果
preview = organizer.preview()
print(f"将整理 {len(preview)} 个文件")

# 执行整理
organizer.execute()
```

## 规则配置

### 默认规则示例
```yaml
rules:
  documents:
    patterns: ["*.pdf", "*.docx", "*.xlsx", "*.pptx", "*.txt"]
    target_dir: "Documents"
    ai_enabled: true
    
  images:
    patterns: ["*.jpg", "*.png", "*.gif", "*.svg", "*.webp"]
    target_dir: "Images"
    sub_categories:
      - name: "Screenshots"
        pattern: "Screenshot*"
      - name: "Photos"
        pattern: "IMG_*"
    
  code:
    patterns: ["*.py", "*.js", "*.java", "*.cpp", "*.go"]
    target_dir: "Code"
    sub_categories:
      - name: "Python"
        pattern: "*.py"
      - name: "JavaScript"
        pattern: "*.js"
    
  archives:
    patterns: ["*.zip", "*.tar.gz", "*.dmg", "*.pkg"]
    target_dir: "Archives"
    
  media:
    patterns: ["*.mp4", "*.mov", "*.mp3", "*.wav"]
    target_dir: "Media"
```

## 可扩展架构

### 插件系统
```python
from mac_file_organizer.plugins import BasePlugin

class CustomPlugin(BasePlugin):
    def process(self, file_path: str) -> str:
        # 自定义处理逻辑
        return target_directory

# 注册插件
organizer.register_plugin(CustomPlugin())
```

### API扩展
```python
from mac_file_organizer.api import create_api_server

# 启动API服务
app = create_api_server(organizer)
app.run(host="0.0.0.0", port=8080)
```

## 商业化路径

### 免费版功能
- 基础文件分类整理
- 预设规则模板
- 预览模式
- 命令行界面

### 专业版功能（$9.99/月）
- AI智能分类和内容分析
- 自定义规则引擎
- 定时自动整理
- 图形化界面
- 优先技术支持

### 企业版功能（$49.99/月）
- 团队协作功能
- 企业级安全策略
- API集成和Webhook
- 专用技术支持
- 自定义品牌

## 技术架构

```
MacFileOrganizer/
├── mac_file_organizer/
│   ├── __init__.py
│   ├── organizer.py      # 主整理引擎
│   ├── scanner.py        # 文件扫描器
│   ├── classifier.py     # 分类器
│   ├── rules_engine.py   # 规则引擎
│   ├── ai_analyzer.py    # AI分析模块
│   ├── plugins/          # 插件系统
│   ├── api/              # API服务
│   └── utils/            # 工具函数
├── tests/                # 测试用例
├── docs/                 # 文档
├── config.yaml           # 配置文件
├── requirements.txt      # 依赖
└── README.md            # 项目说明
```

## 依赖项

```
# requirements.txt
python-magic==0.4.27
Pillow==10.0.0
PyPDF2==3.0.0
python-docx==0.8.11
openpyxl==3.1.2
numpy==1.24.3
scikit-learn==1.3.0
rich==13.4.2
click==8.1.3
watchdog==3.0.0
```

## 贡献指南

1. Fork项目
2. 创建功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 打开Pull Request

## 许可证
MIT License - 详见 LICENSE 文件

## 联系方式
- **GitHub Issues**：https://github.com/yourusername/MacFileOrganizer/issues
- **Email**：[待补充]