# from retriever import load_documents

# documents = load_documents()

# for name, text in documents.items():
#     print(name)
#     print(text)
#     print("--------------------------------------------------")
    
from retriever import retrieve

filename, content = retrieve("Python")

print(filename)

print()

print(content)