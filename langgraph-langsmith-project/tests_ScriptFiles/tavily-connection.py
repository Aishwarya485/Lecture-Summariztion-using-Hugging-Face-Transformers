# To install: pip install tavily-python
from tavily import TavilyClient
client = TavilyClient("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")
response = client.search(
    query="best places to visit in winter"
)
print(response)