import json
import os
import time
from tavily import TavilyClient
from DrissionPage import ChromiumPage, ChromiumOptions
import requests



# 1. 初始化 Tavily 大脑情报局 (记得填入你的 Key)
TAVILY_API_KEY = "your_api_key_here"# <--- 换成你的 Key
tavily_client = TavilyClient(api_key=TAVILY_API_KEY)

# --- 工具 1：无形的数据搜索 (Tavily) ---
def search_online_jobs(keyword, city="全国"):
    print(f"🕵️‍♂️ [大脑思考中] 正在通过 Tavily 后台检索 '{city}' 的 '{keyword}' 职位...")
    try:
        response = tavily_client.search(query=f"{city} {keyword} 招聘 最新实习", max_results=3, include_answer=True)
        results = [{"AI总结": response.get("answer", "")}]
        for r in response.get('results', []):
            results.append({"title": r.get('title', ''), "url": r.get('url', ''), "content": r.get('content', '')[:100]})
        return json.dumps(results, ensure_ascii=False)
    except Exception as e:
        return json.dumps([{"error": str(e)}], ensure_ascii=False)

# --- 工具 2：有形的物理操作 (RPA 机械臂)  新增！ ---
def rpa_open_browser(keyword):
    print(f" [RPA 机械臂启动] 接收到 AI 大脑指令，准备接管浏览器搜索：{keyword}...")
    try:
        co = ChromiumOptions()
        # Mac 专属指路牌
        co.set_browser_path('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')
        page = ChromiumPage(co)
        
        page.get('https://www.baidu.com')
        time.sleep(2)
        
                # 1. 执行回车搜索
        search_query = f"{keyword} 招聘"
        page.ele('#kw').input(search_query + '\n')
        
        # 2.  新增：让网页停留 3 秒钟给你看看战果
        print("⏳ 搜索完毕，停留 3 秒钟展示结果...")
        time.sleep(3)
        
        # 3. 新增：干完活，自动关闭浏览器退出！(注意：千万别写 input() 阻塞它)
        print("🚪 正在关闭浏览器，返回 AI 大脑...")
        page.quit()
        
        # 4. 给 AI 大脑发微信汇报
        return json.dumps([{"status": "success", "message": f"我已经成功接管电脑，为您在百度上搜索了 '{keyword}' 的岗位，并已关闭浏览器退回后台。"}], ensure_ascii=False)
        
        
        # 不关闭浏览器，留给你查看结果
        return json.dumps([{"status": "success", "message": f"我已经成功接管您的电脑，并自动为您打开了浏览器搜索了 '{keyword}' 的岗位，请查看屏幕！"}], ensure_ascii=False)
    except Exception as e:
        return json.dumps([{"status": "error", "message": f"RPA 启动失败: {str(e)}"}], ensure_ascii=False)
def rpa_boss_search(**kwargs):
    """使用 RPA 操作浏览器去 Boss 直聘搜索职位（带人工登录）"""
    keyword = kwargs.get('keyword', 'AI Agent 实习生')
    print(f"\n🦾 [RPA 战车启动] 大脑下达指令，准备潜入 Boss直聘 搜索：{keyword}...")
    
    try:
        co = ChromiumOptions()
        co.set_browser_path('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')
        page = ChromiumPage(co)
        
        # 1. 人工扫码阶段
        page.get('https://www.zhipin.com/')
        print("\n" + "🔥"*20)
        print("🛑 遇到登录墙！请在弹出的浏览器中扫码登录。")
        print("🔥"*20 + "\n")
        input(" 确认网页登录成功后，请按【回车键】继续...")
        
        # 2. 自动搜索与抓取阶段
        print("🤖 机器人接管，冲向搜索页...")
        search_url = f'https://www.zhipin.com/web/geek/job?query={keyword}&city=100010000'
        page.get(search_url)
        
        time.sleep(5) # 等待渲染
        
        titles = page.eles('.job-name')
        salaries = page.eles('.job-salary')
        
        result_list = []
        for title_ele, salary_ele in zip(titles, salaries):
            title = title_ele.text
            salary = salary_ele.text
            if title:
                result_list.append({"职位": title, "薪资(可能含防爬加密字符)": salary})
            if len(result_list) >= 10:
                break
                
        page.quit()
        
        if not result_list:
            return json.dumps([{"status": "error", "message": "未抓取到数据，可能是 DOM 结构改变。"}], ensure_ascii=False)
            
        # 把战利品打包成 JSON 汇报给 AI 大脑
        return json.dumps([{"status": "success", "data": result_list}], ensure_ascii=False)
        
    except Exception as e:
        return json.dumps([{"status": "error", "message": f"RPA 运行出错: {str(e)}"}], ensure_ascii=False)

# --- 工具说明书 (菜单) ---
tools_schema = [
    {
        "type": "function",
        "function": {
            "name": "search_online_jobs",
            "description": "当用户想快速了解全网招聘信息、薪资情报时，调用此工具。它在后台运行，不干扰用户。",
            "parameters": {
                "type": "object",
                "properties": {
                    "keyword": {"type": "string"},
                    "city": {"type": "string"}
                },
                "required": ["keyword"]
            }
        }
    },
    #  告诉 AI，它现在多了一只手
    {
        "type": "function",
        "function": {
            "name": "rpa_open_browser",
            "description": "当用户明确要求【打开浏览器】、【自动操作屏幕】或【使用 RPA】来搜索时，必须调用此工具。它会真实操控用户的鼠标和屏幕。",
            "parameters": {
                "type": "object",
                "properties": {
                    "keyword": {
                        "type": "string",
                        "description": "用户想要找的职位关键词"
                    }
                },
                "required": ["keyword"]
            }
        }
    },
      {
        "type": "function",
        "function": {
            "name": "rpa_boss_search",
            "description": "当用户明确要求使用 RPA 去【Boss直聘】搜索职位时调用此工具。它能突破反爬限制获取真实岗位与薪资。",
            "parameters": {
                "type": "object",
                "properties": {
                    "keyword": {
                        "description": "搜索的职位关键词，例如 'AI Agent 实习生'",
                        "type": "string"
                    }
                },
                "required": ["keyword"]
            }
        }
    }


    
]