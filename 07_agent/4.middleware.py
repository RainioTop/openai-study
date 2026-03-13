from langchain.agents import create_agent
from langchain.agents.middleware import ModelCallLimitMiddleware

from base_client import get_langchain_llm
from base_tool import search_web_for_info_tool

# gpt-5.1 效果较好， 更换为 mimo-v2-flash 易因推理步骤多触发调用次数超限
model = get_langchain_llm("gpt-5.1")

agent = create_agent(
    model=model,
    tools=[search_web_for_info_tool],
    middleware=[
        ModelCallLimitMiddleware(
            # 1. 线程级限制：防止整个会话/请求周期内无限调用
            # 设置为 10：通常一个完整的复杂任务 10 次模型调用足够解决
            thread_limit=10,

            # 2. 单次运行限制：防止单轮 Agent 执行陷入死循环
            # 设置为 5：Self-Ask/ReAct 类任务一般 3-5 步推理就能出结果
            run_limit=5,

            # 3. 退出行为：触及时的处理策略
            # "end"：优雅终止，尝试返回已有结果，避免浪费资源或账单爆炸
            exit_behavior="end"
        )
    ],
    debug=True
)

result = agent.invoke({
    "messages": [
        {"role": "system", "content": "请用最简洁的语言直接回答，无需额外解释。"},
        {"role": "user", "content": "以玫瑰作为国花的国家，它的首都是哪里？"}
    ]
})
"""
[values] {'messages': [SystemMessage(content='请用最简洁的语言直接回答，无需额外解释。', additional_kwargs={}, response_metadata={}, id='4757bdb2-93bf-4d39-bf44-5d60a89a45c6'), HumanMessage(content='以玫瑰作为国花的国家，它的首都是哪里？', additional_kwargs={}, response_metadata={}, id='1db41ebe-bcfc-4259-a4f6-b004422fde0f')]}
[updates] {'ModelCallLimitMiddleware.before_model': None}
[updates] {'model': {'messages': [AIMessage(content='', additional_kwargs={'refusal': None}, response_metadata={'token_usage': {'completion_tokens': 37, 'prompt_tokens': 175, 'total_tokens': 212, 'completion_tokens_details': {'accepted_prediction_tokens': 0, 'audio_tokens': 0, 'reasoning_tokens': 0, 'rejected_prediction_tokens': 0}, 'prompt_tokens_details': {'audio_tokens': 0, 'cached_tokens': 0}}, 'model_provider': 'openai', 'model_name': 'gpt-5.1', 'system_fingerprint': None, 'id': 'chatcmpl-DH4zFofYNP28c1KsUgsdJnDrT2ps7', 'finish_reason': 'tool_calls', 'logprobs': None}, id='lc_run--019cccd6-3adf-7533-a338-3c8666a1774a-0', tool_calls=[{'name': 'search_web_for_info_tool', 'args': {'search_key': '玫瑰 国花 国家 列表'}, 'id': 'call_B82eXPBmdawuwbUh4jS8j2K0', 'type': 'tool_call'}], invalid_tool_calls=[], usage_metadata={'input_tokens': 175, 'output_tokens': 37, 'total_tokens': 212, 'input_token_details': {'audio': 0, 'cache_read': 0}, 'output_token_details': {'audio': 0, 'reasoning': 0}})]}}
[values] {'messages': [SystemMessage(content='请用最简洁的语言直接回答，无需额外解释。', additional_kwargs={}, response_metadata={}, id='4757bdb2-93bf-4d39-bf44-5d60a89a45c6'), HumanMessage(content='以玫瑰作为国花的国家，它的首都是哪里？', additional_kwargs={}, response_metadata={}, id='1db41ebe-bcfc-4259-a4f6-b004422fde0f'), AIMessage(content='', additional_kwargs={'refusal': None}, response_metadata={'token_usage': {'completion_tokens': 37, 'prompt_tokens': 175, 'total_tokens': 212, 'completion_tokens_details': {'accepted_prediction_tokens': 0, 'audio_tokens': 0, 'reasoning_tokens': 0, 'rejected_prediction_tokens': 0}, 'prompt_tokens_details': {'audio_tokens': 0, 'cached_tokens': 0}}, 'model_provider': 'openai', 'model_name': 'gpt-5.1', 'system_fingerprint': None, 'id': 'chatcmpl-DH4zFofYNP28c1KsUgsdJnDrT2ps7', 'finish_reason': 'tool_calls', 'logprobs': None}, id='lc_run--019cccd6-3adf-7533-a338-3c8666a1774a-0', tool_calls=[{'name': 'search_web_for_info_tool', 'args': {'search_key': '玫瑰 国花 国家 列表'}, 'id': 'call_B82eXPBmdawuwbUh4jS8j2K0', 'type': 'tool_call'}], invalid_tool_calls=[], usage_metadata={'input_tokens': 175, 'output_tokens': 37, 'total_tokens': 212, 'input_token_details': {'audio': 0, 'cache_read': 0}, 'output_token_details': {'audio': 0, 'reasoning': 0}})]}
[updates] {'ModelCallLimitMiddleware.after_model': None}
[updates] {'tools': {'messages': [ToolMessage(content='世界各国国花\n世界各国国花\n中国---牡丹\n![](http://www.mhwmm.com/UploadFiles/201409/20140925173340414041.gif)\n英国－－-玫瑰\n![](http://www.mhwmm.com/UploadFiles/201409/20140925173337403740.gif)\n俄罗斯－－-向日葵\n![](http://www.mhwmm.com/UploadFiles/201409/2014092517330411411.gif)\n意大利－－雏菊\n![](http://www.mhwmm.com/UploadFiles/201409/20140925173377887788.gif)\n\n--------------------\n!\n[玫瑰](https://bkimg.cdn.bcebos.com/pic/b7003af33a87e95072bdcf631e385343fbf2b412?\nx-bce-process=image/format,f_auto/resize,m_lfit,limit_1,w_440)\n|\n●博茨瓦纳●保加利亚●布基纳法索●捷克共和国●厄瓜多尔●伊朗●伊拉克●卢森堡●马尔代夫●美国●多哥●斯洛伐克●土库曼斯坦| 玫瑰（Rosa\n\n--------------------\n玫瑰是许多国家的国花，如英国、美国、保加利亚、罗马尼亚、西班牙等，被誉为国花之首。玫瑰属于蔷薇科蔷薇属，有多个物种，常见如杏、桃、苹果等也属此科。玫瑰分为野生和园林两类，野生玫瑰分布广泛，易培育新品种，园林玫瑰多见于欧洲。保加利亚以玫瑰为国花，被称为“玫瑰之国”，其玫瑰香气浓郁，是玫瑰油优质原料。保加利亚有玫瑰谷，是玫瑰油主要产地，每年6月举办玫瑰节，庆祝玫瑰文化。\n\n--------------------\n', name='search_web_for_info_tool', id='28182e92-5c01-475e-8328-c65464e37f01', tool_call_id='call_B82eXPBmdawuwbUh4jS8j2K0')]}}
[values] {'messages': [SystemMessage(content='请用最简洁的语言直接回答，无需额外解释。', additional_kwargs={}, response_metadata={}, id='4757bdb2-93bf-4d39-bf44-5d60a89a45c6'), HumanMessage(content='以玫瑰作为国花的国家，它的首都是哪里？', additional_kwargs={}, response_metadata={}, id='1db41ebe-bcfc-4259-a4f6-b004422fde0f'), AIMessage(content='', additional_kwargs={'refusal': None}, response_metadata={'token_usage': {'completion_tokens': 37, 'prompt_tokens': 175, 'total_tokens': 212, 'completion_tokens_details': {'accepted_prediction_tokens': 0, 'audio_tokens': 0, 'reasoning_tokens': 0, 'rejected_prediction_tokens': 0}, 'prompt_tokens_details': {'audio_tokens': 0, 'cached_tokens': 0}}, 'model_provider': 'openai', 'model_name': 'gpt-5.1', 'system_fingerprint': None, 'id': 'chatcmpl-DH4zFofYNP28c1KsUgsdJnDrT2ps7', 'finish_reason': 'tool_calls', 'logprobs': None}, id='lc_run--019cccd6-3adf-7533-a338-3c8666a1774a-0', tool_calls=[{'name': 'search_web_for_info_tool', 'args': {'search_key': '玫瑰 国花 国家 列表'}, 'id': 'call_B82eXPBmdawuwbUh4jS8j2K0', 'type': 'tool_call'}], invalid_tool_calls=[], usage_metadata={'input_tokens': 175, 'output_tokens': 37, 'total_tokens': 212, 'input_token_details': {'audio': 0, 'cache_read': 0}, 'output_token_details': {'audio': 0, 'reasoning': 0}}), ToolMessage(content='世界各国国花\n世界各国国花\n中国---牡丹\n![](http://www.mhwmm.com/UploadFiles/201409/20140925173340414041.gif)\n英国－－-玫瑰\n![](http://www.mhwmm.com/UploadFiles/201409/20140925173337403740.gif)\n俄罗斯－－-向日葵\n![](http://www.mhwmm.com/UploadFiles/201409/2014092517330411411.gif)\n意大利－－雏菊\n![](http://www.mhwmm.com/UploadFiles/201409/20140925173377887788.gif)\n\n--------------------\n!\n[玫瑰](https://bkimg.cdn.bcebos.com/pic/b7003af33a87e95072bdcf631e385343fbf2b412?\nx-bce-process=image/format,f_auto/resize,m_lfit,limit_1,w_440)\n|\n●博茨瓦纳●保加利亚●布基纳法索●捷克共和国●厄瓜多尔●伊朗●伊拉克●卢森堡●马尔代夫●美国●多哥●斯洛伐克●土库曼斯坦| 玫瑰（Rosa\n\n--------------------\n玫瑰是许多国家的国花，如英国、美国、保加利亚、罗马尼亚、西班牙等，被誉为国花之首。玫瑰属于蔷薇科蔷薇属，有多个物种，常见如杏、桃、苹果等也属此科。玫瑰分为野生和园林两类，野生玫瑰分布广泛，易培育新品种，园林玫瑰多见于欧洲。保加利亚以玫瑰为国花，被称为“玫瑰之国”，其玫瑰香气浓郁，是玫瑰油优质原料。保加利亚有玫瑰谷，是玫瑰油主要产地，每年6月举办玫瑰节，庆祝玫瑰文化。\n\n--------------------\n', name='search_web_for_info_tool', id='28182e92-5c01-475e-8328-c65464e37f01', tool_call_id='call_B82eXPBmdawuwbUh4jS8j2K0')]}
[updates] {'ModelCallLimitMiddleware.before_model': None}
[updates] {'model': {'messages': [AIMessage(content='以玫瑰为国花的国家及其首都包括（列出主要常见的一些）：\n\n- 英国：伦敦  \n- 美国：华盛顿哥伦比亚特区（华盛顿D.C.）  \n- 保加利亚：索非亚  \n- 博茨瓦纳：哈博罗内  \n- 布基纳法索：瓦加杜古  \n- 捷克共和国：布拉格  \n- 厄瓜多尔：基多  \n- 伊朗：德黑兰  \n- 伊拉克：巴格达  \n- 卢森堡：卢森堡市  \n- 马尔代夫：马累  \n- 多哥：洛美  \n- 斯洛伐克：布拉迪斯拉发  \n- 土库曼斯坦：阿什哈巴德', additional_kwargs={'refusal': None}, response_metadata={'token_usage': {'completion_tokens': 183, 'prompt_tokens': 695, 'total_tokens': 878, 'completion_tokens_details': {'accepted_prediction_tokens': 0, 'audio_tokens': 0, 'reasoning_tokens': 0, 'rejected_prediction_tokens': 0}, 'prompt_tokens_details': {'audio_tokens': 0, 'cached_tokens': 0}}, 'model_provider': 'openai', 'model_name': 'gpt-5.1', 'system_fingerprint': None, 'id': 'chatcmpl-DH4zOur77amz8eIONDyoEcS7Vu0Dj', 'finish_reason': 'stop', 'logprobs': None}, id='lc_run--019cccd6-5f61-7603-88b3-cc82575108bc-0', tool_calls=[], invalid_tool_calls=[], usage_metadata={'input_tokens': 695, 'output_tokens': 183, 'total_tokens': 878, 'input_token_details': {'audio': 0, 'cache_read': 0}, 'output_token_details': {'audio': 0, 'reasoning': 0}})]}}
[values] {'messages': [SystemMessage(content='请用最简洁的语言直接回答，无需额外解释。', additional_kwargs={}, response_metadata={}, id='4757bdb2-93bf-4d39-bf44-5d60a89a45c6'), HumanMessage(content='以玫瑰作为国花的国家，它的首都是哪里？', additional_kwargs={}, response_metadata={}, id='1db41ebe-bcfc-4259-a4f6-b004422fde0f'), AIMessage(content='', additional_kwargs={'refusal': None}, response_metadata={'token_usage': {'completion_tokens': 37, 'prompt_tokens': 175, 'total_tokens': 212, 'completion_tokens_details': {'accepted_prediction_tokens': 0, 'audio_tokens': 0, 'reasoning_tokens': 0, 'rejected_prediction_tokens': 0}, 'prompt_tokens_details': {'audio_tokens': 0, 'cached_tokens': 0}}, 'model_provider': 'openai', 'model_name': 'gpt-5.1', 'system_fingerprint': None, 'id': 'chatcmpl-DH4zFofYNP28c1KsUgsdJnDrT2ps7', 'finish_reason': 'tool_calls', 'logprobs': None}, id='lc_run--019cccd6-3adf-7533-a338-3c8666a1774a-0', tool_calls=[{'name': 'search_web_for_info_tool', 'args': {'search_key': '玫瑰 国花 国家 列表'}, 'id': 'call_B82eXPBmdawuwbUh4jS8j2K0', 'type': 'tool_call'}], invalid_tool_calls=[], usage_metadata={'input_tokens': 175, 'output_tokens': 37, 'total_tokens': 212, 'input_token_details': {'audio': 0, 'cache_read': 0}, 'output_token_details': {'audio': 0, 'reasoning': 0}}), ToolMessage(content='世界各国国花\n世界各国国花\n中国---牡丹\n![](http://www.mhwmm.com/UploadFiles/201409/20140925173340414041.gif)\n英国－－-玫瑰\n![](http://www.mhwmm.com/UploadFiles/201409/20140925173337403740.gif)\n俄罗斯－－-向日葵\n![](http://www.mhwmm.com/UploadFiles/201409/2014092517330411411.gif)\n意大利－－雏菊\n![](http://www.mhwmm.com/UploadFiles/201409/20140925173377887788.gif)\n\n--------------------\n!\n[玫瑰](https://bkimg.cdn.bcebos.com/pic/b7003af33a87e95072bdcf631e385343fbf2b412?\nx-bce-process=image/format,f_auto/resize,m_lfit,limit_1,w_440)\n|\n●博茨瓦纳●保加利亚●布基纳法索●捷克共和国●厄瓜多尔●伊朗●伊拉克●卢森堡●马尔代夫●美国●多哥●斯洛伐克●土库曼斯坦| 玫瑰（Rosa\n\n--------------------\n玫瑰是许多国家的国花，如英国、美国、保加利亚、罗马尼亚、西班牙等，被誉为国花之首。玫瑰属于蔷薇科蔷薇属，有多个物种，常见如杏、桃、苹果等也属此科。玫瑰分为野生和园林两类，野生玫瑰分布广泛，易培育新品种，园林玫瑰多见于欧洲。保加利亚以玫瑰为国花，被称为“玫瑰之国”，其玫瑰香气浓郁，是玫瑰油优质原料。保加利亚有玫瑰谷，是玫瑰油主要产地，每年6月举办玫瑰节，庆祝玫瑰文化。\n\n--------------------\n', name='search_web_for_info_tool', id='28182e92-5c01-475e-8328-c65464e37f01', tool_call_id='call_B82eXPBmdawuwbUh4jS8j2K0'), AIMessage(content='以玫瑰为国花的国家及其首都包括（列出主要常见的一些）：\n\n- 英国：伦敦  \n- 美国：华盛顿哥伦比亚特区（华盛顿D.C.）  \n- 保加利亚：索非亚  \n- 博茨瓦纳：哈博罗内  \n- 布基纳法索：瓦加杜古  \n- 捷克共和国：布拉格  \n- 厄瓜多尔：基多  \n- 伊朗：德黑兰  \n- 伊拉克：巴格达  \n- 卢森堡：卢森堡市  \n- 马尔代夫：马累  \n- 多哥：洛美  \n- 斯洛伐克：布拉迪斯拉发  \n- 土库曼斯坦：阿什哈巴德', additional_kwargs={'refusal': None}, response_metadata={'token_usage': {'completion_tokens': 183, 'prompt_tokens': 695, 'total_tokens': 878, 'completion_tokens_details': {'accepted_prediction_tokens': 0, 'audio_tokens': 0, 'reasoning_tokens': 0, 'rejected_prediction_tokens': 0}, 'prompt_tokens_details': {'audio_tokens': 0, 'cached_tokens': 0}}, 'model_provider': 'openai', 'model_name': 'gpt-5.1', 'system_fingerprint': None, 'id': 'chatcmpl-DH4zOur77amz8eIONDyoEcS7Vu0Dj', 'finish_reason': 'stop', 'logprobs': None}, id='lc_run--019cccd6-5f61-7603-88b3-cc82575108bc-0', tool_calls=[], invalid_tool_calls=[], usage_metadata={'input_tokens': 695, 'output_tokens': 183, 'total_tokens': 878, 'input_token_details': {'audio': 0, 'cache_read': 0}, 'output_token_details': {'audio': 0, 'reasoning': 0}})]}
[updates] {'ModelCallLimitMiddleware.after_model': None}
"""

print(result['messages'][-1].content)
"""
以玫瑰为国花的国家及其首都包括（列出主要常见的一些）：

- 英国：伦敦  
- 美国：华盛顿哥伦比亚特区（华盛顿D.C.）  
- 保加利亚：索非亚  
- 博茨瓦纳：哈博罗内  
- 布基纳法索：瓦加杜古  
- 捷克共和国：布拉格  
- 厄瓜多尔：基多  
- 伊朗：德黑兰  
- 伊拉克：巴格达  
- 卢森堡：卢森堡市  
- 马尔代夫：马累  
- 多哥：洛美  
- 斯洛伐克：布拉迪斯拉发  
- 土库曼斯坦：阿什哈巴德
"""
