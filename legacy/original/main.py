import curses
import random

MAP_W, MAP_H = 60, 22
FOV_RADIUS = 6

WALL, FLOOR, STAIRS, SHRINE = "#", ".", ">", "_"


class Rect:
    def __init__(self, x, y, w, h):
        self.x1, self.y1 = x, y
        self.x2, self.y2 = x + w, y + h

    def center(self):
        return (self.x1 + self.x2) // 2, (self.y1 + self.y2) // 2

    def intersects(self, other):
        return (self.x1 <= other.x2 and self.x2 >= other.x1
                and self.y1 <= other.y2 and self.y2 >= other.y1)


def generate_dungeon(width, height, max_rooms=10, min_size=4, max_size=9):
    grid = [[WALL for _ in range(width)] for _ in range(height)]
    rooms = []

    for _ in range(max_rooms):
        w = random.randint(min_size, max_size)
        h = random.randint(min_size, max_size)
        x = random.randint(1, width - w - 2)
        y = random.randint(1, height - h - 2)
        new_room = Rect(x, y, w, h)

        if any(new_room.intersects(r) for r in rooms):
            continue

        for ry in range(new_room.y1, new_room.y2):
            for rx in range(new_room.x1, new_room.x2):
                grid[ry][rx] = FLOOR

        if rooms:
            prev_x, prev_y = rooms[-1].center()
            new_x, new_y = new_room.center()
            if random.random() < 0.5:
                dig_h_corridor(grid, prev_x, new_x, prev_y)
                dig_v_corridor(grid, prev_y, new_y, new_x)
            else:
                dig_v_corridor(grid, prev_y, new_y, prev_x)
                dig_h_corridor(grid, prev_x, new_x, new_y)

        rooms.append(new_room)

    stairs_x, stairs_y = rooms[-1].center()
    grid[stairs_y][stairs_x] = STAIRS

    return grid, rooms


def dig_h_corridor(grid, x1, x2, y):
    for x in range(min(x1, x2), max(x1, x2) + 1):
        grid[y][x] = FLOOR


def dig_v_corridor(grid, y1, y2, x):
    for y in range(min(y1, y2), max(y1, y2) + 1):
        grid[y][x] = FLOOR


class Entity:
    def __init__(self, x, y, symbol, hp, attack, name, xp_reward=0, defense=0, rank="normal"):
        self.x, self.y = x, y
        self.symbol = symbol
        self.hp = hp
        self.max_hp = hp
        self.attack = attack
        self.defense = defense
        self.name = name
        self.alive = True
        self.xp_reward = xp_reward
        self.rank = rank
        self.level = 1
        self.xp = 0
        self.xp_to_next = 15


MONSTER_TYPES = [
    {"name": "rat", "symbol": "r", "hp": 3, "attack": 1, "xp": 4, "min_depth": 1},
    {"name": "goblin", "symbol": "g", "hp": 6, "attack": 2, "xp": 8, "min_depth": 1},
    {"name": "kobold", "symbol": "k", "hp": 5, "attack": 2, "xp": 6, "min_depth": 2},
    {"name": "orc", "symbol": "o", "hp": 10, "attack": 3, "xp": 15, "min_depth": 2},
    {"name": "troll", "symbol": "t", "hp": 18, "attack": 5, "xp": 30, "min_depth": 4},
    {"name": "ogre", "symbol": "O", "hp": 25, "attack": 7, "xp": 45, "min_depth": 6},
]


MINIBOSS_EPITHETS = ["Chieftain", "Brute", "Warlord", "Elite", "Butcher"]

BOSS_NAMES = [
    "Grondar the Ravager",
    "Skarn, Bane of Delvers",
    "The Hollow Warden",
    "Ur-Moloch",
    "Xiphara the Undying",
    "The Rot King",
]


def find_free_spot(grid, occupied, x, y):
    if 0 <= x < MAP_W and 0 <= y < MAP_H and grid[y][x] != WALL and (x, y) not in occupied:
        return x, y
    for radius in range(1, 6):
        candidates = []
        for dy in range(-radius, radius + 1):
            for dx in range(-radius, radius + 1):
                nx, ny = x + dx, y + dy
                if 0 <= nx < MAP_W and 0 <= ny < MAP_H:
                    if grid[ny][nx] != WALL and (nx, ny) not in occupied:
                        candidates.append((nx, ny))
        if candidates:
            return random.choice(candidates)
    return x, y


def spawn_monsters(rooms, count, depth, grid, occupied):
    monsters = []
    available = [t for t in MONSTER_TYPES if t["min_depth"] <= depth]
    for room in rooms[1:]:
        if random.random() < 0.7:
            t = random.choice(available)
            hp = t["hp"] + (depth - 1) * 2
            atk = t["attack"] + (depth - 1) // 2
            xp = t["xp"] + (depth - 1) * 2
            x, y = room.center()
            x += random.randint(-1, 1)
            y += random.randint(-1, 1)
            x, y = find_free_spot(grid, occupied, x, y)
            occupied.add((x, y))
            monsters.append(Entity(x, y, t["symbol"], hp, atk, t["name"], xp_reward=xp))
        if len(monsters) >= count:
            break
    return monsters


def spawn_miniboss(rooms, depth, grid, occupied):
    available = [t for t in MONSTER_TYPES if t["min_depth"] <= depth]
    base = max(available, key=lambda t: t["hp"])
    epithet = random.choice(MINIBOSS_EPITHETS)
    hp = base["hp"] * 3 + depth * 2
    atk = base["attack"] * 2 + depth // 2
    xp = base["xp"] * 4 + depth * 3
    room = random.choice(rooms[1:]) if len(rooms) > 1 else rooms[0]
    x, y = room.center()
    x, y = find_free_spot(grid, occupied, x, y)
    occupied.add((x, y))
    name = f"{base['name'].title()} {epithet}"
    return Entity(x, y, base["symbol"].upper(), hp, atk, name, xp_reward=xp, defense=1, rank="miniboss")


def spawn_boss(rooms, depth, grid, occupied):
    available = [t for t in MONSTER_TYPES if t["min_depth"] <= depth]
    base = max(available, key=lambda t: t["hp"])
    name = BOSS_NAMES[(depth // 5 - 1) % len(BOSS_NAMES)]
    hp = 60 if depth == 5 else base["hp"] * 4 + depth * 2
    atk = base["attack"] * 3 + depth
    xp = base["xp"] * 10 + depth * 5
    room = rooms[-1]
    x, y = room.center()
    x, y = find_free_spot(grid, occupied, x, y)
    occupied.add((x, y))
    return Entity(x, y, "B", hp, atk, name, xp_reward=xp, defense=2, rank="boss")


ITEM_TYPES = {
    "!": ("healing potion", "heal"),
    "/": ("strength potion", "strength"),
    "[": ("scrap of armor", "armor"),
}


def spawn_items(rooms, count):
    items = []
    candidate_rooms = rooms[1:] if len(rooms) > 1 else rooms
    for _ in range(count):
        room = random.choice(candidate_rooms)
        x = random.randint(room.x1, room.x2 - 1)
        y = random.randint(room.y1, room.y2 - 1)
        symbol = random.choice(list(ITEM_TYPES.keys()))
        items.append({"x": x, "y": y, "symbol": symbol})
    return items


def apply_item(player, symbol, messages):
    name, kind = ITEM_TYPES[symbol]
    if kind == "heal":
        amount = random.randint(8, 14)
        healed = min(amount, player.max_hp - player.hp)
        player.hp += healed
        messages.append(f"You drink a {name} and recover {healed} HP.")
    elif kind == "strength":
        player.attack += 1
        messages.append(f"You drink a {name}. Attack is now {player.attack}.")
    elif kind == "armor":
        player.defense += 1
        messages.append(f"You strap on a {name}. Defense is now {player.defense}.")


def grant_xp(player, amount, messages):
    player.xp += amount
    messages.append(f"You gain {amount} XP.")
    while player.xp >= player.xp_to_next:
        player.xp -= player.xp_to_next
        player.level += 1
        player.xp_to_next = 15 + (player.level - 1) * 10
        hp_gain = random.randint(4, 7)
        player.max_hp += hp_gain
        player.hp = player.max_hp
        player.attack += 1
        if player.level % 3 == 0:
            player.defense += 1
        messages.append(
            f"Level up! You are now level {player.level}. (+{hp_gain} max HP, fully healed)"
        )


def in_fov(px, py, x, y, radius):
    return (px - x) ** 2 + (py - y) ** 2 <= radius ** 2


def move_towards(monster, px, py, grid, occupied):
    dx = 1 if px > monster.x else -1 if px < monster.x else 0
    dy = 1 if py > monster.y else -1 if py < monster.y else 0
    nx, ny = monster.x + dx, monster.y + dy
    if grid[monster.y][nx] != WALL and (nx, monster.y) not in occupied:
        monster.x = nx
    if grid[ny][monster.x] != WALL and (monster.x, ny) not in occupied:
        monster.y = ny


def draw(stdscr, grid, explored, player, monsters, items, messages, depth):
    stdscr.erase()
    for y, row in enumerate(grid):
        for x, tile in enumerate(row):
            if not explored[y][x]:
                continue
            visible = in_fov(player.x, player.y, x, y, FOV_RADIUS)
            if tile == WALL:
                color = 1 if visible else 4
            elif tile == STAIRS:
                color = 3 if visible else 4
            elif tile == SHRINE:
                color = 9 if visible else 4
            else:
                color = 2 if visible else 4
            try:
                stdscr.addstr(y, x, tile, curses.color_pair(color))
            except curses.error:
                pass

    for item in items:
        if in_fov(player.x, player.y, item["x"], item["y"], FOV_RADIUS):
            try:
                stdscr.addstr(item["y"], item["x"], item["symbol"], curses.color_pair(7))
            except curses.error:
                pass

    for m in monsters:
        if m.alive and in_fov(player.x, player.y, m.x, m.y, FOV_RADIUS):
            if m.rank == "boss":
                attrs = curses.color_pair(8) | curses.A_BOLD
            elif m.rank == "miniboss":
                attrs = curses.color_pair(5) | curses.A_BOLD
            else:
                attrs = curses.color_pair(5)
                if m.max_hp >= 15:
                    attrs |= curses.A_BOLD
            try:
                stdscr.addstr(m.y, m.x, m.symbol, attrs)
            except curses.error:
                pass

    try:
        stdscr.addstr(player.y, player.x, "@", curses.color_pair(6) | curses.A_BOLD)
    except curses.error:
        pass

    stat_bar = (
        f"HP: {player.hp}/{player.max_hp}  Lvl {player.level} (XP {player.xp}/{player.xp_to_next})  "
        f"ATK {player.attack} DEF {player.defense}  Depth: {depth}"
    )
    try:
        stdscr.addstr(MAP_H, 0, stat_bar[:curses.COLS - 1], curses.color_pair(6))
        stdscr.addstr(MAP_H + 1, 0, "arrows/hjkl to move, q to quit"[:curses.COLS - 1])
        for i, msg in enumerate(messages[-3:]):
            stdscr.addstr(MAP_H + 2 + i, 0, msg[:curses.COLS - 1])
    except curses.error:
        pass

    stdscr.refresh()


def reveal(explored, player):
    for dy in range(-FOV_RADIUS, FOV_RADIUS + 1):
        for dx in range(-FOV_RADIUS, FOV_RADIUS + 1):
            x, y = player.x + dx, player.y + dy
            if 0 <= x < MAP_W and 0 <= y < MAP_H and in_fov(player.x, player.y, x, y, FOV_RADIUS):
                explored[y][x] = True


def new_level(depth):
    grid, rooms = generate_dungeon(MAP_W, MAP_H)
    occupied = set()
    monster_count = 3 + depth
    monsters = spawn_monsters(rooms, monster_count, depth, grid, occupied)
    item_count = 2 + depth // 2
    items = spawn_items(rooms, item_count)
    px, py = rooms[0].center()
    explored = [[False] * MAP_W for _ in range(MAP_H)]

    if depth % 5 == 0:
        boss = spawn_boss(rooms, depth, grid, occupied)
        monsters.append(boss)
    elif depth % 3 == 0:
        miniboss = spawn_miniboss(rooms, depth, grid, occupied)
        monsters.append(miniboss)

    if len(rooms) > 2 and random.random() < 0.6:
        room = random.choice(rooms[1:-1])
        sx, sy = room.center()
        if grid[sy][sx] == FLOOR:
            grid[sy][sx] = SHRINE

    return grid, monsters, items, explored, px, py


def spawn_monsters_near(grid, x, y, depth, count, occupied):
    available = [t for t in MONSTER_TYPES if t["min_depth"] <= depth]
    spawned = []
    attempts = 0
    while len(spawned) < count and attempts < 40:
        attempts += 1
        nx, ny = x + random.randint(-4, 4), y + random.randint(-4, 4)
        if (nx, ny) == (x, y):
            continue
        if 0 <= nx < MAP_W and 0 <= ny < MAP_H and grid[ny][nx] == FLOOR and (nx, ny) not in occupied:
            t = random.choice(available)
            hp = t["hp"] + (depth - 1) * 2
            atk = t["attack"] + (depth - 1) // 2
            xp = t["xp"] + (depth - 1) * 2
            spawned.append(Entity(nx, ny, t["symbol"], hp, atk, t["name"], xp_reward=xp))
            occupied.add((nx, ny))
    return spawned


def pray_at_shrine(player, grid, x, y, depth, monsters, messages):
    grid[y][x] = FLOOR
    if random.random() < 0.5:
        effect = random.choice(["heal", "grow"])
        if effect == "heal":
            healed = player.max_hp - player.hp
            player.hp = player.max_hp
            messages.append(f"The shrine's light washes over you. Fully healed (+{healed} HP)!")
        else:
            player.attack += 1
            player.max_hp += 5
            player.hp += 5
            messages.append("You feel empowered! ATK +1, Max HP +5.")
    else:
        effect = random.choice(["drain", "weaken", "swarm"])
        if effect == "drain":
            dmg = random.randint(5, 10)
            player.hp = max(1, player.hp - dmg)
            messages.append(f"The shrine drains your life force! You lose {dmg} HP.")
        elif effect == "weaken":
            player.attack = max(1, player.attack - 1)
            messages.append("You feel weakened. ATK -1.")
        else:
            occupied = {(o.x, o.y) for o in monsters if o.alive}
            occupied.add((player.x, player.y))
            spawned = spawn_monsters_near(grid, x, y, depth, 2, occupied)
            monsters.extend(spawned)
            messages.append("The shrine curses you -- hostile presence appears nearby!")


def level_intro_messages(monsters):
    msgs = []
    for m in monsters:
        if m.rank == "boss":
            msgs.append(f"A menacing presence stirs below: {m.name}!")
        elif m.rank == "miniboss":
            msgs.append(f"You sense a powerful foe nearby: {m.name}.")
    return msgs


def main(stdscr):
    curses.curs_set(0)
    curses.start_color()
    curses.use_default_colors()
    curses.init_pair(1, curses.COLOR_WHITE, -1)
    curses.init_pair(2, curses.COLOR_WHITE, -1)
    curses.init_pair(3, curses.COLOR_YELLOW, -1)
    curses.init_pair(4, curses.COLOR_BLUE, -1)
    curses.init_pair(5, curses.COLOR_RED, -1)
    curses.init_pair(6, curses.COLOR_GREEN, -1)
    curses.init_pair(7, curses.COLOR_MAGENTA, -1)
    curses.init_pair(8, curses.COLOR_CYAN, -1)
    curses.init_pair(9, curses.COLOR_WHITE, curses.COLOR_BLUE)

    depth = 1
    grid, monsters, items, explored, px, py = new_level(depth)
    player = Entity(px, py, "@", 20, 4, "player")
    messages = ["Welcome to the dungeon. Find the stairs (>) to descend. Shrines (_) offer a risky blessing."]
    messages.extend(level_intro_messages(monsters))

    reveal(explored, player)

    while True:
        draw(stdscr, grid, explored, player, monsters, items, messages, depth)
        key = stdscr.getch()

        dx, dy = 0, 0
        if key in (curses.KEY_UP, ord('k'), ord('w')):
            dy = -1
        elif key in (curses.KEY_DOWN, ord('j'), ord('s')):
            dy = 1
        elif key in (curses.KEY_LEFT, ord('h'), ord('a')):
            dx = -1
        elif key in (curses.KEY_RIGHT, ord('l'), ord('d')):
            dx = 1
        elif key == ord('q'):
            return

        if dx or dy:
            nx, ny = player.x + dx, player.y + dy
            target = next((m for m in monsters if m.alive and m.x == nx and m.y == ny), None)
            if target:
                target.hp -= player.attack
                if target.hp <= 0:
                    target.alive = False
                    messages.append(f"You hit the {target.name} for {player.attack} and slay it!")
                    grant_xp(player, target.xp_reward, messages)
                    if target.rank in ("miniboss", "boss"):
                        drops = 2 if target.rank == "boss" else 1
                        for _ in range(drops):
                            symbol = random.choice(list(ITEM_TYPES.keys()))
                            items.append({"x": target.x, "y": target.y, "symbol": symbol})
                        messages.append("It drops something as it falls.")
                else:
                    messages.append(f"You hit the {target.name} for {player.attack}.")
            elif grid[ny][nx] != WALL:
                player.x, player.y = nx, ny
                picked = [i for i in items if i["x"] == nx and i["y"] == ny]
                for item in picked:
                    apply_item(player, item["symbol"], messages)
                    items.remove(item)
                if grid[ny][nx] == SHRINE:
                    pray_at_shrine(player, grid, nx, ny, depth, monsters, messages)
                if grid[ny][nx] == STAIRS:
                    boss_alive = any(m.alive and m.rank == "boss" for m in monsters)
                    if boss_alive:
                        messages.append("The stairs are sealed while the boss lives!")
                    else:
                        depth += 1
                        grid, monsters, items, explored, px, py = new_level(depth)
                        player.x, player.y = px, py
                        messages.append(f"You descend to depth {depth}.")
                        messages.extend(level_intro_messages(monsters))

            reveal(explored, player)

            for m in monsters:
                if not m.alive:
                    continue
                if in_fov(player.x, player.y, m.x, m.y, FOV_RADIUS + 2):
                    if abs(m.x - player.x) <= 1 and abs(m.y - player.y) <= 1:
                        damage = max(1, m.attack - player.defense)
                        player.hp -= damage
                        messages.append(f"The {m.name} hits you for {damage}.")
                    else:
                        occupied = {(o.x, o.y) for o in monsters if o.alive and o is not m}
                        occupied.add((player.x, player.y))
                        move_towards(m, player.x, player.y, grid, occupied)

            if player.hp <= 0:
                draw(stdscr, grid, explored, player, monsters, items, messages, depth)
                try:
                    stdscr.addstr(MAP_H + 5, 0, "You died. Press any key to exit.", curses.color_pair(5) | curses.A_BOLD)
                except curses.error:
                    pass
                stdscr.refresh()
                stdscr.getch()
                return


if __name__ == "__main__":
    curses.wrapper(main)
