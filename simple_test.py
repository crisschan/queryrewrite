#!/usr/bin/env python3
"""
Simple test for LLMResponseParser functionality.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from queryrewrite.utils.response_parser import LLMResponseParser


def test_parser():
    """Test the LLMResponseParser with various scenarios."""
    
    parser = LLMResponseParser()
    
    print("Testing LLMResponseParser...")
    print("=" * 50)
    
    # Test 1: Simple JSON object
    response1 = 'Here is the result: {"queries": ["query1", "query2"], "score": 0.85}'
    result1 = parser.extract_json_advanced(response1)
    print(f"Test 1 - Simple JSON: {type(result1)} - {result1}")
    assert isinstance(result1, dict)
    assert "queries" in result1
    
    # Test 2: JSON array
    response2 = 'The results are: [{"query": "test1"}, {"query": "test2"}]'
    result2 = parser.extract_json_advanced(response2)
    print(f"Test 2 - JSON Array: {type(result2)} - {result2}")
    assert isinstance(result2, list)
    assert len(result2) == 2
    
    # Test 3: No JSON
    response3 = "This is a plain text response without any JSON."
    result3 = parser.extract_json_advanced(response3)
    print(f"Test 3 - No JSON: {type(result3)} - {result3}")
    assert isinstance(result3, dict)
    assert "response" in result3
    
    # Test 4: Complex response with code blocks
    response4 = '''Here is the code:
```json
{"queries": ["query1", "query2"], "score": 0.85}
```
And some text.'''
    result4 = parser.extract_json_advanced(response4)
    print(f"Test 4 - Code blocks: {type(result4)} - {result4}")
    assert isinstance(result4, dict)
    assert "queries" in result4
    
    # Test 5: Complex response with output example (user's case)
    response5 = '''<think>

</think>

```python
# Some code here
```

### 输出示例：
```json
[
    {"query": "测试大型语言模型需要哪些步骤？", "reference": "大型语言模型的测试是一个复杂的过程，涉及多个层面。"},
    {"query": "如何对一个大语言模型进行全面的测试？", "reference": "大型语言模型的测试是一个复杂的过程，涉及多个层面。"}
]
```'''
    result5 = parser.extract_json_advanced(response5)
    print(f"Test 5 - Output example: {type(result5)} - {result5}")
    assert isinstance(result5, list)
    assert len(result5) == 2
    
    # Test 6: JSON validation
    assert parser.is_valid_json('{"key": "value"}') == True
    assert parser.is_valid_json('[1, 2, 3]') == True
    assert parser.is_valid_json('invalid json') == False
    
    print("=" * 50)
    print("All tests passed! ✅")


if __name__ == "__main__":
    test_parser() 