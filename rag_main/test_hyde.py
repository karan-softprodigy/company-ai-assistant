from hyde import hyde_retrieval

question = "What can be carried forward?"

docs = hyde_retrieval(question)

for i, doc in enumerate(docs, start=1):
    print('{i}. doc')
    print(doc.page_content)

