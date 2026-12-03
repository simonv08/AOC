import heapq
import re
import time
from pathlib import Path


SPELLS = (
    (53, "magic_missile"),
    (73, "drain"),
    (113, "shield"),
    (173, "poison"),
    (229, "recharge"),
)


def parse_boss(text: str) -> tuple[int, int]:
    stats = {name.lower(): int(value) for name, value in re.findall(r"(Hit Points|Damage): (\d+)", text)}
    if set(stats) != {"hit points", "damage"}:
        raise ValueError("Boss input must define hit points and damage")
    return stats["hit points"], stats["damage"]


def apply_effects(
    boss_hp: int, mana: int, shield: int, poison: int, recharge: int
) -> tuple[int, int, int, int, int, bool]:
    armor = 7 if shield > 0 else 0
    if poison > 0:
        boss_hp -= 3
    if recharge > 0:
        mana += 101
    return (
        boss_hp,
        mana,
        max(0, shield - 1),
        max(0, poison - 1),
        max(0, recharge - 1),
        armor > 0,
    )


def least_mana(
    boss_hp: int, boss_damage: int, player_hp: int = 50, player_mana: int = 500
) -> int:
    queue = [(0, player_hp, player_mana, boss_hp, 0, 0, 0)]
    best: dict[tuple[int, int, int, int, int, int], int] = {}
    while queue:
        spent, player_hp, mana, enemy_hp, shield, poison, recharge = heapq.heappop(queue)
        state = (player_hp, mana, enemy_hp, shield, poison, recharge)
        if spent >= best.get(state, float("inf")):
            continue
        best[state] = spent

        player_hp -= 1
        if player_hp <= 0:
            continue
        enemy_hp, mana, shield, poison, recharge, _ = apply_effects(
            enemy_hp, mana, shield, poison, recharge
        )
        if enemy_hp <= 0:
            return spent

        for cost, spell in SPELLS:
            if mana < cost:
                continue
            if spell == "shield" and shield:
                continue
            if spell == "poison" and poison:
                continue
            if spell == "recharge" and recharge:
                continue

            next_spent = spent + cost
            next_hp = player_hp
            next_mana = mana - cost
            next_enemy_hp = enemy_hp
            next_shield, next_poison, next_recharge = shield, poison, recharge
            if spell == "magic_missile":
                next_enemy_hp -= 4
            elif spell == "drain":
                next_enemy_hp -= 2
                next_hp += 2
            elif spell == "shield":
                next_shield = 6
            elif spell == "poison":
                next_poison = 6
            else:
                next_recharge = 5

            if next_enemy_hp <= 0:
                return next_spent

            next_enemy_hp, next_mana, next_shield, next_poison, next_recharge, armor_active = (
                apply_effects(
                    next_enemy_hp,
                    next_mana,
                    next_shield,
                    next_poison,
                    next_recharge,
                )
            )
            if next_enemy_hp <= 0:
                return next_spent

            next_hp -= max(1, boss_damage - (7 if armor_active else 0))
            if next_hp > 0:
                heapq.heappush(
                    queue,
                    (
                        next_spent,
                        next_hp,
                        next_mana,
                        next_enemy_hp,
                        next_shield,
                        next_poison,
                        next_recharge,
                    ),
                )
    raise ValueError("No winning spell sequence exists")


def main() -> None:
    text = Path(__file__).with_name("day22.txt").read_text().rstrip("\r\n")
    boss_hp, boss_damage = parse_boss(text)

    start = time.perf_counter()
    answer = least_mana(boss_hp, boss_damage)
    print(f"{answer} ({(time.perf_counter() - start) * 1000:.2f} ms)")


if __name__ == "__main__":
    main()
