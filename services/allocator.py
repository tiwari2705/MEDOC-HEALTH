from database import slots, tokens
from models.token import Token

def allocate_token(token: Token):
    slot = slots[token.slot_id]

    if slot.has_space():
        slot.tokens.append(token)
        tokens[token.id] = token
        return

    lowest_priority_token = max(slot.tokens, key=lambda t: t.priority)

    if token.priority < lowest_priority_token.priority:
        slot.tokens.remove(lowest_priority_token)
        slot.tokens.append(token)
        tokens[token.id] = token
        allocate_token(lowest_priority_token)
        return

    raise Exception("Slot capacity full")
