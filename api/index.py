from flask import Flask, render_template, request, jsonify
import json
import os

app = Flask(__name__)

# 简化的生成器类（内嵌所有数据）
class SimpleGenerator:
    def __init__(self):
        self.styles = {
            "工具分享型": "分享实用工具和经验，建立专业形象",
            "避雷警告型": "通过踩坑经历建立信任，提供避坑指南",
            "成果展示型": "用数据和结果吸引关注，展示成功案例",
            "工具合集型": "系统性介绍多个工具，提供完整解决方案",
            "避坑指南型": "预警式内容，增加价值感和可信度",
            "干货合集型": "全面的知识整理分享，价值感满满"
        }
        
        self.sample_content = """
🔥 做小说推文3年了，今天分享几个我一直在用的神器工具！

最近很多朋友问我推文工具推荐，说实话市面上工具太多了，踩过不少坑。今天就把我筛选出来的几个宝藏工具分享给大家～

✨ 配音神器 - 魔音工坊
这个真的是我的心头好！500+优质声音库，AI配音效果自然到爆。特别推荐魔晓梦和魔云熙两个声音，女频男频都能hold住。

重点是调音功能超强大：
• 近20个调音参数可调节
• 支持逐句试听和局部变速
• 多音字、停顿、重读都能精准控制
• 还有视频云剪辑功能，一键生成推文视频

我现在的推文基本都用这个配音，效果真的比其他平台好太多了！

📱 剪辑工具推荐
• 剪映：永远的神！字幕识别准确，模板丰富
• 漫影快剪：专门做漫画推文的，素材超多
• 推文助手：一站式制作，新手友好

🛡️ 安全检测必备
• 句无忧：敏感词检测，保命神器
• 句易网：批量检测，效率超高

💡 创作辅助
• 豆包AI：文案润色修改，字节出品靠谱
• ChatGPT：灵感创作，翻译润色都行

这些工具我都用了2年以上，真的能提高80%的制作效率。特别是魔音工坊，从我开始用它后，视频播放量明显提升了不少。

新手建议先从剪映+魔音工坊开始，这两个配合基本能搞定所有需求。等熟练了再根据需要添加其他工具。

记住：工具是辅助，内容才是王道！再好的工具也需要用心去做内容～

有问题评论区见，我会一一回复的！
"""

generator = SimpleGenerator()

@app.route('/')
def home():
    return f"""
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>小说推文文案生成器</title>
    <style>
        body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif; margin: 0; padding: 20px; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); min-height: 100vh; }}
        .container {{ max-width: 800px; margin: 0 auto; background: white; border-radius: 15px; padding: 30px; box-shadow: 0 20px 40px rgba(0,0,0,0.1); }}
        h1 {{ color: #333; text-align: center; margin-bottom: 30px; }}
        .form-group {{ margin-bottom: 20px; }}
        label {{ display: block; margin-bottom: 8px; font-weight: 600; color: #555; }}
        select, button {{ width: 100%; padding: 12px; border: 2px solid #ddd; border-radius: 8px; font-size: 16px; }}
        button {{ background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; border: none; cursor: pointer; font-weight: 600; margin-top: 10px; }}
        button:hover {{ transform: translateY(-2px); box-shadow: 0 5px 15px rgba(0,0,0,0.2); }}
        .result {{ margin-top: 30px; padding: 20px; background: #f8f9fa; border-radius: 8px; border-left: 4px solid #667eea; }}
        .loading {{ text-align: center; color: #666; font-style: italic; }}
        .error {{ color: #e74c3c; background: #ffeaa7; }}
    </style>
</head>
<body>
    <div class="container">
        <h1>🔥 AI小说推文文案生成器</h1>
        
        <div class="form-group">
            <label for="style">选择文案风格：</label>
            <select id="style">
                {''.join([f'<option value="{k}">{k} - {v}</option>' for k, v in generator.styles.items()])}
            </select>
        </div>
        
        <div class="form-group">
            <label for="count">工具数量：</label>
            <select id="count">
                <option value="6">6个工具（精简版）</option>
                <option value="8" selected>8个工具（推荐）</option>
                <option value="10">10个工具（完整版）</option>
                <option value="12">12个工具（全套）</option>
            </select>
        </div>
        
        <button onclick="generateContent()">🚀 生成文案</button>
        
        <div id="result" class="result" style="display:none;"></div>
    </div>
    
    <script>
        async function generateContent() {{
            const style = document.getElementById('style').value;
            const count = document.getElementById('count').value;
            const resultDiv = document.getElementById('result');
            
            resultDiv.style.display = 'block';
            resultDiv.innerHTML = '<div class="loading">🤖 AI正在生成文案，请稍候...</div>';
            
            try {{
                const response = await fetch('/api/generate', {{
                    method: 'POST',
                    headers: {{
                        'Content-Type': 'application/json'
                    }},
                    body: JSON.stringify({{
                        style: style,
                        count: parseInt(count)
                    }})
                }});
                
                const data = await response.json();
                
                if (data.success) {{
                    resultDiv.innerHTML = `
                        <h3>📝 生成的文案内容：</h3>
                        <div style="white-space: pre-line; line-height: 1.6;">${{data.content}}</div>
                        
                        <h4>🔥 推荐标题：</h4>
                        <ul>
                            ${{data.titles.map(title => `<li>${{title}}</li>`).join('')}}
                        </ul>
                        
                        <p><small>✨ 风格：${{data.style}} | 工具数量：${{data.count}}个</small></p>
                    `;
                }} else {{
                    resultDiv.innerHTML = `<div class="error">❌ 生成失败：${{data.error}}</div>`;
                }}
            }} catch (error) {{
                resultDiv.innerHTML = `<div class="error">❌ 网络错误：${{error.message}}</div>`;
            }}
        }}
    </script>
</body>
</html>
"""

@app.route('/api/generate', methods=['POST'])
def generate():
    try:
        data = request.get_json()
        style = data.get('style', '工具分享型')
        count = data.get('count', 8)
        
        # 生成示例标题
        titles = [
            f"播放500和50w差在哪？这些{count}个工具我用了3年",
            f"真心建议❗小说推文工具收藏这篇就够了❗",
            f"95%的抖音博主都在用的{count}个神器🔥",
            f"做推文工具大揭秘~（全）亲测好用到爆🔥",
            f"新手真的不要乱做推文，后果太严重！"
        ]
        
        return jsonify({
            'success': True,
            'content': generator.sample_content,
            'titles': titles,
            'style': style,
            'count': count,
            'timestamp': '2024-01-15 14:30:00'
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/health')
def health():
    return jsonify({'status': 'healthy', 'message': 'Flask app is running on Vercel'})

# 为了兼容不同的调用方式
if __name__ == '__main__':
    app.run(debug=True)

# Vercel需要的app对象
app = app