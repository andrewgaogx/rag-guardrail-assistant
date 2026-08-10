from ingest import chunk

# 随便找段长文本：读一个真实文件，或先手搓一段
with open("test.txt", encoding="utf-8") as f:
    text = f.read()

chunks = chunk(text)
print(f"切出 {len(chunks)} 个块")
print("每个块的类型：", type(chunks[0]))   # 必须是 <class 'str'>，不是 list

print("\n--- 块 0 的结尾 ---")
print(chunks[0][-150:])
print("\n--- 块 1 的开头 ---")
print(chunks[1][:150])