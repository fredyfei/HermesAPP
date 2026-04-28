# Hermes Web Server

一个轻量级、可公网访问的 Web 服务器，基于 Node.js + Express 构建。

## 功能特性

- 🌐 默认绑定 `0.0.0.0`，支持局域网/公网访问
- 📡 RESTful API（健康检查、服务器信息、回显测试）
- 🎨 内置美观的状态展示页面
- ⚡ 零配置快速启动

## 快速开始

```bash
# 安装依赖
npm install

# 启动服务器
npm start
```

服务器默认在 `http://0.0.0.0:3000` 启动。

## 环境变量

| 变量 | 默认值 | 说明 |
|------|--------|------|
| `PORT` | `3000` | 监听端口 |
| `HOST` | `0.0.0.0` | 绑定地址（设为 0.0.0.0 允许外部访问） |

## API 接口

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | `/api` | 健康检查，返回运行状态 |
| GET | `/api/info` | 服务器系统信息 |
| POST | `/api/echo` | 回显请求体内容 |

## 公网访问方式

### 1. Cloudflare Tunnel（推荐）
```bash
npx cloudflared tunnel --url http://localhost:3000
```

### 2. ngrok
```bash
ngrok http 3000
```

### 3. 路由器端口转发
将路由器的 3000 端口转发到运行服务器的内网 IP:3000，然后通过公网 IP 访问。

## 项目结构

```
HermesAPP/
├── server.js          # 主服务器入口
├── package.json       # 项目配置
├── public/
│   └── index.html     # 前端状态页
└── README.md
```

## 许可证

MIT
