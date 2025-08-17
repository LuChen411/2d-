import keyboard
import os,json

exits = False

def read_db(name):
    root = f'./{name}.json'
    if os.path.isfile(root):
        with open(root,'r',encoding='utf8') as jfil:
            return json.load(jfil)
    else:
        return {}
    
def write_db(name,data):
    root = f'./{name}.json'
    try:
        with open(root,'w',encoding='utf8') as jfil:
            json.dump(data,jfil,indent=2,ensure_ascii=False)
        return {"status":200}
    except Exception as e:
        return {"status":500,"error":str(e)}
    
maps = read_db("map")
world = maps["map"]

player = [2,3]

pm = False

def game_over(item):
    global exits
    end = maps["end"]
    if str(item) in end:
        os.system('cls' if os.name == 'nt' else "clear")
        print(end[str(item)])
        exits = True

def print_map():
    print("Press q to leave")
    global maps
    global world
    maps = read_db("map")
    world = maps["map"]
    end = maps["end"]
    b=False
    for y in range(len(world)):
        for x in range(len(world[y])):
            item = world[y][x]
            if x == player[0] and y == player[1]:
                if str(item) in end:
                    print("")
                    game_over(item)
                    b=True
                    break
                item = "M"
            try:
                print(f'{maps["obj"][str(item)] if item != "M" else "你"}',end=' ')
            except:
                print(f'※ ',end=' ')
        if b == True:
            break
        print("")


def move(direction):
    if exits == False:
        if direction == 'w':
            # if not player[1] - 1 <= 0:
            if not world[player[1]-1][player[0]] in maps["no"]:
                player[1] -= 1
        elif direction == 's':
            if not world[player[1]+1][player[0]] in maps["no"]:
                player[1] += 1
        elif direction == 'a':
            if not world[player[1]][player[0]-1] in maps["no"]:
                player[0] -= 1
        elif direction == 'd':
            if not world[player[1]][player[0]+1] in maps["no"]:
                player[0] += 1
        os.system("cls" if os.name == "nt" else "clear")
        print_map()

print_map()

keyboard.on_press_key('p',lambda _: (os.system("cls" if os.name == "nt" else "clear"),print_map()))
keyboard.on_press_key('w',lambda _: (move("w")))
keyboard.on_press_key('s',lambda _: (move("s")))
keyboard.on_press_key('a',lambda _: (move("a")))
keyboard.on_press_key('d',lambda _: (move("d")))

while True:
    if exits:
        break
    if keyboard.is_pressed("q"):
        break
