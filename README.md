# Query Rewrite Project

This project is designed for query rewriting tasks, primarily for Chinese queries. It provides multiple methods for rewriting and validating queries.

## Installation

```bash
pip install queryrewrite
```

## Usage

### LLM Response Parser

The `LLMResponseParser` class is designed to extract JSON from LLM responses. It can handle various response formats and provides robust error handling.

```python
from queryrewrite.utils.response_parser import LLMResponseParser

# Initialize the parser
parser = LLMResponseParser()

# Extract JSON from LLM response
response = 'Here is the result: {"queries": ["query1", "query2"], "score": 0.85}'
result = parser.extract_json(response)
print(result)  # {'queries': ['query1', 'query2'], 'score': 0.85}

# Handle responses without JSON
response_no_json = "This is a plain text response."
result = parser.extract_json(response_no_json)
print(result)  # {'response': 'This is a plain text response.'}

# Safe extraction with error handling
result = parser.extract_json_safe(response)
```

### Features

- **JSON Extraction**: Automatically finds and extracts JSON from LLM responses
- **Multiple Formats**: Supports JSON objects, arrays, and nested structures
- **Error Handling**: Provides safe extraction methods with comprehensive error handling
- **Fallback Support**: Returns wrapped responses when no JSON is found
- **Validation**: Includes JSON validation utilities

### Response Parser Methods

- `extract_json(response)`: Extract JSON from response, returns parsed JSON or wrapped response
- `extract_json_safe(response)`: Safe extraction with error handling
- `is_valid_json(text)`: Validate if a string is valid JSON

## Detailed usage examples will be provided here.
