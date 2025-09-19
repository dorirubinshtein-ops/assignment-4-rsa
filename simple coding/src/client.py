from dataclasses import dataclass

@dataclass
class Client:
    name: str
    family_name: str
    id:int
    rate_action:int
    rate_horror:int
    rate_comedy:int
    loc:int