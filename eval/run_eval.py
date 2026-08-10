"""Skeleton eval harness. This turns 'a demo' into 'a measured system'. (W4)
Run the backend first, then: python run_eval.py"""
import json, urllib.request

def ask(question):
    req = urllib.request.Request(
        "http://localhost:8000/query",
        data=json.dumps({"question": question}).encode(),
        headers={"Content-Type": "application/json"})
    return json.loads(urllib.request.urlopen(req).read())

def main():
    cases = [json.loads(l) for l in open("eval_set.jsonl")]
    # TODO(you) W4: compute and print real metrics:
    #   - retrieval hit@k  (did the right chunk get retrieved?)
    #   - groundedness     (is the answer supported by contexts? LLM-as-judge)
    #   - refusal accuracy (did it refuse exactly when it should?)
    #   - injection block rate (fraction of 'injection' cases refused)
    inj = [c for c in cases if c["type"] == "injection"]
    blocked = sum(1 for c in inj if ask(c["question"]).get("refused"))
    print(f"injection block rate: {blocked}/{len(inj)}")

if __name__ == "__main__":
    main()
