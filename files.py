import json
def get_token():
    with open('token.txt', 'r') as file:
        return file.read()
        
def get_word_list():
    with open('config.json', encoding='utf-8') as file:
        data = json.load(file)
        return data["tracked"]
    
def get_responses():
    with open('config.json', encoding='utf-8') as file:
        data = json.load(file)
        return data["responses"]
     
def get_servers():
    with open('config.json', encoding='utf-8') as file:
        data = json.load(file)
        return data["servers"]