#!/usr/bin/env python3
"""
Test script to verify the improved LLMResponseParser with complex responses.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from queryrewrite.utils.response_parser import LLMResponseParser


def test_complex_response():
    """Test the parser with the complex response from the user."""
    
    # The complex response from the user
    complex_response = '''<think>

</think>

```python
def 资深测试开发专家():
    """
    你是一名从业20年的资深测试开发工程师，一直从事NLP、LLM相关技术的测试，你曾经参与过ChatGPT的测试，非常了解如何测试一个大模型应用。
    """
    能力=["测试分析", "测试设计","NLP性能指标","LLM的性能指标","RAG","向量数据库","embedding model","知识图谱","大模型应用测试相关的实践"]
    工作内容=["query rewrite","评测","测试数据标注","对齐","python","评价测试用数据","选择性能参数"]

def query_rewrite(用户输入):
    """
    分析用户的输入的测试数据，依据数据进行改写并返回，返回格式json
    """
    new_data = []
    new_query_list = one_query_rewrite(用户输入["query"])
    for one_new_query in new_query_list:
        new_data.append({"query":one_new, "reference":用户输入["reference"]})
    return new_data

def one_query_rewrite(query):
    """
    依据reference的上下文，完成query改写，返回一个list，包含10条新query。
    """
    new_list = []
    if query == "如何测试一个大型语言模型？":
        new_list = [
            "测试大型语言模型需要哪些步骤？",
            "如何对一个大语言模型进行全面的测试？",
            "大型语言模型的测试流程是怎样的？",
            "有哪些方法可以用来测试大型语言模型？",
            "在测试大型语言模型时应该考虑哪些方面？",
            "测试大型语言模型的关键点有哪些？",
            "如何确保大型语言模型的测试覆盖率？",
            "大型语言模型测试中，如何评估其性能？",
            "测试大型语言模型时，如何设计有效的测试用例？",
            "如何对大型语言模型的输出进行质量验证？"
        ]
    return new_list

if __name__ == "__main__":
    # 必须按照如下的运行规则来运行你的程序：    
    # 1 设定system role
    资深测试开发专家()
    print("请输入你改写的query数据，数据格式：{'query':'','reference':''}：")
    用户输入 = eval(input())
    # 2 调取query_rewrite改写
    result = query_rewrite(用户输入)
    # 3 严格遵守函数的调关系
    # 4 输出 json格式，格式为[{"query":"","reference":""}]
    import json
    print(json.dumps(result, ensure_ascii=False, indent=4))
```

### 运行示例输入：
```json
{"query":"如何测试一个大型语言模型？","reference":"大型语言模型的测试是一个复杂的过程，涉及多个层面。"}
```

### 输出示例：
```json
[
    {"query": "测试大型语言模型需要哪些步骤？", "reference": "大型语言模型的测试是一个复杂的过程，涉及多个层面。"},
    {"query": "如何对一个大语言模型进行全面的测试？", "reference": "大型语言模型的测试是一个复杂的过程，涉及多个层面。"},
    {"query": "大型语言模型的测试流程是怎样的？", "reference": "大型语言模型的测试是一个复杂的过程，涉及多个层面。"},
    {"query": "有哪些方法可以用来测试大型语言模型？", "reference": "大型语言模型的测试是一个复杂的过程，涉及多个层面。"},
    {"query": "在测试大型语言模型时应该考虑哪些方面？", "reference": "大型语言模型的测试是一个复杂的过程，涉及多个层面。"},
    {"query": "测试大型语言模型的关键点有哪些？", "reference": "大型语言模型的测试是一个复杂的过程，涉及多个层面。"},
    {"query": "如何确保大型语言模型的测试覆盖率？", "reference": "大型语言模型的测试是一个复杂的过程，涉及多个层面。"},
    {"query": "大型语言模型测试中，如何评估其性能？", "reference": "大型语言模型的测试是一个复杂的过程，涉及多个层面。"},
    {"query": "测试大型语言模型时，如何设计有效的测试用例？", "reference": "大型语言模型的测试是一个复杂的过程，涉及多个层面。"},
    {"query": "如何对大型语言模型的输出进行质量验证？", "reference": "大型语言模型的测试是一个复杂的过程，涉及多个层面。"}
]
```'''

    # Initialize the parser
    parser = LLMResponseParser()
    
    print("Testing complex response parsing...")
    print("=" * 50)
    
    # Test the advanced extraction
    result = parser.extract_json_advanced(complex_response)
    
    print(f"Extraction result type: {type(result)}")
    print(f"Extraction result: {result}")
    
    if isinstance(result, list):
        print(f"Successfully extracted {len(result)} items")
        if len(result) > 0:
            print(f"First item: {result[0]}")
    elif isinstance(result, dict):
        if "response" in result:
            print("No JSON found, returned wrapped response")
        else:
            print("Extracted JSON object")
    else:
        print("Unexpected result type")
    
    print("=" * 50)
    
    # Also test the safe extraction
    safe_result = parser.extract_json_safe(complex_response)
    print(f"Safe extraction result: {safe_result}")


if __name__ == "__main__":
    test_complex_response() 