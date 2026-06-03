class Combat:

    @staticmethod
    def damage(entity, amount):

        entity.hp -= amount

        if entity.hp <= 0:
            entity.alive = False