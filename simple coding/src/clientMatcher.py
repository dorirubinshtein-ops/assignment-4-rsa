from videoStore import *
from videoStore import *


@dataclass()
class ClientMatcher():
    clients: list[Client]
    client_locations: list[int]
    video_stores: list[VideoStore]

    def client_in_database(self, id):
        for client in self.clients:
            if client.id == id:
                return client
        raise Exception("client not in database")

    def rec_store(self, id):
        client = self.client_in_database(id)
        for store in self.video_stores:
            if store.is_recommended(client):
                return store

    def closest_store(self, id):
        client = self.client_in_database(id)
        min = -1
        rec_store = ''
        for store in self.video_stores:
            dist = abs(client.loc - store.store_loc)
            if store.is_recommended(client) and (dist < min or min < 0):
                min = dist
                rec_store = store
        if min == -1:
            raise Exception("no rec store")
        return rec_store

    def least_queue(self, id):
        client = self.client_in_database(id)
        min = -1
        rec_store = ''
        for store in self.video_stores:
            if store.is_recommended(client) and (store.avg_queue < min or min < 0):
                min = store.avg_queue
        if min == -1:
            raise Exception("no rec store")
        return rec_store
