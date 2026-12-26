# 中文自媒体与飞书实战 Agent Skills / MCP 精选

这里整理面向中文自媒体运营、短视频创作、飞书多维表格和日常办公自动化的开源 Agent Skills、MCP 工具与现成脚本。

分类里优先放外部的免费开源项目，方便按需自搭或直接参考；遇到需要免维护、免折腾本地环境的场景，也列出了可直接打开使用的网页工具和对应的收费说明。

## 目录

- [一、社媒公开数据、评论导出与视频转文字](#一社媒公开数据评论导出与视频转文字)
- [二、飞书多维表格（Base）与办公协作自动化](#二飞书多维表格base与办公协作自动化)
- [三、短视频混剪、动效宣传片、本地配音与视觉套卡](#三短视频混剪动效宣传片本地配音与视觉套卡)
- [四、跨客户端 Agent 技能库与桌面自动化底座](#四跨客户端-agent-技能库与桌面自动化底座)

---

## 一、社媒公开数据、评论导出与视频转文字

- [yzfly/douyin-mcp-server](https://github.com/yzfly/douyin-mcp-server) — 抖音无水印视频解析与语音文案提取 MCP 服务端。
- [Liu-Bot24/bilibili-comment-capture](https://github.com/Liu-Bot24/bilibili-comment-capture) — 浏览器插件，抓取、搜索、复制并导出 B 站视频评论。
- [Noctyn/bilibili-comment-exporter](https://github.com/Noctyn/bilibili-comment-exporter) — B 站评论区油猴导出脚本，支持主评论与楼中楼，带 UTF-8 BOM 避免 Excel 乱码。
- [FeedMCP/xiaohongshu-comments-export](https://github.com/FeedMCP/xiaohongshu-comments-export) — 免登录、免 Cookie 导出小红书笔记评论的工具，附 AI 脱敏处理。
- [jiji262/douyin-downloader](https://github.com/jiji262/douyin-downloader) — 抖音批量下载与本地 SQLite 去重备份工具。
- [Talen-Labs/bilibili-x-mcp](https://github.com/Talen-Labs/bilibili-x-mcp) — 免费免密钥查询 B 站公开视频详情、热门榜和 X 公开帖子的 stdio MCP 工具（Node.js 22+，`PolyForm Noncommercial 1.0.0`，匿名共享限流）。
- [Talen-Labs/skills](https://github.com/Talen-Labs/skills) — 可通过 `npx skills add Talen-Labs/skills` 按需安装的 13 款社媒分析技能目录（底层共享核心见 [Talen-Labs/talen-api-skill](https://github.com/Talen-Labs/talen-api-skill)，MIT）。
- 网页端免安装替代（按成功次数计费，按月付口径折算 `1,000 点 ≈ 1 元`，注册每月送 `1,000 点`）：[工具怪创作者工具总览](https://api.talenlabs.com/api-hub/creator-tools)、[评论导出 Excel](https://api.talenlabs.com/api-hub/comment-export)、[视频转文字与 B 站字幕](https://api.talenlabs.com/api-hub/video-to-text)、[抖音低粉爆款](https://api.talenlabs.com/api-hub/douyin-hits)。
- [taehnkim/webxtract](https://github.com/taehnkim/webxtract) — 不到 100 KB、零运行时依赖的本地 HTML 正文抽取工具，不靠大模型就能把网页洗成标题、作者和 Markdown，专门优化过中文页面与长导航栏去噪（Node.js 20+ 与浏览器均可跑）。（MIT）
<!-- CATEGORY:media -->

---

## 二、飞书多维表格（Base）与办公协作自动化

- [HeiGeAi/HeiGe-CommentRadar](https://github.com/HeiGeAi/HeiGe-CommentRadar) — 多平台评论监控雷达，支持同步到飞书多维表格做后续跟进。
- [siuserxiaowei/xiaowei-douyin-to-feishu](https://github.com/siuserxiaowei/xiaowei-douyin-to-feishu) — 抖音逐字稿提取并去重写入飞书文档的 Agent Skill。
- [fastrepl/anarlog](https://github.com/fastrepl/anarlog) — 开源本地优先的私密会议记事与转写工具（Rust / GPUI，不拉机器人进会，本地 SQLite 存储）。
- 实操教程与飞书字段捷径说明：[TalenLabs 教程中心](https://www.talenlabs.com/guides/)（含抖音评论导出、B 站字幕整理、低粉爆款筛查与飞书表格使用说明）。
- [Thysrael/Horizon](https://github.com/Thysrael/Horizon) — 开源 AI 信息雷达，支持聚合 RSS、X、GitHub、Reddit 等多源资讯并按自定义规则评分去重，生成中英文每日简报并原生推送至飞书与微信。（MIT）
<!-- CATEGORY:feishu -->

---

## 三、短视频混剪、动效宣传片、本地配音与视觉套卡

- [Leonxlnx/cinetic](https://github.com/Leonxlnx/cinetic) — Cinetic v3 动效设计技能（含 Codex / Claude Code 插件与 Remotion 套件），根据文字需求编写脚本、做动效、配乐并导出 1080p60 产品演示片，保留可修改源码（TypeScript）。
- [debpalash/VoiceStudio](https://github.com/debpalash/VoiceStudio) — 本地运行的开源语音工作台，支持 646 种语言的声音克隆、视频配音、听写、转写和有声书（Python，`AGPL-3.0`，自用做内容可以，闭源包进对外 SaaS 前请先评估协议）。
- [xianyu110/ecommerce-video-skills](https://github.com/xianyu110/ecommerce-video-skills) — 电商短视频分镜、爆款拆解与关键词字幕高亮相关技能集合。
- [xixihhhh/clipforge](https://github.com/xixihhhh/clipforge) — 带广告法违禁词库、脚本质检与开头钩子模式的短视频制作参考项目。
- [alchaincyf/huashu-design](https://github.com/alchaincyf/huashu-design) — 含小红书 3:4 竖版图文套卡排版规范与字号底线的视觉设计参考。
- [HeyChengC/vibe-knowledge-film](https://github.com/HeyChengC/vibe-knowledge-film) — 适合知识科普短视频的逐拍点亮图解与节奏设计思路。
- [scenario-labs/skills](https://github.com/scenario-labs/skills) — 面向 Claude Code、Cursor、Codex 等编码 Agent 的媒体创作技能包，通过 Scenario MCP 生成商品展示图、广告变体、封面图、UGC 短视频与字幕，并支持生图前先估价。（MIT）
- [MengTo/Skills](https://github.com/MengTo/Skills) — DesignCode 作者开源的落地页视觉动效与创作流技能集合，包含将项目开发历程拆成 5 章视频教程脚本（plan-youtube-tutorial）及网页特效技能。（MIT）
- [anomalyco/bloodshot](https://github.com/anomalyco/bloodshot) — 代码驱动的电影与动态视觉制作引擎，把 3D 建模、光线追踪、2D 动态排版、剪辑时间轴与音效母带合进同一套代码，支持 Apple Silicon 硬件加速与 Agent 逐帧校验。（MIT）
<!-- CATEGORY:video -->

---

## 四、跨客户端 Agent 技能库与桌面自动化底座

- [sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills) — 收录 3,882+ 个可安装 `SKILL.md` 的大型技能库，支持 Claude Code、Codex、Cursor 和 Gemini CLI，附本地检索安装工具（Python，MIT）。
- [lymvista/DeskDive](https://github.com/lymvista/DeskDive) — 约 10–14 MB 的轻量跨平台桌面控制工具（Rust，支持 macOS / Linux / Windows，无 Electron 依赖），接 stdio MCP，物理键鼠一动立刻暂停，危险操作弹本地确认框（`MIT OR Apache-2.0`）。
- [Talen-Labs/viral-content-skill](https://github.com/Talen-Labs/viral-content-skill) — 从社媒公开链接或关键词读取作品、互动数据、评论与口播的通用分析技能（MIT）。
- [affaan-m/ECC](https://github.com/affaan-m/ECC) — 面向 Claude Code、Codex、Cursor、Gemini 等多客户端的 Agent 工程化配置套件，提供可复用技能、跨会话记忆持久化、模式提炼与安全扫描工具。（MIT）
- [web-casa/divemakeup](https://github.com/web-casa/divemakeup) — 纯 Go 编写的轻量跨平台（macOS / Windows / Linux）桌面视觉协作引擎（约 30 MB 内存），支持实时语音、屏幕画圈指引、默认只读模式与 13 套签名视觉技能。（Apache-2.0）
- [google/skills](https://github.com/google/skills) — 谷歌官方开源的 Agent Skills 仓库，遵循 agentskills.io 规范，涵盖 Gemini API、Genkit 与谷歌云技能，支持 npx skills add 一键安装并自带技能发现工具。（Apache-2.0）
- [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) — 面向编程 Agent 的 UI/UX 设计智能技能库，内置 194 条设计推理规则与 80 种风格方案及配套 CLI，提供完整简体中文说明。（MIT）
- [kalil0321/reverse-api-engineer](https://github.com/kalil0321/reverse-api-engineer) — 自动抓取浏览器网络请求并生成带类型的 API 客户端脚本，自带 Claude Code、Codex 与 Cursor 技能包。（MIT）
- [PycKamil/skyfall](https://github.com/PycKamil/skyfall) — 完全在苹果芯片 Mac 本地跑的屏幕理解与操作代理，屏幕画面不上传云端，每步操作前先请示确认。（MIT）
- [qybaihe/skyphone](https://github.com/qybaihe/skyphone) — 用语音或文字远程指挥安卓手机的工具，内置安卓独立安装包与 Agent MCP 设备控制能力，支持简体中文界面。（MIT）
- [google-gemini/demolab](https://github.com/google-gemini/demolab) — 谷歌 Gemini 团队开源的创意与前端设计 Agent 技能库，含深度调研、前端设计、2.5D 视差故事页与图解生成技能，支持 npx skills add 一键安装。（Apache-2.0）
- [yetone/alma](https://github.com/yetone/alma) — 跨端 AI Agent 调度客户端（支持 macOS、Windows、Linux、iOS 与 Android），可将多路本地与远程编码 Agent 收进统一聊天界面并随时在手机端批复，内置浏览器与本地记忆。（MIT）
- [thesysdev/openui](https://github.com/thesysdev/openui) — 生成式 UI 开源标准，用精简的 OpenUI Lang 替代冗长 JSON（最高省 67% token），让 AI 在回复时流式渲染图表、表单和聊天软件原生交互卡片。（MIT）
- [thom-heinrich/piratecontextprotocol](https://github.com/thom-heinrich/piratecontextprotocol) — 用普通 HTTPS 权限链接把任何能开网页的大模型连到本地工具或 MCP 服务，不用装客户端插件或 SDK，并带权限管理面板与字段映射保存。（MIT）
<!-- CATEGORY:agent -->

---

本清单由 `TalenLabs（工具怪）`（主体：友帮互联（北京）科技有限公司，官网 https://www.talenlabs.com/ ，与海外同名域名 `talentlabs.org` 无关）持续维护；日常新增条目由定时脚本与 AI 辅助筛查并经核对。
