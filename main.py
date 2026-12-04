# This is main file of the Tetris game

import pygame
import random
import asyncio

pygame.init()

screen = pygame.display.set_mode((640, 800))
pygame.display.set_caption("Tetris")

clock = pygame.time.Clock()
running = True

speed = 96
setspeed = 0.15
fps = 60
timer = 0

y_block = -36
x_block = 204

switch = 'on'
waitingIS = True
nextstep = False
forced = False
per = True
lap = 1
blocks = {}
all_blocks = {}
timer2 = 0
touch = 764
count = 1.5
num = 0
score = 0
first_lap = True
gameover = False
shape_rotate_right = False
shape_rotate_left = False

nexttoblockP = False
nexttoblockL = False

font1 = pygame.font.SysFont(None, 40)
font2 = pygame.font.SysFont(None, 48)
font3 = pygame.font.SysFont(None, 64)
font4 = pygame.font.SysFont(None, 100)
text1 = font1.render('SCORE:', True, (255, 213, 0))
text3 = font3.render('TETRIS', False, (255, 184, 0))


def new_block(lap):
    switch = 'on'
    waitingIS = True
    nextstep = False
    forced = False
    per = True
    timer = 0
    y_block = -36
    x_block = 204
    timer2 = 0
    lap += 1
    touch = 725
    return switch, waitingIS, nextstep, forced, per, timer, y_block, x_block, timer2, lap, touch


def colision(all_blocks, y_block, x_block, chosen_shape):
    biggest = max(y for x, y in chosen_shape)
    touch = 725 - biggest
    touches = {}
    block_dis = {}
    number = 0
    for x, y in chosen_shape:
        act_x = x + x_block
        act_y = y + y_block
        for block in all_blocks.values():
            if act_x == block['x'] and act_y < block['y']:
                number += 1
                if (block['y'] - 40) - y < 725:
                    touches[number] = (block['y'] - 40) - y

    return touch, touches, block_dis


def nextblock(all_blocks, x_block, y_block, chosen_shape):
    nexttoblockP = False
    nexttoblockL = False
    for x, y in chosen_shape:
        act_x = x_block + x
        act_y = y_block + y

        for block in all_blocks.values():

            if act_x - 40 == block['x'] and (act_y < block['y'] + 40 and act_y + 40 > block['y']):
                nexttoblockL = True
            if act_x + 40 == block['x'] and (act_y < block['y'] + 40 and act_y + 40 > block['y']):
                nexttoblockP = True

    return nexttoblockP, nexttoblockL


def destroy(all_blocks, score):
    rows_to_destroy = []
    sorted_blocks = dict(sorted(all_blocks.items(), key=lambda item: item[1]['y'], reverse=True))
    for block in all_blocks.values():
        count = sum(1 for block2 in all_blocks.values() if block2['y'] == block['y'])
        if count >= 11 and block['y'] not in rows_to_destroy:
            rows_to_destroy.append(block['y'])
            score += 500

    for key in list(all_blocks.keys()):
        if all_blocks[key]['y'] in rows_to_destroy:
            del all_blocks[key]
    if rows_to_destroy:
        for block in all_blocks.values():
            blocks_above = sum(1 for row in rows_to_destroy if block['y'] < row)
            block['y'] += 40 * blocks_above
    return all_blocks, score
'''
    for row in rows_to_destroy:
            for block in sorted_blocks.values():
                if block['y'] < row:
                    while block['y'] < 725:
                        if any(
                            other['x'] == block['x'] and block['y'] + 40 == other['y']
                            for other in all_blocks.values()
                            if block is not other
                        ):
                            break
                        block['y'] += 40
'''

colors = [
    (0, 229, 255),
    (255, 213, 0),
    (170, 0, 255),
    (0, 214, 91),
    (255, 48, 48),
    (36, 107, 253),
    (255, 140, 0),
    (255, 79, 163),
    (168, 230, 0),
    (255, 184, 0),
    (53, 191, 255),
    (213, 0, 249)
]

shapes = {
    "I": [(0, 0), (40, 0), (80, 0), (120, 0)],
    "O": [(0, 0), (40, 0), (0, 40), (40, 40)],
    "T": [(0, 0), (40, 0), (80, 0), (40, 40)],
    "L": [(0, 0), (0, 40), (0, 80), (40, 80)],
    "J": [(40, 0), (40, 40), (40, 80), (0, 80)],
    "S": [(40, 0), (80, 0), (0, 40), (40, 40)],
    "Z": [(0, 0), (40, 0), (40, 40), (80, 40)],

    # bonus
    "U": [(0, 0), (80, 0), (0, 40), (40, 40), (80, 40)],
    "V": [(0, 0), (0, 40), (0, 80), (40, 80), (80, 80)],
    "W": [(0, 0), (0, 40), (40, 40), (40, 80), (80, 80)],
}

rows = {}


def rotate_right(chosen_shape, x_block, y_block, all_blocks):
    rotated = [(-y, x) for x, y in chosen_shape]
    min_x = min(x for x, y in rotated)
    min_y = min(y for x, y in rotated)

    if all((x - min_x + x_block) <= 404 and (x - min_x + x_block) >= 4 for x, y in rotated):
        if any(x - min_x + x_block == block['x'] and block['y'] <= y - min_y + y_block <= block['y'] + 40 for x, y in rotated for block in all_blocks.values()):
            return chosen_shape
        if any(y - min_y + y_block >= 685 for x, y in rotated):
            return chosen_shape
        else:
            chosen_shape = [(x - min_x, y - min_y) for x, y in rotated]
    return chosen_shape


def rotate_left(chosen_shape, x_block, y_block, all_blocks):
    rotated = [(y, -x) for x, y in chosen_shape]
    min_x = min(x for x, y in rotated)
    min_y = min(y for x, y in rotated)

    if all((x - min_x + x_block) <= 404 and (x - min_x + x_block) >= 4 for x, y in rotated):
        if any(x - min_x + x_block == block['x'] and block['y'] <= y - min_y + y_block <= block['y'] + 40 for x, y in rotated for block in all_blocks.values()):
            return chosen_shape
        if any(y - min_y + y_block >= 685 for x, y in rotated):
            return chosen_shape
        else:
            chosen_shape = [(x - min_x, y - min_y) for x, y in rotated]
    return chosen_shape


def choose_shape(shapes):
    random_shape = random.choice(list(shapes))
    chosen_shape = shapes[random_shape]
    return chosen_shape


def add_block(x_block, y_block, color, num, chosen_shape):
    for x, y in chosen_shape:
        num += 1
        all_blocks[f'block{num}'] = {}
        all_blocks[f'block{num}']['x'] = x_block + x
        all_blocks[f'block{num}']['y'] = y_block + y
        all_blocks[f'block{num}']['color'] = color
    return all_blocks, num


def render_text(score):
    text2 = font2.render(str(score), True, (250, 250, 250))
    screen.blit(text1, (460, 72))
    screen.blit(text2, (460, 104))
    screen.blit(text3, (460, 8))

def render_nextblock(next_chosen_shape):
    for x, y in next_chosen_shape:
        size = 30
        x_block = 500 + (x // 40) * size
        y_block = 230 + (y // 40) * size
        pygame.draw.rect(screen, (250, 250, 250), (x_block, y_block, size, size))
        pygame.draw.rect(screen, (0, 0, 0), (x_block, y_block, size, size), 2)

def render_falling(chosen_shape, x_block, y_block, color):
    for x, y in chosen_shape:
        pygame.draw.rect(screen, (color), (x_block + x, y_block + y, 40, 40))
        pygame.draw.rect(screen, (0, 0, 0), (x_block + x, y_block + y, 40, 40), 2)


def render(all_blocks):
    for block in all_blocks.values():
        pygame.draw.rect(screen, (block['color']), (block['x'], block['y'], 40, 40))
        pygame.draw.rect(screen, (0, 0, 0), (block['x'], block['y'], 40, 40), 2)


def render_fall(y_block, x_block, chosen_shape, touches, touch):
    base_x = x_block
    if touches:
        base_y = min([touch] + list(touches.values()))
    else:
        base_y = touch

    for x, y in chosen_shape:
        old_x = x + base_x
        old_y = y + base_y
        pygame.draw.rect(screen, (250, 250, 250), (old_x, old_y, 40, 40), 2)

def game_over(all_blocks):
  if any(block['y'] <= 30 for block in all_blocks.values()):
    gameover = True
    text4 = font4.render('GAME OVER', False, (255, 0, 0))
    screen.blit(text4, (10, 360))
  else:
    gameover = False
    
  return gameover
  
# HERE ENDS CONFIG AND BEGINS GAME RUNNING ENGINE

async def main():
    global running, switch, waitingIS, nextstep, forced, per
    global timer, timer2, y_block, x_block, touch, lap
    global first_lap, chosen_shape, next_chosen_shape, color
    global gameover, all_blocks, num, score
    global shape_rotate_right, shape_rotate_left

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN and nextstep == True:
                    forced = True
                if event.key == pygame.K_DOWN and nextstep == True:
                    shape_rotate_right = True
                if event.key == pygame.K_UP and nextstep == True:
                    shape_rotate_left = True
    
        dt = clock.tick(fps) / 1000
        await asyncio.sleep(0)
        keys = pygame.key.get_pressed()
    
#        real_fps = clock.get_fps()
#        print(f'\r{round(real_fps)}fps', end='', flush=True)
    
        screen.fill((0, 0, 0))
    
        if gameover == False:
            if first_lap == True:
                chosen_shape = choose_shape(shapes)
            if switch == 'on':
                if waitingIS == True:
                    waiting = random.randint(1, 5)
                    color = random.choice(colors)
                    waitingIS = False
                    first_lap = False
                    next_chosen_shape = choose_shape(shapes)
                timer += dt
            if timer > waiting:
                switch = 'off'
                nextstep = True
        
            if nextstep == True:
                if y_block < 725 and per == True:
                    y_block += speed * dt
                    timer2 += dt
                    nexttoblockP, nexttoblockL = nextblock(all_blocks, x_block, y_block, chosen_shape)
                    if (max(x for x, y in chosen_shape) + x_block < 404) and nexttoblockP == False:
                        if timer2 >= setspeed:
                            if keys[pygame.K_RIGHT]:
                                x_block += 40
                                timer2 = 0
                    if x_block > 4 and nexttoblockL == False:
                        if timer2 >= setspeed:
                            if keys[pygame.K_LEFT]:
                                x_block -= 40
                                timer2 = 0
        
                    if shape_rotate_right == True:
                        shape_rotate_right = False
                        chosen_shape = rotate_right(chosen_shape, x_block, y_block, all_blocks)
        
                    if shape_rotate_left == True:
                        shape_rotate_left = False
                        chosen_shape = rotate_left(chosen_shape, x_block, y_block, all_blocks)
        
                    touch, touches, block_dis = colision(all_blocks, y_block, x_block, chosen_shape)
                    render_falling(chosen_shape, x_block, y_block, color)
                    render_fall(y_block, x_block, chosen_shape, touches, touch)
        
                if per == True and (y_block >= touch or any(y + y_block >= t for x, y in chosen_shape for t in touches.values())):
                    per = False
                    if touches:
                        y_block = min([touch] + list(touches.values()))
                    else:
                        y_block = touch
        
                    all_blocks, num = add_block(x_block, y_block, color, num, chosen_shape)
                    chosen_shape = next_chosen_shape
                  
                    switch, waitingIS, nextstep, forced, per, timer, y_block, x_block, timer2, lap, touch = new_block(lap)
        
                if forced == True and per == True:
                    per = False
                    if touches:
                        y_block = min([touch] + list(touches.values()))
                    else:
                        y_block = touch
        
                    all_blocks, num = add_block(x_block, y_block, color, num, chosen_shape)
                    chosen_shape = next_chosen_shape
                    
        
                    switch, waitingIS, nextstep, forced, per, timer, y_block, x_block, timer2, lap, touch = new_block(lap)
        
            render(all_blocks)
            render_nextblock(next_chosen_shape)
            all_blocks, score = destroy(all_blocks, score)
    
        pygame.draw.rect(screen, (250, 250, 250), (0, 0, 450, 770), 5)
        pygame.draw.rect(screen, (211, 211, 211), (455, 0, 185, 770), 5)
        pygame.draw.rect(screen, (211, 211, 211), (463, 190, 170, 170), 5)
        gameover = game_over(all_blocks)
        render_text(score)
      
        pygame.display.update([
            (0, 0, 450, 770),
            (455, 0, 185, 770)
        ])
    
    pygame.quit()
asyncio.run(main())
