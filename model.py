import json
import argparse

def researcher(topic):
    catalog={"returns":"Returns require a receipt within 30 days.","shipping":"Standard shipping takes 3 to 5 business days."}
    return [{"source":k,"text":v} for k,v in catalog.items() if k in topic.lower()]

def writer(evidence):
    return " ".join(e["text"] for e in evidence)

def reviewer(draft,evidence):
    return bool(evidence) and draft == " ".join(e["text"] for e in evidence)

def run(topic):
    evidence=researcher(topic)
    draft=writer(evidence)
    approved=reviewer(draft,evidence)
    return {"answer":draft if approved else "Human review required", "sources":[e["source"] for e in evidence], "status":"approved" if approved else "review", "trace":["researcher","writer","reviewer"]}

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("topic")
    print(json.dumps(run(p.parse_args().topic),indent=2))
