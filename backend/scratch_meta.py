from ingest import collection   # 直接拿你 ingest.py 里那个 collection

# 从库里取前 5 条，看它们的 metadata
result = collection.get(limit=5, include=["metadatas", "documents"])

for i, meta in enumerate(result["metadatas"]):
    print(f"第 {i} 条 metadata：{meta}")
    print(f"   对应文本开头：{result['documents'][i][:60]}")
    print()