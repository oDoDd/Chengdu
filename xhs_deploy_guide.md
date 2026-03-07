# 小红书 MCP 服务部署指南

## 当前状态
- ✅ Docker 已安装
- ✅ 配置文件已准备
- ❌ Docker 权限不足
- ❌ 服务未运行

## 解决方案（三选一）

### 方案1：添加用户到 Docker 组（推荐）

执行以下命令（需要管理员权限）：

```bash
# 1. 添加当前用户到 docker 组
sudo usermod -aG docker adm29968

# 2. 重新登录或重启
# 退出并重新登录，或重启系统

# 3. 验证权限
groups | grep docker
```

添加成功后，可以不使用 sudo 运行 docker：
```bash
docker compose -f /home/adm29968/.openclaw/workspace/docker-compose-xhs.yml up -d
```

### 方案2：使用 sudo 部署（临时方案）

在终端中手动运行：
```bash
cd /home/adm29968/.openclaw/workspace
sudo docker compose -f docker-compose-xhs.yml up -d
```

### 方案3：使用二进制方式部署（无需 Docker）

如果 Docker 权限问题难以解决，可以使用二进制方式。

但二进制方式需要：
- 本机安装 Chrome 或 Chromium

## 部署步骤（方案1或2）

### 步骤1：启动服务

```bash
cd /home/adm29968/.openclaw/workspace
docker compose -f docker-compose-xhs.yml up -d
```

### 步骤2：查看日志

```bash
docker compose -f /home/adm29968/.openclaw/workspace/docker-compose-xhs.yml logs -f
```

等待服务启动完成，看到类似以下信息表示成功：
```
xiaohongshu-mcp    | MCP server running on http://0.0.0.0:18060/mcp
```

### 步骤3：验证服务

```bash
curl http://localhost:18060/mcp
```

应该返回类似：
```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "error": {
    "code": -32600,
    "message": "Invalid Request"
  }
}
```

返回 405 错误是正常的，说明服务在运行（只接受 POST 请求）。

## 配置 MCP 连接

### 1. OpenClaw 配置

需要在 OpenClaw 配置文件中添加 MCP 服务器地址：

编辑 `~/.openclaw/openclaw.json`，添加 `mcpServers` 配置：

```json
{
  ...,
  "mcpServers": {
    "xiaohongshu": {
      "url": "http://localhost:18060/mcp"
    }
  }
}
```

### 2. 重启 OpenClaw Gateway

```bash
systemctl --user restart openclaw-gateway.service
```

### 3. 验证连接

在新的会话中测试：
- 调用 `check_login_status` 验证 MCP 工具可用
- 然后使用 `/xhs-login` 进行扫码登录

## 目录说明

部署后会在以下位置存储数据：
- `/home/adm29968/.openclaw/workspace/xhs-mcp-data/` - cookies 和登录状态
- `/home/adm29968/.openclaw/workspace/xhs-mcp-images/` - 发布图片的临时文件

## 故障排查

### 问题1：端口被占用
```bash
# 检查端口占用
sudo netstat -tuln | grep 18060

# 如果被占用，修改 docker-compose-xhs.yml 的端口映射
ports:
  - "18061:18060"  # 使用 18061
```

### 问题2：Docker 镜像拉取慢
切换到阿里云镜像源，编辑 docker-compose-xhs.yml：

```yaml
# 注释掉默认镜像
# image: xpzouying/xiaohongshu-mcp

# 使用阿里云镜像
image: crpi-hocnvtkomt7w9v8t.cn-beijing.personal.cr.aliyuncs.com/xpzouying/xiaohongshu-mcp
```

### 问题3：服务启动失败
查看日志排查：
```bash
docker compose -f /home/adm29968/.openclaw/workspace/docker-compose-xhs.yml logs
```

## 快速命令

```bash
# 进入工作目录
cd /home/adm29968/.openclaw/workspace

# 启动服务
docker compose -f docker-compose-xhs.yml up -d

# 停止服务
docker compose -f docker-compose-xhs.yml down

# 查看日志
docker compose -f docker-compose-xhs.yml logs -f

# 重启服务
docker compose -f docker-compose-xhs.yml restart
```

---

**下一步**：选择一个方案部署服务，然后通知我，我帮你完成登录配置！