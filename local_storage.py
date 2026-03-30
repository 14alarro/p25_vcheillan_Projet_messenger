from datetime import datetime
from model import User
from model import Channel
from model import Message
import json



class LocalStorage: 
    def __init__(self, chemin: str): #crétion de la classe User qui contient tous les élements du dico LocalStroage
        self.chemin = chemin
    
    # Cette fonction n'est pas très maintenable
    # ni lisible à utiliser : self.liste_utiles()[1]
    # n'est pas assez explicite.
    def listes_utiles(self):
        server = self.load_server()
        liste_id = [user.id for user in server['users']]

        liste_idg = [group.idg for group in server['channels']]

        liste_idm = [message.id for message in server['messages']]

        return [liste_id,liste_idg,liste_idm]
    
    # Cette fonction n'est pas suffisante si les ids
    # peuvent être arbitraires. Il vaut mieux utiliser max
    # à la place de len.
    def generer_id(self,L):
        return len(L)+1


    def load_server(self) -> dict:
        # Il vaudrait mieux stocker ces données dans des attributs
        # self.users, self.channels, self.messages.
        # Ca vous permettrait de les typer explicitement et de ne
        # pas utiliser de dictionnaire intermédiaire.
        server = { 'users':[], 'channels' : [], 'messages' : []}
        with open(self.chemin, "r", encoding = "utf-8") as f: #Lecture du fichier uniquement 
            server1 = json.load(f)
        for user in server1['users']: #conversion du server json en un server local utilisant les classes
            server['users'].append(User(user['name'],user['id'])) 
        for group in server1['channels']:
            server['channels'].append(Channel(group['name'], group['id'], group['member_ids']))
        for message in server1['messages']:
            server['messages'].append(Message(message['channel'],message['id'],message['content'], message['reception_date'], message['sender_id']))
        return server

    def save_server(self,server):
        new_server = { 'users':[], 'channels' : [], 'messages' : []} #conversion inverse afin de changer les classes locales en des dictionnaires
        for user in server['users'] :
            new_server['users'].append({'id' : user.id, 'name' : user.name})
        for channel in server['channels']:
            new_server['channels'].append({'id' : channel.idg, 'name' : channel.name, 'member_ids' : channel.members})
        for message in server['messages']:
            new_server['messages'].append({'id' : message.id, 
                                        'reception_date' : message.time, 
                                        'sender_id' : message.sender, 
                                        'channel' : message.channel,
                                        'content' : message.content})
        with open(self.chemin,"w", encoding = "utf-8") as f: #écriture du fichier --> modification 
            json.dump(new_server, f, ensure_ascii=False, indent=2)


    def get_users(self)-> list[User]:
        return self.load_server()['users']
    
    def create_user(self,name :str)-> int :
        liste_id = self.listes_utiles()[0]
        id = self.generer_id(liste_id)
        dico = self.load_server()
        dico['users'].append(User(name,id))
        self.save_server(dico)
        return id

    def get_channel(self)-> list[Channel]:
        return self.load_server()['channels']
    
    def create_channel(self,name: str) -> int:
        server = self.load_server()
        liste_id = self.listes_utiles()[1]
        id_channel = self.generer_id(liste_id)
        channel = Channel(name, id_channel, [])
        server['channels'].append(channel)
        self.save_server(server)
        return id_channel
    
    def add_user_channel(self,user_id ,id_channel):
        server = self.load_server()
        for channel in server ['channels']:
            if channel.idg == id_channel:
                channel.members.append(user_id)
        self.save_server(server)
            
    
    def get_message(self)-> list[Message]:
        return self.load_server()['messages']
    
    def get_channel_message(self, id_channel)-> list[Message]:
        server = self.load_server()
        liste = []
        for message in server['messages']:
            if message.channel == id_channel:
                liste.append(message)
        return liste

    def create_message(self,id_channel: int, content: str, sender_id: int):
        server = self.load_server()
        liste_id = self.listes_utiles()[2]
        id_message = self.generer_id(liste_id)
        #message = {"id" : id_message,"reception_date" : datetime.now().strftime, "sender_id" :  sender_id, "channel" : id_channel, "content" :  }
        server['messages'].append(Message(id_channel, id_message,content,datetime.now().strftime('%Y-%m-%d %H:%M:%S'),sender_id))
        self.save_server(server)

