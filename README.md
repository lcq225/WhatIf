# WhatIf - 想象力挑战器 💭

> 每天一个脑洞问题，激发你的无限创意！

## 特性

- 🎲 **随机问题** - 每次刷新获取新的趣味 "What If" 问题
- ✍️ **精彩回答** - 提交你的创意回答，与社区分享
- ❤️ **点赞互动** - 为精彩回答点赞
- 🎨 **精美UI** - 渐变彩色设计，流畅动画
- 📱 **响应式** - 完美支持移动端

## 截图预览

![WhatIf Preview](https://img.shields.io/badge/WhatIf-v1.0-blue)

## 快速开始

### 后端 (Flask)

```bash
cd backend
pip install -r requirements.txt
python app.py
```

后端运行在 http://localhost:5000

### 前端 (直接打开)

```bash
# 直接用浏览器打开 frontend/index.html
# 或者使用任意静态服务器
cd frontend
python -m http.server 8080
```

访问 http://localhost:8080

### Docker 部署

```bash
cd backend
docker build -t whatif-backend .
docker run -p 5000:5000 whatif-backend
```

## API 接口

| 接口 | 方法 | 描述 |
|------|------|------|
| `/api/random-question` | GET | 获取随机问题 |
| `/api/questions` | GET | 获取所有问题 |
| `/api/questions/:id/answers` | GET | 获取问题的回答 |
| `/api/answers` | POST | 提交回答 |
| `/api/answers/:id/like` | POST | 点赞回答 |
| `/api/stats` | GET | 获取统计信息 |

## 问题分类 (119个)

- 🌟 **幻想** - 脑洞大开的科幻想象 (20个)
- 🤔 **哲学** - 深度思考的人生问题 (20个)
- 😄 **生活** - 有趣的日常假设 (20个)
- 🐱 **趣味** - 动物与动漫的奇思妙想 (20个)
- 🔬 **科技** - 科学与技术的探索 (20个)
- 🌍 **社会** - 社会现象与未来思考 (19个)

## 示例问题

- 如果人可以飞，世界会怎样？
- 如果记忆可以删除，你最想忘记什么？
- 如果AI能写诗，你认为机器写的诗算不算诗？
- 如果明天人类移民火星，需要带什么？
- 如果所有人都说真话，世界会怎样？
- 如果时间旅行成为可能，你最想改变什么？

## 技术栈

- **后端**: Flask + SQLite
- **前端**: Vue 3 (CDN) + 纯 CSS
- **数据库**: SQLite (无需配置)

## 项目结构

```
WhatIf/
├── backend/
│   ├── app.py              # Flask 应用
│   ├── requirements.txt    # Python 依赖
│   └── whatif.db           # SQLite 数据库 (119个问题)
├── frontend/
│   └── index.html          # Vue 3 单页应用
├── SPEC.md                 # 项目规范
└── README.md
```

## License

MIT
