# Semantic Kernel Integration Guide

Add live web search to [Semantic Kernel](https://learn.microsoft.com/en-us/semantic-kernel/) apps in Python and C# using Scaff Search — no API key needed.

## Python

### Install

```bash
pip install semantic-kernel requests
```

### Plugin

```python
from semantic_kernel import Kernel
from semantic_kernel.connectors.ai.open_ai import OpenAIChatCompletion
from semantic_kernel.functions import kernel_function
import requests

class ScaffSearchPlugin:
    """Web search plugin powered by Scaff Search — no API key needed."""
    
    @kernel_function(
        name="web_search",
        description="Search the web for current, up-to-date information"
    )
    def search(self, query: str, num: int = 5) -> str:
        results = requests.get(
            "https://search.scaff.dev/api/search",
            params={"q": query, "num": num},
            timeout=15
        ).json().get("results", [])
        return "\n---\n".join(
            f"Title: {r['title']}\nURL: {r['url']}\nSnippet: {r['snippet']}"
            for r in results
        )

kernel = Kernel()
kernel.add_service(OpenAIChatCompletion(ai_model_id="gpt-4o", api_key="YOUR_KEY"))
kernel.add_plugin(ScaffSearchPlugin(), plugin_name="WebSearch")
```

### Use in a Prompt Function

```python
import asyncio
from semantic_kernel.prompt_template import PromptTemplateConfig

search_plugin = kernel.get_plugin("WebSearch")

result = asyncio.run(kernel.invoke(
    search_plugin["web_search"],
    query="free AI search APIs for agents 2026"
))
print(result)
```

### Auto-Invoke

```python
from semantic_kernel.connectors.ai import FunctionChoiceBehavior

chat_function = kernel.add_function(
    prompt="{{$input}}\nSearch the web for current information to answer this.",
    plugin_name="Chat",
    function_name="chat",
    prompt_execution_settings=kernel.get_prompt_execution_settings_from_service_id(
        "gpt-4o",
        FunctionChoiceBehavior.Auto()
    )
)

response = asyncio.run(kernel.invoke(
    chat_function,
    input="What are the best free alternatives to Tavily in 2026?"
))
print(response)
```

## C# (.NET)

### Install

```xml
<PackageReference Include="Microsoft.SemanticKernel" Version="1.*" />
```

### Plugin

```csharp
using Microsoft.SemanticKernel;
using System.ComponentModel;
using System.Net.Http.Json;

public class ScaffSearchPlugin
{
    private readonly HttpClient _client;
    
    public ScaffSearchPlugin(HttpClient client) => _client = client;
    
    [KernelFunction("web_search")]
    [Description("Search the web for current information using Scaff Search")]
    public async Task<string> WebSearchAsync(
        [Description("The search query")] string query,
        [Description("Number of results")] int num = 5)
    {
        var resp = await _client.GetFromJsonAsync<ScaffResponse>(
            $"https://search.scaff.dev/api/search?q={Uri.EscapeDataString(query)}&num={num}");
        
        return string.Join("\n---\n", 
            (resp?.Results ?? []).Select(r => $"Title: {r.Title}\nURL: {r.Url}\nSnippet: {r.Snippet}"));
    }
}

public record ScaffResponse(List<ScaffResult> Results);
public record ScaffResult(string Title, string Url, string Snippet);
```

```csharp
// Program.cs
var builder = Kernel.CreateBuilder();
builder.AddOpenAIChatCompletion("gpt-4o", Environment.GetEnvironmentVariable("OPENAI_API_KEY")!);
builder.Plugins.AddFromObject(new ScaffSearchPlugin(new HttpClient()), "WebSearch");

var kernel = builder.Build();

var result = await kernel.InvokeAsync("WebSearch", "web_search", new() {
    ["query"] = "free MCP search servers 2026"
});
Console.WriteLine(result);
```

## See Also

- [AutoGen Integration](autogen-integration.md)
- [LangChain Integration](langchain-integration.md)
- [API Reference](api-reference.md)
