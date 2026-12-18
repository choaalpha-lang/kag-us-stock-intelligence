"""Run with python benchmark.py path/to/qwen2.5-0.5b-instruct-q4_k_m.gguf"""
import hashlib,json,sys
from pathlib import Path
from llama_cpp import Llama,LlamaGrammar
model=Llama(model_path=sys.argv[1],n_ctx=1024,n_threads=2,seed=42,verbose=False)
grammar=LlamaGrammar.from_string('root ::= "YES" | "NO"',verbose=False)
results={}
for t,_,_,(a,b),q,*_ in json.loads(Path('market.js').read_text().split('=',1)[1]):
    facts={'revenue':b[1],'prior revenue':a[1],'CFO':b[3],'CapEx':b[4],'prior CFO':a[3],'prior CapEx':a[4],'close':q[1],'MA50':q[3]}
    f=b[3]-b[4]
    tests=[
        ('Is CFO minus CapEx positive?', ['CFO','CapEx'],f,'FCF = CFO - CapEx'),
        ('Is close above MA50?', ['close','MA50'],q[1]-q[3],'spread = close - MA50'),
        ('Is CFO minus CapEx greater than prior CFO minus prior CapEx?', ['CFO','CapEx','prior CFO','prior CapEx'],f-(a[3]-a[4]),'change = (CFO - CapEx) - (prior CFO - prior CapEx)')]
    trials=[]
    for question,keys,value,formula in tests:
        evidence='; '.join(f'{k}={facts[k]}' for k in keys)
        edge=f'{formula} = {value:.4f}'
        answers=[]
        for context in [evidence,evidence+'; '+edge]:
            prompt=f'<|im_start|>system\nUse only the data. Answer YES or NO.<|im_end|>\n<|im_start|>user\n{t}: {context}\n{question}<|im_end|>\n<|im_start|>assistant\n'
            answer=model(prompt,temperature=0,max_tokens=5,grammar=grammar)['choices'][0]['text'].strip()
            assert answer in ('YES','NO')
            answers.append(answer=='YES')
        trials.append([value>0,*answers,evidence,edge])
    results[t]=[b[0],q[0],trials]
    print(t,[r[:3] for r in trials],flush=True)
Path('experiment.js').write_text('const experiment='+json.dumps(results)+';\n')
print(hashlib.sha256(Path(sys.argv[1]).read_bytes()).hexdigest())
