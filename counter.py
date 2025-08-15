import os, json
from files import get_word_list
class counter:
    def __init__(self):
        self.tracked_words = get_word_list()
        self.servers = {}

    def add_server(self, server):
        self.servers[server]={}
        for w in self.tracked_words:
            self.servers[server][w]={}

    def add_count(self, server, word, user, count=1):
        if user in self.servers[server][word]:
            self.servers[server][word][user] += count
            return
        self.servers[server][word][user] = count

    def get_count(self, server, word, user):
        if user in self.servers[server][word]:
            return self.servers[server][word][user]
        return 0
    
    def get_total_count(self, server, user):
        total = 0
        guild = self.servers[server]
        for w in self.tracked_words:
            if user in guild[w]:
                total+=guild[w][user]
        return total
    
    def get_user_count(self, server, user):
        guild = self.servers[server]
        
    
    

        

        



