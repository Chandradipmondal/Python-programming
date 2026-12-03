import json
with open('file.json','r')as f :
    s=json.load(f)
    print(s)
    print(type(s))