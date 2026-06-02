<div align="center">

# 🔥 LogSmith-CLI

**Lightweight Terminal Intelligent Log Analysis & Anomaly Detection Engine**

**轻量级终端智能日志分析与异常检测引擎**

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Cross--Platform-lightgrey)](https://github.com/gitstq/LogSmith-CLI)
[![Dependencies](https://img.shields.io/badge/Dependencies-Zero-brightgreen)](https://github.com/gitstq/LogSmith-CLI)

[English](#english) | [简体中文](#简体中文) | [繁體中文](#繁體中文)

</div>

---

<a name="english"></a>
## 🇺🇸 English

### 🎉 Introduction

**LogSmith-CLI** is a lightweight, zero-dependency terminal tool designed for developers and DevOps engineers who need fast, intelligent log analysis without the overhead of heavy ELK stacks or cloud services.

Inspired by tools like `loggrep` and `repolyze`, LogSmith-CLI differentiates itself through:
- **Zero dependencies** — Pure Python standard library, no pip install hell
- **Smart anomaly detection** — Built-in pattern recognition for error spikes, recurring issues, and traffic anomalies
- **Universal format support** — Handles plain text, JSON, syslog, and compressed logs seamlessly
- **Beautiful terminal output** — Color-coded severity levels with ASCII bar charts
- **Export capabilities** — Generate JSON reports for CI/CD integration

### ✨ Core Features

| Feature | Description |
|---------|-------------|
| 📊 **Smart Parsing** | Auto-detects JSON, plain text, syslog, and custom formats |
| 🎨 **Color Coding** | Terminal-native severity highlighting (FATAL/ERROR/WARN/INFO/DEBUG) |
| 🔍 **Flexible Filtering** | Filter by level (`ERROR+`), regex patterns, time ranges |
| 📈 **Statistical Analysis** | Error rate calculation, hourly distribution, peak detection |
| ⚠️ **Anomaly Detection** | Automatic detection of high error rates, traffic spikes, recurring errors |
| 📦 **JSON Export** | Export full analysis reports for automation and CI/CD |
| 👀 **Follow Mode** | Real-time log monitoring like `tail -f` with filtering |
| 🗜️ **Gzip Support** | Read `.gz` compressed logs directly |

### 🚀 Quick Start

#### Requirements
- Python 3.8+
- Terminal with ANSI color support (optional)

#### Installation

```bash
# Clone the repository
git clone https://github.com/gitstq/LogSmith-CLI.git
cd LogSmith-CLI

# Run directly (no install needed)
python3 logsmith.py --help

# Or install via pip
pip install -e .
logsmith --help
```

#### Basic Usage

```bash
# Analyze a log file
python3 logsmith.py app.log

# Show only errors and above
python3 logsmith.py app.log --level ERROR+

# Search for specific patterns
python3 logsmith.py app.log --pattern "timeout"

# Show statistics only
python3 logsmith.py app.log --stats

# Follow file in real-time
python3 logsmith.py app.log --follow

# Export to JSON
python3 logsmith.py app.log --export report.json

# Pipe from other commands
cat app.log | python3 logsmith.py
kubectl logs my-pod | python3 logsmith.py --level WARN+
journalctl -f | python3 logsmith.py --pattern "error" --follow
```

### 📖 Detailed Usage Guide

#### Supported Log Formats

LogSmith-CLI automatically detects and parses the following formats:

**1. Standard Text Format**
```
2026-06-02 08:00:01 [INFO] Application startup complete
2026-06-02 08:03:12 [ERROR] Database connection timeout
```

**2. JSON Format**
```json
{"timestamp":"2026-06-02T08:00:01Z","level":"INFO","message":"User login"}
```

**3. Syslog Format**
```
Jun  2 08:00:01 server app[1234]: INFO: Service started
```

**4. Simple Format**
```
INFO: Application started
[ERROR] Connection failed
```

#### Command-Line Options

| Option | Short | Description |
|--------|-------|-------------|
| `--level` | `-l` | Filter by level: `ERROR`, `WARN+`, `INFO+`, etc. |
| `--pattern` | `-p` | Regex pattern to search in log messages |
| `--from` | | Start time filter (YYYY-MM-DD HH:MM:SS) |
| `--to` | | End time filter (YYYY-MM-DD HH:MM:SS) |
| `--stats` | `-s` | Show statistics report only |
| `--follow` | `-f` | Follow file changes in real-time |
| `--export` | `-e` | Export analysis to JSON file |
| `--no-color` | | Disable colored output |
| `--version` | | Show version information |

#### Anomaly Detection

LogSmith-CLI automatically detects the following anomalies:

- **High Error Rate** — Triggers when error rate exceeds 10% (CRITICAL at >30%)
- **Traffic Spike** — Detects hours with 3x average activity
- **Recurring Errors** — Identifies error patterns occurring >10 times

### 💡 Design Philosophy

LogSmith-CLI was built with these principles:

1. **Zero Dependencies** — No external packages to install or maintain
2. **Developer-First** — Designed for terminal workflows and piping
3. **Privacy-First** — All processing happens locally, no data leaves your machine
4. **Universal Compatibility** — Works on any system with Python 3.8+

### 📦 Packaging & Deployment

#### Standalone Script
```bash
# Simply copy logsmith.py to any system with Python 3.8+
scp logsmith.py server:/usr/local/bin/logsmith
```

#### PyPI Installation (Future)
```bash
pip install logsmith-cli
```

### 🤝 Contributing

We welcome contributions! Please follow these guidelines:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'feat: add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### 📄 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

---

<a name="简体中文"></a>
## 🇨🇳 简体中文

### 🎉 项目介绍

**LogSmith-CLI** 是一款轻量级、零依赖的终端工具，专为开发者和 DevOps 工程师设计，无需部署笨重的 ELK 堆栈或云服务即可实现快速、智能的日志分析。

受 `loggrep` 和 `repolyze` 等工具启发，LogSmith-CLI 的独特优势在于：
- **零依赖** — 纯 Python 标准库，无需 pip 安装
- **智能异常检测** — 内置错误峰值、重复问题和流量异常的模式识别
- **通用格式支持** — 无缝处理纯文本、JSON、syslog 和压缩日志
- **美观的终端输出** — 颜色编码的严重级别与 ASCII 条形图
- **导出功能** — 生成 JSON 报告以集成到 CI/CD 流程

### ✨ 核心特性

| 特性 | 描述 |
|------|------|
| 📊 **智能解析** | 自动检测 JSON、纯文本、syslog 和自定义格式 |
| 🎨 **颜色编码** | 终端原生严重级别高亮（致命/错误/警告/信息/调试） |
| 🔍 **灵活过滤** | 按级别（`ERROR+`）、正则表达式、时间范围过滤 |
| 📈 **统计分析** | 错误率计算、小时分布、峰值检测 |
| ⚠️ **异常检测** | 自动检测高错误率、流量峰值、重复错误 |
| 📦 **JSON 导出** | 导出完整分析报告用于自动化和 CI/CD |
| 👀 **跟随模式** | 类似 `tail -f` 的实时日志监控，支持过滤 |
| 🗜️ **Gzip 支持** | 直接读取 `.gz` 压缩日志 |

### 🚀 快速开始

#### 环境要求
- Python 3.8+
- 支持 ANSI 颜色的终端（可选）

#### 安装

```bash
# 克隆仓库
git clone https://github.com/gitstq/LogSmith-CLI.git
cd LogSmith-CLI

# 直接运行（无需安装）
python3 logsmith.py --help

# 或通过 pip 安装
pip install -e .
logsmith --help
```

#### 基本用法

```bash
# 分析日志文件
python3 logsmith.py app.log

# 仅显示错误及以上级别
python3 logsmith.py app.log --level ERROR+

# 搜索特定模式
python3 logsmith.py app.log --pattern "timeout"

# 仅显示统计信息
python3 logsmith.py app.log --stats

# 实时跟踪文件
python3 logsmith.py app.log --follow

# 导出为 JSON
python3 logsmith.py app.log --export report.json

# 从其他命令管道输入
cat app.log | python3 logsmith.py
kubectl logs my-pod | python3 logsmith.py --level WARN+
journalctl -f | python3 logsmith.py --pattern "error" --follow
```

### 📖 详细使用指南

#### 支持的日志格式

LogSmith-CLI 自动检测并解析以下格式：

**1. 标准文本格式**
```
2026-06-02 08:00:01 [INFO] Application startup complete
2026-06-02 08:03:12 [ERROR] Database connection timeout
```

**2. JSON 格式**
```json
{"timestamp":"2026-06-02T08:00:01Z","level":"INFO","message":"User login"}
```

**3. Syslog 格式**
```
Jun  2 08:00:01 server app[1234]: INFO: Service started
```

**4. 简单格式**
```
INFO: Application started
[ERROR] Connection failed
```

#### 命令行选项

| 选项 | 简写 | 描述 |
|------|------|------|
| `--level` | `-l` | 按级别过滤：`ERROR`、`WARN+`、`INFO+` 等 |
| `--pattern` | `-p` | 在日志消息中搜索正则表达式模式 |
| `--from` | | 开始时间过滤（YYYY-MM-DD HH:MM:SS） |
| `--to` | | 结束时间过滤（YYYY-MM-DD HH:MM:SS） |
| `--stats` | `-s` | 仅显示统计报告 |
| `--follow` | `-f` | 实时跟踪文件变化 |
| `--export` | `-e` | 将分析导出为 JSON 文件 |
| `--no-color` | | 禁用彩色输出 |
| `--version` | | 显示版本信息 |

#### 异常检测

LogSmith-CLI 自动检测以下异常：

- **高错误率** — 错误率超过 10% 时触发（>30% 为严重）
- **流量峰值** — 检测活动量为平均值 3 倍的小时
- **重复错误** — 识别出现超过 10 次的错误模式

### 💡 设计理念

LogSmith-CLI 遵循以下设计原则：

1. **零依赖** — 无需安装或维护外部包
2. **开发者优先** — 专为终端工作流和管道设计
3. **隐私优先** — 所有处理均在本地进行，数据不会离开您的机器
4. **通用兼容** — 适用于任何装有 Python 3.8+ 的系统

### 📦 打包与部署

#### 独立脚本
```bash
# 只需将 logsmith.py 复制到任何装有 Python 3.8+ 的系统
scp logsmith.py server:/usr/local/bin/logsmith
```

#### PyPI 安装（未来）
```bash
pip install logsmith-cli
```

### 🤝 贡献指南

我们欢迎贡献！请遵循以下准则：

1. Fork 仓库
2. 创建功能分支（`git checkout -b feature/amazing-feature`）
3. 提交更改（`git commit -m 'feat: add amazing feature'`）
4. 推送到分支（`git push origin feature/amazing-feature`）
5. 发起 Pull Request

### 📄 开源协议

本项目采用 MIT 许可证 — 详见 [LICENSE](LICENSE) 文件。

---

<a name="繁體中文"></a>
## 🇹
🇼 繁體中文

### 🎉 專案介紹

**LogSmith-CLI** 是一款輕量級、零依賴的終端工具，專為開發者和 DevOps 工程師設計，無需部署笨重的 ELK 堆疊或雲端服務即可實現快速、智慧的日誌分析。

受 `loggrep` 和 `repolyze` 等工具啟發，LogSmith-CLI 的獨特優勢在於：
- **零依賴** — 純 Python 標準庫，無需 pip 安裝
- **智慧異常檢測** — 內建錯誤峰值、重複問題和流量異常的模式識別
- **通用格式支援** — 無縫處理純文字、JSON、syslog 和壓縮日誌
- **美觀的終端輸出** — 顏色編碼的嚴重級別與 ASCII 條形圖
- **匯出功能** — 生成 JSON 報告以整合到 CI/CD 流程

### ✨ 核心特性

| 特性 | 描述 |
|------|------|
| 📊 **智慧解析** | 自動檢測 JSON、純文字、syslog 和自訂格式 |
| 🎨 **顏色編碼** | 終端原生嚴重級別高亮（致命/錯誤/警告/資訊/除錯） |
| 🔍 **靈活過濾** | 按級別（`ERROR+`）、正規表示式、時間範圍過濾 |
| 📈 **統計分析** | 錯誤率計算、小時分布、峰值檢測 |
| ⚠️ **異常檢測** | 自動檢測高錯誤率、流量峰值、重複錯誤 |
| 📦 **JSON 匯出** | 匯出完整分析報告用於自動化和 CI/CD |
| 👀 **跟隨模式** | 類似 `tail -f` 的即時日誌監控，支援過濾 |
| 🗜️ **Gzip 支援** | 直接讀取 `.gz` 壓縮日誌 |

### 🚀 快速開始

#### 環境要求
- Python 3.8+
- 支援 ANSI 顏色的終端（可選）

#### 安裝

```bash
# 克隆倉庫
git clone https://github.com/gitstq/LogSmith-CLI.git
cd LogSmith-CLI

# 直接執行（無需安裝）
python3 logsmith.py --help

# 或透過 pip 安裝
pip install -e .
logsmith --help
```

#### 基本用法

```bash
# 分析日誌檔案
python3 logsmith.py app.log

# 僅顯示錯誤及以上級別
python3 logsmith.py app.log --level ERROR+

# 搜尋特定模式
python3 logsmith.py app.log --pattern "timeout"

# 僅顯示統計資訊
python3 logsmith.py app.log --stats

# 即時跟蹤檔案
python3 logsmith.py app.log --follow

# 匯出為 JSON
python3 logsmith.py app.log --export report.json

# 從其他命令管道輸入
cat app.log | python3 logsmith.py
kubectl logs my-pod | python3 logsmith.py --level WARN+
journalctl -f | python3 logsmith.py --pattern "error" --follow
```

### 📖 詳細使用指南

#### 支援的日誌格式

LogSmith-CLI 自動檢測並解析以下格式：

**1. 標準文字格式**
```
2026-06-02 08:00:01 [INFO] Application startup complete
2026-06-02 08:03:12 [ERROR] Database connection timeout
```

**2. JSON 格式**
```json
{"timestamp":"2026-06-02T08:00:01Z","level":"INFO","message":"User login"}
```

**3. Syslog 格式**
```
Jun  2 08:00:01 server app[1234]: INFO: Service started
```

**4. 簡單格式**
```
INFO: Application started
[ERROR] Connection failed
```

#### 命令列選項

| 選項 | 簡寫 | 描述 |
|------|------|------|
| `--level` | `-l` | 按級別過濾：`ERROR`、`WARN+`、`INFO+` 等 |
| `--pattern` | `-p` | 在日誌訊息中搜尋正規表示式模式 |
| `--from` | | 開始時間過濾（YYYY-MM-DD HH:MM:SS） |
| `--to` | | 結束時間過濾（YYYY-MM-DD HH:MM:SS） |
| `--stats` | `-s` | 僅顯示統計報告 |
| `--follow` | `-f` | 即時跟蹤檔案變化 |
| `--export` | `-e` | 將分析匯出為 JSON 檔案 |
| `--no-color` | | 禁用彩色輸出 |
| `--version` | | 顯示版本資訊 |

#### 異常檢測

LogSmith-CLI 自動檢測以下異常：

- **高錯誤率** — 錯誤率超過 10% 時觸發（>30% 為嚴重）
- **流量峰值** — 檢測活動量為平均值 3 倍的小時
- **重複錯誤** — 識別出現超過 10 次的錯誤模式

### 💡 設計理念

LogSmith-CLI 遵循以下設計原則：

1. **零依賴** — 無需安裝或維護外部套件
2. **開發者優先** — 專為終端工作流和管道設計
3. **隱私優先** — 所有處理均在本地進行，資料不會離開您的機器
4. **通用相容** — 適用於任何裝有 Python 3.8+ 的系統

### 📦 打包與部署

#### 獨立腳本
```bash
# 只需將 logsmith.py 複製到任何裝有 Python 3.8+ 的系統
scp logsmith.py server:/usr/local/bin/logsmith
```

#### PyPI 安裝（未來）
```bash
pip install logsmith-cli
```

### 🤝 貢獻指南

我們歡迎貢獻！請遵循以下準則：

1. Fork 倉庫
2. 建立功能分支（`git checkout -b feature/amazing-feature`）
3. 提交更改（`git commit -m 'feat: add amazing feature'`）
4. 推送到分支（`git push origin feature/amazing-feature`）
5. 發起 Pull Request

### 📄 開源協議

本專案採用 MIT 許可證 — 詳見 [LICENSE](LICENSE) 檔案。
