import pygame as pg
import sys
import random
import json
import time
import pickle

def relative_movement(a):
    if a == 0:
        x = 0
        y = 0
    elif a == 1:
        x = 1
        y = 0
    elif a == 2:
        x = 1
        y = 1
    elif a == 3:
        x = 0
        y = 1
    elif a == 4:
        x = -1
        y = 1
    elif a == 5:
        x = -1
        y = 0
    elif a == 6:
        x = -1
        y = -1
    elif a == 7:
        x = 0
        y = -1
    elif a == 8:
        x = 1
        y = -1
    return [x, y]  # +1  -1


def possible_movement(x, y):
    move = [0]
    if wall[x + 1 + 1][y + 1] == 0:
        move.append(1)
    if wall[x + 1][y + 1 + 1] == 0:
        move.append(3)
    if wall[x + 1 - 1][y + 1] == 0:
        move.append(5)
    if wall[x + 1][y + 1 - 1] == 0:
        move.append(7)

    if (1 in move) & (3 in move):
        if wall[x + 1 + 1][y + 1 + 1] == 0:
            move.append(2)
    if (3 in move) & (5 in move):
        if wall[x + 1 - 1][y + 1 + 1] == 0:
            move.append(4)
    if (5 in move) & (7 in move):
        if wall[x + 1 - 1][y + 1 - 1] == 0:
            move.append(6)
    if (7 in move) & (1 in move):
        if wall[x + 1 + 1][y + 1 - 1] == 0:
            move.append(8)
    return move  # 0 1 2 3 4 5 6 7 8
def evrist_one(st_x, st_y, fin_x, fin_y):
    del_x = abs(fin_x - st_x)
    del_y = abs(fin_y - st_y)
    if del_x > del_y:
        a = del_y * (2 ** 0.5) + (del_x - del_y) * 1
    else:
        a = del_x * (2 ** 0.5) + (del_y - del_x) * 1
    # a = (del_x**2 + del_y**2)**0.5
    return a

def evrist_all(st_pos, fin_pos):
    evr_1 = evrist_one(st_pos[0], st_pos[1], fin_pos[0], fin_pos[1])
    evr_2 = evrist_one(st_pos[2], st_pos[3], fin_pos[2], fin_pos[3])
    evr_sum = evr_1 + evr_2
    evr = [evr_sum, evr_1, evr_2]
    return evr

def straight_or_diagonal(st,fin):
    stop = 0.6 #вес простоя на этом такте
    start = 0.1 #вес простоя до начала движения
    if st in wait.keys():
        wai = wait[st]
        copy = True
    else:
        wai = (0, 0, 0, 0,)
        copy = False
    w1 = wai[0]
    w2 = wai[1]
    w3 = wai[2]
    w4 = wai[3]
    if abs(st[0] - fin[0]) + abs(st[1] - fin[1]) == 2:
        d1 = 2**0.5 + sdvig(wai, 0, start, stop)
        w1 = 0
        w3 = 0
    elif abs(st[0] - fin[0]) + abs(st[1] - fin[1]) == 1:
        d1 = 1 + sdvig(wai, 0, start, stop)
        w1 = 0
        w3 = 0
    else:
        if w3 == 0:
            d1 = stop
            w1 = 0
        elif w3 == 1:
            d1 = 0
            w1 += w3
        elif w3 == -1:
            d1 = start
            w1 += w3

    if abs(st[2] - fin[2]) + abs(st[3] - fin[3]) == 2:
        d2 = 2**0.5 + sdvig(wai, 1, start, stop)
        w4 = 0
        w2 = 0
    elif abs(st[2] - fin[2]) + abs(st[3] - fin[3]) == 1:
        d2 = 1 + sdvig(wai, 1, start, stop)
        w4 = 0
        w2 = 0
    else:
        if w4 == 0:
            d2 = stop
            w2 = 0
        elif w4 == 1:
            d2 = 0
            w2 += w4
        elif w4 == -1:
            d2 = start
            w2 += w4
    d = d1 + d2
    w = (w1, w2, w3, w4)
    end = [d, w]
    return end

def sdvig(wa, i, start, stop):
    sdv = 0
    if wa[i + 2] == 1:
        sdv = (wa[i]) * stop
    return sdv

def draw_way(neext, previous):
    x1_new = neext[0]
    y1_new = neext[1]
    x2_new = neext[2]
    y2_new = neext[3]

    x1 = previous[0]
    y1 = previous[1]
    x2 = previous[2]
    y2 = previous[3]
    line = [[x1_new, y1_new, x2_new, y2_new], [x1, y1, x2, y2]]
    return line





save = 'vrem_wall_'
# Считываем из хранилища
f = open(save, 'rb')
wall = pickle.load(f) # загружаем объект из файла

wall_one_time = []
need_del_wall = False
tics = 2
for i in range(len(wall)):
    for j in range(len(wall[i])):
        if wall[i][j] == -5:
            need_del_wall = True
            wall_one_time.append([i,j])
if not need_del_wall:
    tics = 0

# print(len(wall),len(wall[0]))
# for i in wall:
#     print(i)




max_dist = len(wall) * len(wall[0])
way = {}
turn = [[]]
dist = {}
wait = {}
line = []
step_to_step_rev = []
step_to_step = []

save = 'vrem_st_pos_'
# Считываем из хранилища
f = open(save, 'rb')
start_pos_pair = pickle.load(f) # загружаем объект из файла

save = 'vrem_fin_pos_'
# Считываем из хранилища
f = open(save, 'rb')
finish_pos_pair = pickle.load(f) # загружаем объект из файла


save = 'vrem_offset_'
# Считываем из хранилища
f = open(save, 'rb')
offset = pickle.load(f) # загружаем объект из файла

# offset = [0, 0]
print('START avoid collision')
# print('start_pos_pair',start_pos_pair)
# print('finish_pos_pair',finish_pos_pair)


poisk = True
start_pos_single = (start_pos_pair[0][0], start_pos_pair[0][1], start_pos_pair[1][0], start_pos_pair[1][1], tics)
finish_pos_single = (finish_pos_pair[0][0], finish_pos_pair[0][1], finish_pos_pair[1][0], finish_pos_pair[1][1], 0)
# wait[start_pos_single] = (0, 0, -1, -1)
wait[start_pos_single] = (0, 0, 0, 0)
way[start_pos_single] = -1
dist[start_pos_single] = 0
turn[0].append(evrist_all(start_pos_single, finish_pos_single)[0])
turn[0].append(evrist_all(start_pos_single, finish_pos_single)[0])
turn[0].append(start_pos_single)
#print(turn)

iterat = 0
while (len(turn) > 0) & (poisk == True):
    turn.sort()
    pos_now_single = turn[0][2]
    combinations = []
    r1_move = []
    r2_move = []
    x1 = turn[0][2][0]
    y1 = turn[0][2][1]
    x2 = turn[0][2][2]
    y2 = turn[0][2][3]
    tic = turn[0][2][4]
    if tic == 0:
        for pos in wall_one_time:
            wall[pos[0]][pos[1]] = 0
    else:
        for pos in wall_one_time:
            wall[pos[0]][pos[1]] = -5


    pos_now_pair = [[x1, y1], [x2, y2]]
    r1_move = possible_movement(x1, y1)
    r2_move = possible_movement(x2, y2)
    for a1 in range(len(r1_move)):
        for a2 in range(len(r2_move)):
            combinations.append([r1_move[a1], r2_move[a2]])
    if start_pos_single[4] == False:
        del combinations[0]
    for el in combinations:
        x1_otn, y1_otn = relative_movement(el[0])
        x2_otn, y2_otn = relative_movement(el[1])

        x1_new = x1 + x1_otn
        y1_new = y1 + y1_otn
        x2_new = x2 + x2_otn
        y2_new = y2 + y2_otn
        pos_next_pair = [[x1_new, y1_new], [x2_new, y2_new]]
        if (abs(x1 - x2) < 3) & (abs(y1 - y2) < 3):
            if (pos_next_pair[0] == pos_next_pair[1]):
                continue
            if (pos_next_pair[0] == pos_now_pair[1]) & (pos_next_pair[1] == pos_now_pair[0]):
                continue
            if (el[0] != 0) | (el[1] != 0):
                if ((abs(x1 - x2) + abs(y1 - y2)) == 1):
                    if (el[0] == 0) | (el[1] == 0):
                        if x1 == x2:
                            if y1_new == y2_new:
                                continue
                        else:  # y1 == y2
                            if x1_new == x2_new:
                                continue
                    else:  # (el[0] != 0) & (el[1] != 0):
                        if ((abs(x1_new - x2_new) + abs(y1_new - y2_new)) == 1):
                            if (abs(x1 + y1 - x1_new - y1_new) == 2) & (
                                    abs(x2 + y2 - x2_new - y2_new) == 0):  # рядом стоим крестом летим
                                continue
                            elif (abs(x1 + y1 - x1_new - y1_new) == 0) & (
                                    abs(x2 + y2 - x2_new - y2_new) == 2):  # рядом стоим крестом летим
                                continue
                            if (pos_now_pair[0] == pos_next_pair[1]) | (pos_now_pair[1] == pos_next_pair[0]):
                                if x1 == x2:
                                    if y1_new == y2_new:
                                        continue
                                elif y1 == y2:
                                    if x1_new == x2_new:
                                        continue
                        elif ((abs(x1_new - x2_new) + abs(y1_new - y2_new)) == 2):
                            if (pos_now_pair[0] == pos_next_pair[1]):
                                if x1 == x2:
                                    if y1_new == y2:
                                        continue
                                elif y1 == y2:
                                    if x1_new == x2:
                                        continue

                            elif (pos_now_pair[1] == pos_next_pair[0]):
                                if x1 == x2:
                                    if y1 == y2_new:
                                        continue
                                elif y1 == y2:
                                    if x1 == x2_new:
                                        continue
                            if x1 == x2:### 2 new
                                if y1_new == y2_new:
                                    continue
                            elif y1 == y2:
                                if x1_new == x2_new:
                                    continue
                        ######## newww
                        elif (round(((x1_new - x2_new) ** 2 + (y1_new - y2_new) ** 2) ** 0.5, 3) == 2.236):
                            if ((abs(x1_new - x2) + abs(y1_new - y2)) == 1) & (
                                    (abs(x1 - x2_new) + abs(y1 - y2_new)) == 1):
                                continue
                elif (abs(x1 - x2) == 1) & (abs(y1 - y2) == 1):
                    if (el[0] != 0) & (el[1] != 0):
                        if pos_next_pair[0] == pos_now_pair[1]:
                            if ((abs(x1_new - x2_new) + abs(y1_new - y2_new)) == 1):
                                if (x2_new == x1) | (y2_new == y1):
                                    continue
                        elif pos_next_pair[1] == pos_now_pair[0]:
                            if ((abs(x1_new - x2_new) + abs(y1_new - y2_new)) == 1):
                                if (x1_new == x2) | (y1_new == y2):
                                    continue
                ####### newwww
                elif (abs(x1 - x2) == 0) & (abs(y1 - y2) == 2):
                    if y1_new == y2_new:
                        if (abs(x1_new - x2_new) == 1):
                            continue
                elif (abs(x1 - x2) == 2) & (abs(y1 - y2) == 0):
                    if x1_new == x2_new:
                        if (abs(y1_new - y2_new) == 1):
                            continue

                ### new
                elif round(((x1 - x2) ** 2 + (y1 - y2) ** 2) ** 0.5, 3) == 2.236:
                    if (el[0] != 0) & (el[1] != 0):
                        if ((abs(x1_new - x2_new) + abs(y1_new - y2_new)) == 1):
                            if ((abs(x1_new - x2) + abs(y1_new - y2)) == 1) & (
                                    (abs(x1 - x2_new) + abs(y1 - y2_new)) == 1):
                                continue

        tic = turn[0][2][4]
        if tic > 0:
            tic -= 1

        pos_new_single = (x1_new, y1_new, x2_new, y2_new, tic)

        one_step = straight_or_diagonal(pos_now_single,pos_new_single)

        add = False
        if pos_new_single not in dist.keys():
            add = True
        elif (dist[pos_new_single] > dist[pos_now_single] + one_step[0]):
            add = True
        if add:
            dist[pos_new_single] = dist[pos_now_single] + one_step[0]
            way[pos_new_single] = pos_now_single
            evrist = evrist_all(pos_new_single, finish_pos_single)


            if one_step[1] !=  (0,0,0,0):
                wait[pos_new_single] = one_step[1]

            if ([pos_new_single[0],pos_new_single[1]] == finish_pos_pair[0]) | \
                    ([pos_new_single[2],pos_new_single[3]] == finish_pos_pair[1]):
                if evrist[0] == 0:
                    poisk = False
                vr = list(one_step[1])
                if ([pos_new_single[0],pos_new_single[1]] == finish_pos_pair[0]):
                    vr[2] = 1
                if ([pos_new_single[2],pos_new_single[3]] == finish_pos_pair[1]):
                    vr[3] = 1
                wait[pos_new_single] = tuple(vr)

            turn_add = [evrist[0] + dist[pos_new_single],evrist[0] , pos_new_single]
            for j in range(len(turn)):
                if turn[j][2] == turn_add[2]:
                    if turn[j][0] > turn_add[0]:
                        turn[j] = turn_add
                        break
                    else:
                        break
            else:
                turn.append(turn_add)


    del turn[0]
    iterat +=1
    # for i in wall:
    #     print(i)
    #print(iterat, len(turn), len(way))




neext = finish_pos_single
while way[neext] != -1:
    previous = way[neext]
    line.append(draw_way(neext, previous))
    step_to_step_rev.append(neext)
    neext = previous
step_to_step_rev.append(neext)
for i in range(len(step_to_step_rev)-1, 0-1, -1):
    step_to_step.append(step_to_step_rev[i])
vreeem = 0
#print(len(step_to_step)-1)

step_to_step_offset = []
for i in range(len(step_to_step)):
    step_to_step_offset.append([step_to_step[i][0]+offset[0], step_to_step[i][1]+offset[1], step_to_step[i][2]+offset[0], step_to_step[i][3]+offset[1]])

for i in step_to_step_offset:
    print(i)

finish_pos_pair_offset = [[finish_pos_pair[0][0]+offset[0], finish_pos_pair[0][1]+offset[1]], [finish_pos_pair[1][0]+offset[0], finish_pos_pair[1][1]+offset[1]]]
print('fin_offs', finish_pos_pair_offset)
print('fin', finish_pos_pair)
for i in range(len(step_to_step_offset)):
    if ((finish_pos_pair_offset[0] == [step_to_step_offset[i][0],step_to_step_offset[i][1]]) | (finish_pos_pair_offset[1] == [step_to_step_offset[i][2],step_to_step_offset[i][3]])):
        print('Stop + del')
        print(step_to_step_offset[i+1:])
        # del step_to_step_offset[i+1:]
        break
else:
    print('Stop avoid collision')

# for i in step_to_step_offset:
#     print(i)




save = 'vrem_new_way_'
# Запись в файл
f = open(save, 'wb')
pickle.dump(step_to_step_offset, f)  # помещаем объект в файл
f.close()

