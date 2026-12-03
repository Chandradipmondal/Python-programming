import json
d = { 
    'name':"chandra",
    "age": 20,
    "gender":"male"
}
with open("file.json", 'w')as f:
     json.dump(d,f)
    