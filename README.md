# RAG Guardrail Assistant

带安全护栏的文档问答系统：上传文档 → 提问 → 得到**带出处引用**的答案；
当答案无依据、检索为空、或遇到 prompt-injection 时会**拒答/标记**。

Stack: React (Vite) · FastAPI · OpenAI (GPT + embeddings) · Chroma (向量库)

## 架构
摄入: upload → parse(PyMuPDF) → chunk → embed → Chroma
问答: question → retrieve top-k → [护栏:输入] → prompt+context → GPT → [护栏:输出/引用核对] → 带引用的答案
评测: eval/ 里的自建 Q&A 量化质量

## 怎么跑
### 后端
    cd backend
    python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
    pip install -r requirements.txt
    cp ../.env.example ../.env      # 填入你的 OPENAI_API_KEY
    uvicorn main:app --reload       # http://localhost:8000
### 前端
    cd frontend
    npm install
    npm run dev                     # http://localhost:5173

## 这是"空架子 + TODO"，核心自己填（也是面试深挖点）
- [ ] W2 `ingest.py` 分块策略：改成按 token + overlap（现在是朴素按字符）
- [ ] W2 `main.py` /query：回答里带**出处引用**（chunk id / 来源）
- [ ] W3 `guardrails.py` detect_injection：从关键词升级为检测器/LLM 判断
- [ ] W3 `guardrails.py` check_groundedness：用 LLM-as-judge 判断答案是否被检索内容支持，不支持则拒答
- [ ] W3 引用忠实性核对
- [ ] W4 `retrieve.py` 加重排(rerank)
- [ ] W4 `eval/run_eval.py` 补齐指标：retrieval hit@k、groundedness、拒答准确率、注入拦截率
- [ ] W4 部署上线；W5 README 补架构图+评测数字

> 规则：不 commit 你讲不出来的代码。用 Claude Code 结对，但核心自己写。
