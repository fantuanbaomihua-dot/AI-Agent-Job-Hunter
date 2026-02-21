import json
import os
from openai import OpenAI

from tools import search_online_jobs, rpa_open_browser, rpa_boss_search, tools_schema

# ---  配置 ---
os.environ["OPENAI_API_KEY"] = "your_api_key_here"
os.environ["OPENAI_BASE_URL"] = "https://open.bigmodel.cn/api/paas/v4/" 

client = OpenAI()

# ---  定义对话历史 ---
messages = [
    {
        "role": "system", 
        "content": """
        你是一个全能求职助手，也是一位高级智能体。
        你拥有多个工具：
        1. 'search_online_jobs': 后台静默查询互联网职位。
        2. 'rpa_open_browser': 控制物理浏览器去百度搜索。
        3. 'rpa_boss_search': 专属的 Boss 直聘突破工具，能抓取真实岗位与加密薪资。
        当用户明确要求使用 RPA 抓取 Boss 直聘数据时，请务必调用 'rpa_boss_search' 工具，并将返回的加密薪资如实汇报。你可以向用户解释这是网站的字体反爬虫机制。
        """
    }
]

def chat_loop():
    print("🤖 Agent 大脑已启动！输入 'quit' 退出。")
    
    while True:
        # 1. 获取用户输入
        user_input = input("\n👤 你: ")
        if user_input.lower() in ["quit", "exit"]:
            break
            
        messages.append({"role": "user", "content": user_input})
        
        #  第一轮思考 (First Turn)
        response = client.chat.completions.create(
            model="glm-4",
            messages=messages,
            tools=tools_schema, # 把菜单给 AI
        )
        
        msg = response.choices[0].message
        
        # 判断 AI 是否想调用工具
        if msg.tool_calls:
            print(f" AI 决定调用工具：{msg.tool_calls[0].function.name}")
            messages.append(msg)
            
            # 执行工具 (Action)
            for tool_call in msg.tool_calls:
                func_name = tool_call.function.name
                args = json.loads(tool_call.function.arguments)
                
             
                if func_name == "search_online_jobs":
                    result = search_online_jobs(**args)
                    print(f"情报检索完成。")
                    
                elif func_name == "rpa_open_browser":
                    result = rpa_open_browser(**args)
                    print(f" RPA 百度物理操作完成。")
                    
                # 🎯 新增：对接 Boss 直聘战车！
                elif func_name == "rpa_boss_search":
                    result = rpa_boss_search(**args)
                    print(f" RPA Boss直聘深度抓取完成。")
                
                else:
                    # 防止 AI 乱造工具名字导致的报错
                    result = json.dumps({"error": "未知的工具名称"})
                    
                # 记录工具执行结果
                messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "name": func_name,
                    "content": result
                })

            #  第二轮思考 (Second Turn)
            final_response = client.chat.completions.create(
                model="glm-4",
                messages=messages,
            )
            print(f"Agent:\n{final_response.choices[0].message.content}")
            messages.append(final_response.choices[0].message)
            
        else:
            # 如果 AI 觉得不需要用工具
            print(f"Agent:\n{msg.content}")
            messages.append(msg)

# --- 运行 ---
if __name__ == "__main__":
    chat_loop()
