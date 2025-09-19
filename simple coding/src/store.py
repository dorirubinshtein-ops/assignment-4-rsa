from dataclasses import dataclass


@dataclass
class Store:
    store_name: str
    store_id: int
    avg_queue: int
    avg_price: int
    store_loc: int
    is_membership: bool
    if is_membership:
        members: list[int]

