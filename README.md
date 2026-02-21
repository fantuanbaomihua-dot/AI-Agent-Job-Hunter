#  AI-Agent-Job-Hunter: 基于大模型与 RPA 的智能求职助理

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![LLM](https://img.shields.io/badge/LLM-GLM--4%20%2F%20GPT--4-orange.svg)
![RPA](https://img.shields.io/badge/RPA-DrissionPage-green.svg)

##  项目简介
本项目是一个高度自动化的 AI Agent（智能体）终端应用。它将大语言模型（LLM）的自然语言理解、逻辑规划能力，与 RPA（机器人流程自动化）的物理执行能力深度结合。
用户只需输入自然语言指令，Agent 即可自主决定是否调用本地 RPA 工具，并突破复杂商业网站（如 Boss直聘）的高级反爬虫限制，实现非标准 DOM 结构的精准解析与自动化职位情报抓取，最后将清洗后的数据汇总给用户。

##  核心亮点 (Technical Highlights)

* **LLM 动态工具调用 (Function Calling / Tool Calling)**
   重写了底层对话循环逻辑，大模型能够根据用户意图，自主在“后台静默 API 搜索 (Tavily)”与“前台 UI 自动化接管 (RPA)”之间做出精准决策。
* *** 突破地狱级反爬机制 (Anti-Anti-Spider)**
   针对 Boss 直聘等高防护平台，设计了 **混合人机交互 (Human-in-the-loop)** 策略。程序在关键节点如登录墙/滑块验证）自动暂停等待人工扫码授权，随后无缝接管 DOM 控制权，有效降低了封号与拦截风险。
* **🕷️ 动态 DOM 解析与异常容错**
   摒弃了脆弱的绝对路径 Xpath，采用基于业务语义的 Class 选择器进行拉链式 (`zip`) 匹配提取。
   成功捕获并应对了商业网站的 **字体加密反爬 (Font Obfuscation)** 机制（如薪资乱码保护），在 MVP 阶段确保了主流程的绝对稳定。

##  技术栈
* **语言与框架:** Python 3
* **AI 大脑:** OpenAI SDK (兼容 GLM-4 / GPT-4 模型)
* **UI 自动化:** DrissionPage (底层规避了传统 Selenium 易被识别的特征)
* **数据处理:** JSON, 内置 DOM 解析引擎

##  效果演示

*(用户下达指令：“帮我用RPA去Boss直聘搜一下AI Agent岗位”，Agent 自主触发浏览器并等待扫码，最终返回情报)*

> **[这里请插入一张你终端运行成功的截图，或者终端+浏览器分屏的截图]**
> ![效果图](demo.png) 

### 快速开始

### 1. 环境安装
```bash
git clone [https://github.com/你的用户名/AI-Agent-Job-Hunter.git](https://github.com/fantuanbaomihua/AI-Agent-Job-Hunter.git)
cd AI-Agent-Job-Hunter
pip install openai DrissionPage requests

 ### 2. 配置环境
os.environ["OPENAI_API_KEY"] = "your_api_key_here"

 ### 3.运行
python main.py
