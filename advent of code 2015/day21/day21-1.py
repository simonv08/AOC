import re
import time
from itertools import combinations
from pathlib import Path


WEAPONS = ((8, 4, 0), (10, 5, 0), (25, 6, 0), (40, 7, 0), (74, 8, 0))
ARMOR = ((13, 0, 1), (31, 0, 2), (53, 0, 3), (75, 0, 4), (102, 0, 5))
RINGS = (
    (25, 1, 0),
    (50, 2, 0),
    (100, 3, 0),
    (20, 0, 1),
    (40, 0, 2),
    (80, 0, 3),
)


def parse_boss(text: str) -> tuple[int, int, int]:
    stats = {name.lower(): int(value) for name, value in re.findall(r"(Hit Points|Damage|Armor): (\d+)", text)}
    if set(stats) != {"hit points", "damage", "armor"}:
        raise ValueError("Boss input must define hit points, damage, and armor")
    return stats["hit points"], stats["damage"], stats["armor"]


def player_wins(
    player_damage: int,
    player_armor: int,
    boss_hp: int,
    boss_damage: int,
    boss_armor: int,
    player_hp: int = 100,
) -> bool:
    player_turns = (boss_hp + max(1, player_damage - boss_armor) - 1) // max(
        1, player_damage - boss_armor
    )
    boss_turns = (player_hp + max(1, boss_damage - player_armor) - 1) // max(
        1, boss_damage - player_armor
    )
    return player_turns <= boss_turns


def least_winning_cost(boss: tuple[int, int, int]) -> int:
    boss_hp, boss_damage, boss_armor = boss
    loadouts = []
    for weapon in WEAPONS:
        for armor in (None, *ARMOR):
            for ring_count in range(3):
                for rings in combinations(RINGS, ring_count):
                    items = (weapon, *((armor,) if armor is not None else ()), *rings)
                    cost = sum(item[0] for item in items)
                    damage = sum(item[1] for item in items)
                    defense = sum(item[2] for item in items)
                    if player_wins(damage, defense, boss_hp, boss_damage, boss_armor):
                        loadouts.append(cost)
    if not loadouts:
        raise ValueError("No available equipment loadout can defeat the boss")
    return min(loadouts)


def main() -> None:
    text = Path(__file__).with_name("day21.txt").read_text().rstrip("\r\n")
    boss = parse_boss(text)

    start = time.perf_counter()
    answer = least_winning_cost(boss)
    print(f"{answer} ({(time.perf_counter() - start) * 1000:.2f} ms)")


if __name__ == "__main__":
    main()
