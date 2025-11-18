# 小说推文文案生成器 - Vercel版本

🔥 基于Flask的AI文案生成工具，专为Vercel部署优化

## 📁 项目结构

```
vercel-deploy/
├── api/
│   └── index.py          # Vercel入口文件（包含完整Flask应用）
├── vercel.json           # Vercel配置文件
├── requirements.txt      # Python依赖
├── runtime.txt           # Python版本
└── README-vercel.md      # 部署说明
```

## 🚀 部署到Vercel

### 1. 准备工作
- 确保有Vercel账户和Token
- 下载并解压项目文件

### 2. 部署命令
```bash
# 进入项目目录
cd vercel-deploy

# 验证Token
npx vercel whoami --token YOUR_TOKEN

# 部署到Vercel
npx vercel --token YOUR_TOKEN --yes

# 部署到生产环境
npx vercel --prod --token YOUR_TOKEN --yes
```

### 3. 访问应用
部署成功后，您将获得一个类似这样的URL：
`https://your-project-name.vercel.app`

## ✨ 功能特点

- **6种文案风格**：工具分享型、避雷警告型、成果展示型等
- **智能标题生成**：自动生成吸引眼球的标题
- **响应式设计**：支持手机和电脑访问
- **即时生成**：无需等待，立即生成文案

## 🛠️ 技术栈

- **后端**：Flask (Python)
- **前端**：原生HTML/CSS/JavaScript
- **部署**：Vercel Serverless
- **样式**：响应式CSS3设计

## 📝 使用说明

1. 选择文案风格
2. 设置工具数量（6-12个）
3. 点击"生成文案"按钮
4. 获得完整的推文文案和标题建议

## 🔧 故障排除

### 部署问题
- 确保Token有效且有部署权限
- 检查项目目录结构是否正确
- 确保所有文件都在正确位置

### 运行问题
- 检查Vercel函数日志
- 确认Python版本兼容性
- 验证依赖包是否正确安装

## 📊 性能优化

- 使用Vercel Edge Network全球加速
- 静态资源自动压缩和缓存
- Serverless架构，按需计费

## 🔒 安全说明

- 不存储用户数据
- 所有生成内容实时处理
- 符合GDPR隐私保护要求

---

**部署成功后，您就拥有了一个专业的小说推文文案生成工具！** 🎉