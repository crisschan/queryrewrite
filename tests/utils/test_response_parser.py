import pytest
import json
from queryrewrite.utils.response_parser import LLMResponseParser


class TestLLMResponseParser:
    """Test cases for LLMResponseParser."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.parser = LLMResponseParser()
    
    def test_extract_json_with_valid_json(self):
        """Test extracting valid JSON from response."""
        response = 'Here is the result: {"queries": ["query1", "query2"], "score": 0.85}'
        result = self.parser.extract_json(response)
        
        assert isinstance(result, dict)
        assert "queries" in result
        assert "score" in result
        assert result["queries"] == ["query1", "query2"]
        assert result["score"] == 0.85
    
    def test_extract_json_with_json_array(self):
        """Test extracting JSON array from response."""
        response = 'The results are: [{"query": "test1"}, {"query": "test2"}]'
        result = self.parser.extract_json(response)
        
        assert isinstance(result, list)
        assert len(result) == 2
        assert result[0]["query"] == "test1"
        assert result[1]["query"] == "test2"
    
    def test_extract_json_with_no_json(self):
        """Test handling response with no JSON."""
        response = "This is a plain text response without any JSON."
        result = self.parser.extract_json(response)
        
        assert isinstance(result, dict)
        assert "response" in result
        assert result["response"] == response
    
    def test_extract_json_with_empty_response(self):
        """Test handling empty response."""
        result = self.parser.extract_json("")
        assert result == {"response": ""}
    
    def test_extract_json_with_none_response(self):
        """Test handling None response."""
        result = self.parser.extract_json(None)
        assert result == {"response": None}
    
    def test_extract_json_with_multiple_json_objects(self):
        """Test extracting the first valid JSON when multiple exist."""
        response = 'First: {"a": 1} Second: {"b": 2}'
        result = self.parser.extract_json(response)
        
        # Should return the first valid JSON found
        assert result == {"a": 1}
    
    def test_extract_json_safe_with_error(self):
        """Test safe extraction with error handling."""
        # Create a response that might cause issues
        response = "Invalid response"
        result = self.parser.extract_json_safe(response)
        
        assert isinstance(result, dict)
        assert "response" in result
    
    def test_is_valid_json(self):
        """Test JSON validation."""
        assert self.parser.is_valid_json('{"key": "value"}') == True
        assert self.parser.is_valid_json('[1, 2, 3]') == True
        assert self.parser.is_valid_json('invalid json') == False
        assert self.parser.is_valid_json('{"key": "value"') == False
    
    def test_extract_json_with_nested_json(self):
        """Test extracting nested JSON structures."""
        response = 'Complex result: {"data": {"items": [{"id": 1}, {"id": 2}], "meta": {"count": 2}}}'
        result = self.parser.extract_json(response)
        
        assert isinstance(result, dict)
        assert "data" in result
        assert "meta" in result
        assert len(result["data"]["items"]) == 2
        assert result["meta"]["count"] == 2
    
    def test_extract_json_from_complex_response(self):
        """Test extracting JSON from complex response with code blocks and tags."""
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
        
        result = self.parser.extract_json_advanced(complex_response)
        
        # Should extract the JSON array from the output example
        assert isinstance(result, list)
        assert len(result) == 10
        assert all("query" in item and "reference" in item for item in result)
        assert result[0]["query"] == "测试大型语言模型需要哪些步骤？"
    
    def test_extract_json_from_code_blocks(self):
        """Test extracting JSON from code blocks."""
        response = '''Here is the code:
```json
{"queries": ["query1", "query2"], "score": 0.85}
```
And some text.'''
        
        result = self.parser.extract_json_advanced(response)
        
        assert isinstance(result, dict)
        assert "queries" in result
        assert "score" in result
        assert result["queries"] == ["query1", "query2"]
        assert result["score"] == 0.85
    
    def test_extract_json_with_html_tags(self):
        """Test extracting JSON from response with HTML tags."""
        response = '<think>Some thinking</think>Here is the result: {"queries": ["query1", "query2"]}'
        
        result = self.parser.extract_json_advanced(response)
        
        assert isinstance(result, dict)
        assert "queries" in result
        assert result["queries"] == ["query1", "query2"] 