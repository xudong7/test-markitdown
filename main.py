from markitdown import MarkItDown
from ollama import chat

# md = MarkItDown(docintel_endpoint="<document_intelligence_endpoint>")
md = MarkItDown(enable_plugins=False)
result = md.convert("/home/dunjia/workspace/mid-grade-project/examples/test-markitdown/2002.08155v4.pdf")
# print(result.text_content)
print("Conversion completed, saving to output.md")
with open("output.md", "w") as f:
    f.write(result.text_content)

question = "请帮我总结一下这份文件的主要内容"

prompt = f"""
You are a helpful assistant that answers questions based on the provided document.
Use the following pieces of context to answer the question at the end.
{result.text_content}
If you don't know the answer, just say that you don't know, don't try to make up an answer.
Question: {question}
"""

stream = chat(
    model='qwen2.5:1.5b',
    messages=[{'role': 'user', 'content': prompt}],
    stream=True,
)

for chunk in stream:
  print(chunk['message']['content'], end='', flush=True)