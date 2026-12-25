def can_update(role, actor, assigned):
    if role != "tech" or not isinstance(actor, str) or not actor.strip():
        return False
    return actor == assigned
