import sys, json, pathlib, base64, hashlib
STORE=pathlib.Path(".secrets.json")
def key(): return hashlib.sha256(b"local-dev-key").digest()
def xor(b): return bytes(x^key()[i%32] for i,x in enumerate(b))
def load(): return json.loads(STORE.read_text()) if STORE.exists() else {}
def main():
    a=sys.argv[1:]
    if not a: print("usage: python -m infisical set|get|list"); return
    db=load()
    if a[0]=="set" and len(a)>=3: db[a[1]]=base64.b64encode(xor(a[2].encode())).decode(); STORE.write_text(json.dumps(db)); print("stored", a[1])
    elif a[0]=="get" and len(a)>=2 and a[1] in db: print(xor(base64.b64decode(db[a[1]])).decode())
    elif a[0]=="list": print("\n".join(db))
    else: print("not found")
