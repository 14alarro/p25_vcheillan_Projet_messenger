class User:
    def __init__(self, name: str, id: str): #crétion de la classe User qui contient tous les élements du dico users
        self.name = name
        self.id = id
    def __repr__(self) -> str:
  #'''Appelée lors de la conversion d'une instance de la classe `User` en `str`. C'est le cas lorsqu'on `print` une instance.'''
        return f'User(name={self.name})'
    

class Channel:
    def __init__(self, name: str, idg: int,members : list[int]): #crétion de la classe Channel qui contient tous les élements du dico channels
        self.name = name
        self.idg = idg
        self.members = members
    def __repr__(self) -> str:
  #'''Appelée lors de la conversion d'une instance de la classe `Channel` en `str`. C'est le cas lorsqu'on `print` une instance.'''
        return f'Channel(name={self.name}, members {self.members})'

class Message:
    # Il vaut mieux utiliser la classe datetime de la bibliothèque datetime
    # pour représenter la variable time.
    # Il faut alors convertir cette variable en str lors d'un enregistrement,
    # et de str vers datetime lors d'un chargement de données.
    # Ca vous permet de mieux maitriser ce que vous affichez,
    # en enlevant les millisecondes par exemple
    def __init__(self, channel: int, id: int,content : str, time : str, sender : int): #crétion de la classe Message qui contient tous les élements du dico messages
        self.channel = channel
        self.id = id
        self.content = content
        self.time = time
        self.sender = sender
    
    def __repr__(self) -> str:
  #'''Appelée lors de la conversion d'une instance de la classe `Message` en `str`. C'est le cas lorsqu'on `print` une instance.'''
        return f'Message(Content={self.content})'