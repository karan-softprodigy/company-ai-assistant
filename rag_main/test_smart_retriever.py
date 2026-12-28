from smart_retriever import smart_retrieve

question = input('Enter your question: ')

docs = smart_retrieve(question)

for i, doc in enumerate(docs, start=1):
    print(i)
    print(doc.page_content)