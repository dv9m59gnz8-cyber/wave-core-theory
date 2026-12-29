import re,numpy as np,pandas as pd
P="good great best better nice cool awesome amazing beautiful happy glad fun enjoy enjoyed like liked perfect excellent wonderful fantastic lucky win won brilliant sweet proud interesting hope".split()
N="bad worse worst sad sorry terrible awful horrible wrong ugly boring disgusting pathetic ridiculous annoying angry mad hurt pain poor lost lose fail failed disappointed scared afraid weird problem unfortunately".split()
w=lambda l:r"\b(?:"+"|".join(l)+r")\b"
EMOJI=re.compile("[\U0001F300-\U0001FAFF\u2600-\u27BF\u2764]|(?<!\w)[:;=][-']?[)(DPp/]|<3|\^\^|xD\b")
F=[("question","Question mark",lambda s,l:"?" in s),("exclam","Exclamation mark",lambda s,l:"!" in s),("emoji","Emoji or emoticon",lambda s,l:bool(EMOJI.search(s))),
("laugh","Laughter (lol, haha, lmao)",lambda s,l:bool(re.search(r"\blol\b|\blmf?ao|\brofl|\b(?:ha){2,}h?\b|\b(?:he){2,}h?\b",l))),
("thanks","Thanks",lambda s,l:bool(re.search(r"\bthank|\bthx\b|\bappreciat|\bgrateful",l))),("apology","Apology (sorry, apologize)",lambda s,l:bool(re.search(r"\bsorry\b|\bapolog",l))),
("swear","Swear word",lambda s,l:bool(re.search(r"\bfuck|\bshit|\bdamn|\bcrap\b|\bass(?:hole)?s?\b|\bbitch|\bbullshit",l))),
("caps","Word in capitals (4+ letters)",lambda s,l:bool(re.search(r"\b(?!NAME\b|RELIGION\b)[A-Z]{4,}\b",s))),
("ellipsis","Three dots",lambda s,l:"..." in s or "\u2026" in s),("stop","Final full stop",lambda s,l:bool(re.search(r"(?<!\.)\.$",s.strip()))),
("contrast","But, though, however",lambda s,l:bool(re.search(r"\b(?:but|though|although|however)\b",l))),
("neg","Negation (not, n't, never, no)",lambda s,l:bool(re.search(r"n['\u2019]t\b|\b(?:not|never|no)\b",l))),("you","You, your",lambda s,l:bool(re.search(r"\byou(?:r|rs|['\u2019]re)?\b",l))),
("hedge","Hedge (maybe, I think, probably)",lambda s,l:bool(re.search(r"\b(?:maybe|perhaps|probably|i think|i guess|i feel|seems?|might)\b",l)))]
def feats(t):
    r={k:[] for k,_,_ in F}; r.update(posw=[],negw=[],both=[],len=[])
    for s in t:
        s=str(s); l=s.lower()
        for k,_,f in F: r[k].append(int(f(s,l)))
        p,n=bool(re.search(w(P),l)),bool(re.search(w(N),l)); r["posw"].append(int(p and not n)); r["negw"].append(int(n and not p)); r["both"].append(int(p and n)); r["len"].append(np.log2(max(1,len(s.split()))))
    return pd.DataFrame(r)
NAMES={k:n for k,n,_ in F}|{"posw":"Positive word only","negw":"Negative word only","both":"Positive and negative word","len":"Twice as many words"}
