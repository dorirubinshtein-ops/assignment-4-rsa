from dataclasses import dataclass
from store import *
from client import *
@dataclass()
class VideoStore(Store):
    disks_comedy:int
    disks_horror:int
    disks_action:int
    most_sold:str
    def is_recommended(self,client):
        best=max(client.rate_action,client.rate_comedy,client.rate_horror)
        best="action" if best==client.rate_action else "horror"if client.rate_horror==best else "comedy"
        return self.most_sold==best
    def queue_place(self,client):
        return self.avg_queue if self.is_recommended(client) else -1
