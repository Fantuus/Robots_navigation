import pygame as pg
import sys
import random
import time
import pickle
from importlib import reload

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
        a = del_y * (2**0.5) + (del_x - del_y) * 1
    else:
        a = del_x * (2**0.5) + (del_y - del_x) * 1
    # a = (del_x**2 + del_y**2)**0.5
    return a

def evrist_all(st_pos, fin_pos):
    if st_pos[10] != len(fin_pos[0]):
        pair_fin_1 = fin_pos[0][st_pos[10]]
        evr_1 = evrist_one(st_pos[0], st_pos[1], pair_fin_1[0], pair_fin_1[1])
        for i in range(st_pos[10],len(fin_pos[0])-1):
            evr_1 += evrist_one(fin_pos[0][i][0], fin_pos[0][i][1], fin_pos[0][i+1][0], fin_pos[0][i+1][1])
    else:
        evr_1 = evrist_one(st_pos[0], st_pos[1], fin_pos[0][-1][0], fin_pos[0][-1][1])

    if st_pos[11] != len(fin_pos[1]):
        pair_fin_2 = fin_pos[1][st_pos[11]]
        evr_2 = evrist_one(st_pos[2], st_pos[3], pair_fin_2[0], pair_fin_2[1])
        for i in range(st_pos[11],len(fin_pos[1])-1):
            evr_2 += evrist_one(fin_pos[1][i][0], fin_pos[1][i][1], fin_pos[1][i+1][0], fin_pos[1][i+1][1])
    else:
        evr_2 = evrist_one(st_pos[2], st_pos[3], fin_pos[1][-1][0], fin_pos[1][-1][1])

    if st_pos[12] != len(fin_pos[2]):
        pair_fin_3 = fin_pos[2][st_pos[12]]
        evr_3 = evrist_one(st_pos[4], st_pos[5], pair_fin_3[0], pair_fin_3[1])
        for i in range(st_pos[12],len(fin_pos[2])-1):
            evr_3 += evrist_one(fin_pos[2][i][0], fin_pos[2][i][1], fin_pos[2][i+1][0], fin_pos[2][i+1][1])
    else:
        evr_3 = evrist_one(st_pos[4], st_pos[5], fin_pos[2][-1][0], fin_pos[2][-1][1])

    if st_pos[13] != len(fin_pos[3]):
        pair_fin_4 = fin_pos[3][st_pos[13]]
        evr_4 = evrist_one(st_pos[6], st_pos[7], pair_fin_4[0], pair_fin_4[1])
        for i in range(st_pos[13],len(fin_pos[3])-1):
            evr_4 += evrist_one(fin_pos[2][i][0], fin_pos[2][i][1], fin_pos[2][i+1][0], fin_pos[2][i+1][1])
    else:
        evr_4 = evrist_one(st_pos[6], st_pos[7], fin_pos[2][-1][0], fin_pos[2][-1][1])

    if st_pos[14] != len(fin_pos[4]):
        pair_fin_5 = fin_pos[4][st_pos[14]]
        evr_5 = evrist_one(st_pos[8], st_pos[9], pair_fin_5[0], pair_fin_5[1])
        for i in range(st_pos[14],len(fin_pos[4])-1):
            evr_5 += evrist_one(fin_pos[2][i][0], fin_pos[2][i][1], fin_pos[2][i+1][0], fin_pos[2][i+1][1])
    else:
        evr_5 = evrist_one(st_pos[8], st_pos[9], fin_pos[2][-1][0], fin_pos[2][-1][1])
    evr_sum = evr_1 + evr_2 + evr_3 + evr_4 + evr_5
    evr = [evr_sum, evr_1, evr_2, evr_3, evr_4, evr_5]
    return evr
def straight_or_diagonal_one(st,fin):
    del_x = abs(st[0] - fin[0])
    del_y = abs(st[1] - fin[1])
    a = (del_x ** 2 + del_y ** 2) ** 0.5
    return a

def straight_or_diagonal(st,fin):
    stop = 0.6 #вес простоя на этом такте
    start = 0 #вес простоя до начала движения
    if st in wait.keys():
        wai = wait[st]
        copy = True
    else:
        wai = (0, 0, 0, 0, 0, 0)
        copy = False

    w1 = wai[0]
    w2 = wai[1]
    w3 = wai[2]
    w4 = wai[3]
    w5 = wai[4]
    w6 = wai[5]
    if abs(st[0] - fin[0]) + abs(st[1] - fin[1]) == 2:
        d1 = 2**0.5 + sdvig(wai, 0, start, stop)
        w1 = 0
        w4 = 0
    elif abs(st[0] - fin[0]) + abs(st[1] - fin[1]) == 1:
        d1 = 1 + sdvig(wai, 0, start, stop)
        w1 = 0
        w4 = 0
    else:
        if w4 == 0:
            d1 = stop
            w1 = 0
        elif w4 == 1:
            d1 = 0
            w1 += w4
        elif w4 == -1:
            d1 = start
            w1 += w4

    if abs(st[2] - fin[2]) + abs(st[3] - fin[3]) == 2:
        d2 = 2**0.5 + sdvig(wai, 1, start, stop)
        w5 = 0
        w2 = 0
    elif abs(st[2] - fin[2]) + abs(st[3] - fin[3]) == 1:
        d2 = 1 + sdvig(wai, 1, start, stop)
        w5 = 0
        w2 = 0
    else:
        if w5 == 0:
            d2 = stop
            w2 = 0
        elif w5 == 1:
            d2 = 0
            w2 += w5
        elif w5 == -1:
            d2 = start
            w2 += w5

    if abs(st[4] - fin[4]) + abs(st[5] - fin[5]) == 2:
        d3 = 2**0.5 + sdvig(wai, 2, start, stop)
        w6 = 0
        w3 = 0
    elif abs(st[4] - fin[4]) + abs(st[5] - fin[5]) == 1:
        d3 = 1 + sdvig(wai, 2, start, stop)
        w6 = 0
        w3 = 0
    else:
        if w6 == 0:
            d3 = stop
            w3 = 0
        elif w6 == 1:
            d3 = 0
            w3 += w6
        elif w6 == -1:
            d3 = start
            w3 += w6

    d = d1 + d2 + d3

    w = (w1, w2, w3, w4, w5, w6)
    end = [d, w]
    return end

def sdvig(wa, i, start, stop):
    sdv = 0
    if wa[i + 3] == 1:
        sdv = (wa[i]) * stop
    return sdv

def draw_way(neext, previous):
    x1_new = neext[0]
    y1_new = neext[1]

    x1 = previous[0]
    y1 = previous[1]
    line = [[x1_new, y1_new], [x1, y1]]
    return line

def draw_wall():
    for i in range(len(wall)):
        for j in range(len(wall[i])):
            if wall[i][j] == 1:
                pg.draw.rect(wind, BLACK, ((i - 1) * step, (j - 1) * step, step, step))
    return

def draw_move_robots(st,fin, dir = 0):
    if fin[0] != st[0]:
        offset_x_1 = fin[0] - st[0]
    else:
        offset_x_1 = 0
    if fin[1] != st[1]:
        offset_y_1 = fin[1] - st[1]
    else:
        offset_y_1 = 0

    if fin[2] != st[2]:
        offset_x_2 = fin[2] - st[2]
    else:
        offset_x_2 = 0
    if fin[3] != st[3]:
        offset_y_2 = fin[3] - st[3]
    else:
        offset_y_2 = 0

    if fin[4] != st[4]:
        offset_x_3 = fin[4] - st[4]
    else:
        offset_x_3 = 0
    if fin[5] != st[5]:
        offset_y_3 = fin[5] - st[5]
    else:
        offset_y_3 = 0

    if fin[6] != st[6]:
        offset_x_4 = fin[6] - st[6]
    else:
        offset_x_4 = 0
    if fin[7] != st[7]:
        offset_y_4 = fin[7] - st[7]
    else:
        offset_y_4 = 0

    if fin[8] != st[8]:
        offset_x_5 = fin[8] - st[8]
    else:
        offset_x_5 = 0
    if fin[9] != st[9]:
        offset_y_5 = fin[9] - st[9]
    else:
        offset_y_5 = 0

    x1_prev = st[0] * step + step // 4
    y1_prev = st[1] * step + step // 4
    x2_prev = st[2] * step + step // 4
    y2_prev = st[3] * step + step // 4
    x3_prev = st[4] * step + step // 4
    y3_prev = st[5] * step + step // 4
    x4_prev = st[6] * step + step // 4
    y4_prev = st[7] * step + step // 4
    x5_prev = st[8] * step + step // 4
    y5_prev = st[9] * step + step // 4

    sp = []
    for i in range(len(start_pos_pair)):
        sp.append([start_pos_pair[i][0]*step + step // 2, start_pos_pair[i][1]*step + step // 2])
    fp = finish_pos_pair
    for i in range(step):
        wind.fill(WHITE, (x1_prev- step//4, y1_prev-step//4, step, step))
        wind.fill(WHITE, (x2_prev- step//4, y2_prev-step//4, step, step))
        wind.fill(WHITE, (x3_prev-step//4, y3_prev-step//4, step, step))
        wind.fill(WHITE, (x4_prev-step//4, y4_prev-step//4, step, step))
        wind.fill(WHITE, (x5_prev-step//4, y5_prev-step//4, step , step))
        pg.draw.circle(wind, RED, sp[0], step // 8)
        pg.draw.circle(wind, GREEN, sp[1], step // 8)
        pg.draw.circle(wind, BLUE, sp[2], step // 8)
        pg.draw.circle(wind, PINK, sp[3], step // 8)
        pg.draw.circle(wind, ORANGE, sp[4], step // 8)
        for j in range(len(fp[0])):
            pg.draw.rect(wind, RED_D, (fp[0][j][0] * step + step // 8, fp[0][j][1] * step + step // 8,
                                       step // 8 * 6,step // 8 * 6), 2)
        for j in range(len(fp[1])):
            pg.draw.rect(wind, GREEN_D, (fp[1][j][0] * step + step // 8, fp[1][j][1] * step + step // 8,
                                       step // 8 * 6, step // 8 * 6), 2)
        for j in range(len(fp[2])):
            pg.draw.rect(wind, BLUE_D, (fp[2][j][0] * step + step // 8, fp[2][j][1] * step + step // 8,
                                       step // 8 * 6,step // 8 * 6), 2)
        for j in range(len(fp[3])):
            pg.draw.rect(wind, PINK_D, (fp[3][j][0] * step + step // 8, fp[3][j][1] * step + step // 8,
                                       step // 8 * 6,step // 8 * 6), 2)
        for j in range(len(fp[4])):
            pg.draw.rect(wind, ORANGE_D, (fp[4][j][0] * step + step // 8, fp[4][j][1] * step + step // 8,
                                       step // 8 * 6,step // 8 * 6), 2)
        x1_prev += offset_x_1
        y1_prev += offset_y_1
        x2_prev += offset_x_2
        y2_prev += offset_y_2
        x3_prev += offset_x_3
        y3_prev += offset_y_3
        x4_prev += offset_x_4
        y4_prev += offset_y_4
        x5_prev += offset_x_5
        y5_prev += offset_y_5
        pg.draw.rect(wind, RED, (x1_prev, y1_prev, step // 2, step // 2))
        pg.draw.rect(wind, GREEN, (x2_prev, y2_prev, step // 2, step // 2))
        pg.draw.rect(wind, BLUE, (x3_prev, y3_prev, step // 2, step // 2))
        pg.draw.rect(wind, PINK, (x4_prev, y4_prev, step // 2, step // 2))
        pg.draw.rect(wind, ORANGE, (x5_prev, y5_prev, step // 2, step // 2))
        if dir == 0:
            pg.draw.line(wind, RED, [int(x1_prev + step//4), int(y1_prev + step//4)],  [int(x1_prev + offset_x_1*180 + step//4), int(y1_prev + offset_y_1* 180 + step//4)],3)
            pg.draw.line(wind, GREEN, [int(x2_prev + step // 4), int(y2_prev + step // 4)],[int(x2_prev + offset_x_2 * 180 + step // 4), int(y2_prev + offset_y_2 * 180 + step // 4)], 3)
            pg.draw.line(wind, BLUE, [int(x3_prev + step // 4), int(y3_prev + step // 4)],[int(x3_prev + offset_x_3 * 180 + step // 4), int(y3_prev + offset_y_3 * 180 + step // 4)], 3)
            pg.draw.line(wind, PINK, [int(x4_prev + step // 4), int(y4_prev + step // 4)],[int(x4_prev + offset_x_4 * 180 + step // 4), int(y4_prev + offset_y_4 * 180 + step // 4)], 3)
            pg.draw.line(wind, ORANGE, [int(x5_prev + step // 4), int(y5_prev + step // 4)],[int(x5_prev + offset_x_5 * 180 + step // 4), int(y5_prev + offset_y_5 * 180 + step // 4)], 3)

        pg.display.update()
        time.sleep(0.001)
    return

def cost(line):
    s = 0
    for i in range(len(line)):
        s += ((line[i][0][0] - line[i][1][0])**2 + (line[i][0][1] - line[i][1][1])**2)**0.5
    return s

def split_line(line):
    line_big = []
    for i in range(len(line)):
        x_st = line[i][0][0]
        y_st = line[i][0][1]
        x_fin = line[i][1][0]
        y_fin = line[i][1][1]
        vel = line[i][0][3]
        del_x = x_fin - x_st
        del_y = y_fin - y_st
        if vel == 1:
            diag = (del_x ** 2 + del_y ** 2) ** 0.5
        elif vel == 2:
            diag = (del_x ** 2 + del_y ** 2) ** 0.5
            if diag == 1:
                diag = 2 ** 0.5
        for j in range(int(div * diag)):  # дробление
            x_old = x_st + del_x / div / diag * j
            x_new = x_st + del_x / div / diag * (j + 1)
            y_old = y_st + del_y / div / diag * j
            y_new = y_st + del_y / div / diag * (j + 1)
            line_big.append([[x_old, y_old, i, vel], [x_new, y_new, i+1, vel]])
        if diag == 0:
            x_old = x_st
            x_new = x_st
            y_old = y_st
            y_new = y_st
            for j in range(int(div * 2 ** 0.5)):
                line_big.append([[x_old, y_old, i, vel], [x_new, y_new, i+1, vel]])

    return line_big

def move_together():
    len_1 = len(line_1_big)
    len_2 = len(line_2_big)
    len_3 = len(line_3_big)
    len_4 = len(line_4_big)
    len_5 = len(line_5_big)
    print(len_1,len_2,len_3,len_4,len_5, 'line big')
    max_len = max(len_1, len_2, len_3, len_4, len_5)
    line = []
    for i in range(max_len):
        if i < len_1:
            x1_r , y1_r, ind_1_r, v = line_1_big[i][1]
            x1_l, y1_l, ind_1_l, v = line_1_big[i][0]
        else:
            x1_r, y1_r, ind_1_r, v = line_1_big[-1][-1]
            x1_l, y1_l, ind_1_l, v = line_1_big[-1][-1]

        if i < len_2:
            x2_r , y2_r, ind_2_r, v = line_2_big[i][1]
            x2_l, y2_l, ind_2_l, v = line_2_big[i][0]
        else:
            x2_r, y2_r, ind_2_r, v = line_2_big[-1][-1]
            x2_l, y2_l, ind_2_l, v = line_2_big[-1][-1]

        if i < len_3:
            x3_r , y3_r, ind_3_r, v = line_3_big[i][1]
            x3_l, y3_l, ind_3_l, v = line_3_big[i][0]
        else:
            x3_r, y3_r, ind_3_r, v = line_3_big[-1][-1]
            x3_l, y3_l, ind_3_l, v = line_3_big[-1][-1]

        if i < len_4:
            x4_r , y4_r, ind_4_r, v = line_4_big[i][1]
            x4_l, y4_l, ind_4_l, v = line_4_big[i][0]
        else:
            x4_r, y4_r, ind_4_r, v = line_4_big[-1][-1]
            x4_l, y4_l, ind_4_l, v = line_4_big[-1][-1]

        if i < len_5:
            x5_r , y5_r, ind_5_r, v = line_5_big[i][1]
            x5_l, y5_l, ind_5_l, v = line_5_big[i][0]
        else:
            x5_r, y5_r, ind_5_r, v = line_5_big[-1][-1]
            x5_l, y5_l, ind_5_l, v = line_5_big[-1][-1]

        vrem = [[x1_l,y1_l,x2_l,y2_l,x3_l,y3_l,x4_l,y4_l,x5_l,y5_l,ind_1_l,ind_2_l,ind_3_l,ind_4_l,ind_5_l], [x1_r,y1_r,x2_r,y2_r,x3_r,y3_r,x4_r,y4_r,x5_r,y5_r,ind_1_r,ind_2_r,ind_3_r,ind_4_r,ind_5_r]]
        line.append(vrem)
    return line

def distance_between_points(st, fin):
    x1 = st[0]
    y1 = st[1]
    x2 = fin[0]
    y2 = fin[1]
    d = ((x2 - x1)**2 + (y2 - y1)**2)**0.5
    return d

def split_new_way(a):
    new_1 = []
    new_2 = []
    if len(a) == 1:
        x1 = a[0][0]
        y1 = a[0][1]
        x2 = a[0][2]
        y2 = a[0][3]
        new_1.append([[x1, y1], [x1, y1]])
        new_2.append([[x2, y2], [x2, y2]])
    else:
        for i in range(len(a) - 1):
            x1 = a[i][0]
            y1 = a[i][1]
            x2 = a[i][2]
            y2 = a[i][3]
            x1_new = a[i + 1][0]
            y1_new = a[i + 1][1]
            x2_new = a[i + 1][2]
            y2_new = a[i + 1][3]
            new_1.append([[x1, y1], [x1_new, y1_new]])
            new_2.append([[x2, y2], [x2_new, y2_new]])
        if new_1[0] != new_1[-1]:
            while new_1[-1][0] == new_1[-1][1]:
                del new_1[-1]
        if new_2[0] != new_2[-1]:
            while new_2[-1][0] == new_2[-1][1]:
                del new_2[-1]
    out = [new_1, new_2]
    return out

def add_new_way(line_, new_, ind, diff = 0):
    st = ind
    print('st', st)
    if new_ == []:
        print('оставляем как есть')
    elif diff != 0:
        if ((len(new_) == 1) & (new_[0][0][0:2] == new_[0][1][0:2])):
            print('добавляем ', diff,' такт простоя')
            for i in range(diff):
                vrem = [[new_[0][0][0], new_[0][0][1], st+i + 0, 2], [new_[0][1][0], new_[0][1][1], st+1+i, 2]]
                line_.insert(st + i, vrem)
    else:

        for i in range(st,len(line_)):
            if (new_[-1][-1] == [line_[i][0][0], line_[i][0][1]]):
                fin = i-1
                break
        print('add_new_way было, новый кусок')
        print(line_)
        print(new_)
        print(st, fin)
        del line_[st:fin + 1]
        for i in range(len(new_)):
            vrem = [[new_[i][0][0], new_[i][0][1], st+i, 2], [new_[i][1][0], new_[i][1][1], st+i+1, 2]]
            line_.insert(st + i, vrem)
    return line_

def update_ind3():
    global line_1
    global line_2
    global line_3
    global line_4
    global line_5
    for i in range(len(line_1)):
        line_1[i][0][2] = i
        line_1[i][1][2] = i+1
    for i in range(len(line_2)):
        line_2[i][0][2] = i
        line_2[i][1][2] = i+1
    for i in range(len(line_3)):
        line_3[i][0][2] = i
        line_3[i][1][2] = i+1
    for i in range(len(line_4)):
        line_4[i][0][2] = i
        line_4[i][1][2] = i+1
    for i in range(len(line_5)):
        line_5[i][0][2] = i
        line_5[i][1][2] = i+1
    return

def  search_by_index(line_num, ind):
    # print('search_by_index(line_num, ind)',line_num, ind )
    if line_num == 0:
        for i in range(len(line_1)):
            if line_1[i][0][2] == ind:
                out = line_1[i]
                break
        if line_1[-1][1][2] == ind:
            out = line_1[-1]
    if line_num == 1:
        for i in range(len(line_2)):
            if line_2[i][0][2] == ind:
                out = line_2[i]
                break
        # print('line_2[-1][1][2] == ind', line_2[-1][1][2], ind)
        if line_2[-1][1][2] == ind:
            out = line_2[-1]
            # print('out', out)
    if line_num == 2:
        for i in range(len(line_3)):
            if line_3[i][0][2] == ind:
                out = line_3[i]
                break
        if line_3[-1][1][2] == ind:
            out = line_3[-1]
    if line_num == 3:
        for i in range(len(line_4)):
            if line_4[i][0][2] == ind:
                out = line_4[i]
                break
        if line_4[-1][1][2] == ind:
            out = line_4[-1]
    if line_num == 4:
        for i in range(len(line_5)):
            if line_5[i][0][2] == ind:
                out = line_5[i]
                break
        if line_5[-1][1][2] == ind:
            out = line_5[-1]
    return out

def one_goal_ind_find(num_rob, line_):
    fin = finish_pos_pair[num_rob]
    ready_count = 0
    ind_fin = []
    for i in range(len(line_)):
        if [line_[i][0][0], line_[i][0][1]] == fin[ready_count]:
            ind_fin.append(i)
            ready_count += 1
            if ready_count == len(fin):
                break
    ind_fin.append(len(line_))
    return ind_fin

def all_goals_ind():
    next_goals_ind = []
    next_goals_ind.append(one_goal_ind_find(0, line_1))
    next_goals_ind.append(one_goal_ind_find(1, line_2))
    next_goals_ind.append(one_goal_ind_find(2, line_3))
    next_goals_ind.append(one_goal_ind_find(3, line_4))
    next_goals_ind.append(one_goal_ind_find(4, line_5))
    return next_goals_ind

def ready_goals_now(ind_moves_from_line):
    goal_ready = []
    for i in range(len(ind_goals)):
        vrem = [ind_goals[i][0], 0]
        for j in range(len(ind_goals[i])):
            if (ind_moves_from_line[i] > ind_goals[i][j]) & (j+1 < len(ind_goals[i])):
                vrem = [ind_goals[i][j+1] ,j+1]
        goal_ready.append(vrem)
    return goal_ready

def all_line_in_one():
    line_12345 = []
    line_12345.append(line_1.copy())
    line_12345.append(line_2.copy())
    line_12345.append(line_3.copy())
    line_12345.append(line_4.copy())
    line_12345.append(line_5.copy())
    return line_12345

def add_new1_new2(new_1_, new_2_, coll_j_, coll_k_, ind_prev_j_, ind_prev_k_, diff_):
    global line_1
    global line_2
    global line_3
    global line_4
    global line_5
    global line_12345
    print('add, new 1 и 2')
    print(new_1_)
    print(new_2_)
    print()
    if coll_j_ == 0:
        line_1 = add_new_way(line_1, new_1_, ind_prev_j_, diff_)
    elif coll_j_ == 1:
        line_2 = add_new_way(line_2, new_1_, ind_prev_j_, diff_)
    elif coll_j_ == 2:
        line_3 = add_new_way(line_3, new_1_, ind_prev_j_, diff_)
    elif coll_j_ == 3:
        line_4 = add_new_way(line_4, new_1_, ind_prev_j_, diff_)
    elif coll_j_ == 4:
        line_5 = add_new_way(line_5, new_1_, ind_prev_j_, diff_)

    if coll_k_ == 0:
        line_1 = add_new_way(line_1, new_2_, ind_prev_k_, diff_)
    elif coll_k_ == 1:
        line_2 = add_new_way(line_2, new_2_, ind_prev_k_, diff_)
    elif coll_k_ == 2:
        line_3 = add_new_way(line_3, new_2_, ind_prev_k_, diff_)
    elif coll_k_ == 3:
        line_4 = add_new_way(line_4, new_2_, ind_prev_k_, diff_)
    elif coll_k_ == 4:
        line_5 = add_new_way(line_5, new_2_, ind_prev_k_, diff_)
    update_ind3()
    # print('update line')
    # print(line_1)
    # print(line_2)
    # print(line_3)
    line_12345 = all_line_in_one()
    return
def collision_detect():
    global line_1
    global line_2
    global line_3
    global line_4
    global line_5
    global line_12345
    global need_change
    need_change = False
    sqr = []
    diff = 0
    no_coll = 0 # 0 - ищем столкновения,   1 - нашли столкновение, устраняем,       2 - добавляем 1 такт простоя
    for i in range(len(line)):
        if no_coll != 0:
            break
        pos_1 = [line[i][0][0], line[i][0][1], line[i][0][10]]
        pos_2 = [line[i][0][2], line[i][0][3], line[i][0][11]]
        pos_3 = [line[i][0][4], line[i][0][5], line[i][0][12]]
        pos_4 = [line[i][0][6], line[i][0][7], line[i][0][13]]
        pos_5 = [line[i][0][8], line[i][0][9], line[i][0][14]]
        goals_now = ready_goals_now(line[i][0][10:15])
        pos = []
        pos.append(pos_1)
        pos.append(pos_2)
        pos.append(pos_3)
        pos.append(pos_4)
        pos.append(pos_5)
        for j in range(len(line[i][0])//3):
            if no_coll != 0:
                break
            for k in range(j+1, len(line[i][0])//3):
                distt = distance_between_points(pos[j], pos[k])
                if distt < 0.95:
                    need_change = True
                    no_coll = 1
                    past = 1

                    if ((pos[j][2] < past) | (pos[k][2] < past)):
                        past = min(pos[j][2], pos[k][2])
                    past_j = past
                    past_k = past
                    if goals_now[j][1] != 0:
                        if pos[j][2] - past_j <= ind_goals[j][goals_now[j][1] - 1]:
                            print('change past_j')
                            past_j = ind_goals[j][0] + 1 - (
                                        ind_goals[j][goals_now[j][1] - 1] + 1)  #######(ind_goals[k][0]+1) изменить

                    if goals_now[k][1] != 0:
                        if pos[k][2] - past_k <= ind_goals[k][goals_now[k][1] - 1]:
                            print('change past_k')
                            past_k = ind_goals[k][0] + 1 - (
                                        ind_goals[k][goals_now[k][1] - 1] + 1)  #######(ind_goals[k][0]+1) изменить

                    print('past_j_k = ', past_j, past_k)
                    past_j, past_k = min(past_j, past_k), min(past_j, past_k)
                    print('past_j_k = ', past_j, past_k)

                    pos_j_prev = search_by_index(j, pos[j][2] - past_j)
                    pos_k_prev = search_by_index(k, pos[k][2] - past_k)
                    while (((pos_j_prev[0][0:2] == pos_j_prev[1][0:2]) | (pos_k_prev[0][0:2] == pos_k_prev[1][0:2])) & (
                            past_j > 0) & (past_k > 0)):
                        print()
                        print('past_j_k = ', past_j, past_k)
                        print(pos_j_prev[0][0:2], pos_j_prev[1][0:2])
                        print(pos_k_prev[0][0:2], pos_k_prev[0][0:2])
                        past_j -= 1
                        past_k -= 1
                        pos_j_prev = search_by_index(j, pos[j][2] - past_j)
                        pos_k_prev = search_by_index(k, pos[k][2] - past_k)
                    print(pos_j_prev)
                    print(pos_k_prev)

                    print('past_j_k = ', past_j, past_k)
                    past_j, past_k = min(past_j, past_k), min(past_j, past_k)
                    print('past_j_k = ', past_j, past_k)

                    pos_j_prev = search_by_index(j, pos[j][2] - past_j)
                    pos_k_prev = search_by_index(k, pos[k][2] - past_k)
                    ind_j = pos[j][2]
                    ind_k = pos[k][2]
                    ind_prev_j = pos[j][2] - past_j
                    ind_prev_k = pos[k][2] - past_k
                    coll_j = j
                    coll_k = k
                    print(i, pos)
                    print('collision  *******************', distance_between_points(pos[j], pos[k]))
                    print('столкновение роботов (0-3)', coll_j, coll_k, "на тактах", ind_j, ind_k)
                    future = 6
                    if ind_j + future <= goals_now[j][0]:
                        future_j = future
                    else:
                        future_j = goals_now[j][0] - ind_j
                        print('future_j change')
                    if ind_k + future <= goals_now[k][0]:
                        future_k = future
                    else:
                        future_k = goals_now[k][0] - ind_k
                        print('future_k change')
                    print('future_j_k =', future_j, future_k)

                    if i + future * 1 < len(line):
                        print('j, pos[j][2] + future_j', j, pos[j][2], future_j)
                        pos_j_next = search_by_index(j, pos[j][2] + future_j)
                        print('k, pos[k][2] + future_k', k, pos[k][2], future_k)
                        pos_k_next = search_by_index(k, pos[k][2] + future_k)
                        if pos_j_next[0][0:2] == pos_k_next[0][0:2]:
                            print('j k', pos_j_next, pos_k_next)
                            print('одинаковый финиш', pos_j_next[0][0:2])
                            if goals_now[k][1] > 0:  ##не успел отъехать от прошлого финиша
                                if ind_goals[k][goals_now[k][1] - 1] + 1 == ind_j:
                                    print('j должен просто ждать 1 такт..', j)
                                    future_j -= 1
                                    pos_j_next = search_by_index(j, pos[j][2] + future_j)
                                    new_1 = [[pos_j_next[0][0:2], pos_j_next[0][0:2]]]
                                    new_2 = []
                                    no_coll = 2
                                    break
                            if goals_now[j][1] > 0:  ##не успел отъехать от прошлого финиша
                                if ind_goals[j][goals_now[j][1] - 1] + 1 == ind_j:
                                    print('k должен просто ждать 1 такт..', j)
                                    future_k -= 1
                                    pos_k_next = search_by_index(k, pos[k][2] + future_k)
                                    new_1 = []
                                    new_2 = [[pos_k_next[0][0:2], pos_k_next[0][0:2]]]
                                    no_coll = 2
                                    break
                            if future_j == future_k:
                                while ((future_j > 0) & (pos_j_next[0][0:2] == pos_k_next[0][0:2])):
                                    future_j -= 1
                                    future_k -= 1
                                    pos_j_next = search_by_index(j, pos[j][2] + future_j)
                                    pos_k_next = search_by_index(k, pos[k][2] + future_k)
                                print("теперь future_j, future_k", future_j, future_k)
                                print("теперь pos_j_next, pos_k_next", pos_j_next, pos_k_next)

                                if ((future_j == 0) & (future_k == 0) & (past_j == 0) & (past_k == 0)):
                                    print('вообще никуда не хотим ехать')
                                    if pos_j_next[0][0:2] == pos_j_next[1][0:2]:
                                        print('тогда k должен просто ждать 1 такт.', k)
                                        new_1 = []
                                        new_2 = [[pos_k_next[0][0:2], pos_k_next[0][0:2]]]
                                        no_coll = 2
                                        break
                                    elif pos_k_next[0][0:2] == pos_k_next[1][0:2]:
                                        print('тогда j должен просто ждать 1 такт.', k)
                                        new_1 = [[pos_j_next[0][0:2], pos_j_next[0][0:2]]]
                                        new_2 = []
                                        no_coll = 2
                                        break
                                if future_j == 0:
                                    print('k должен просто ждать 1 такт.', k)
                                    new_1 = []
                                    new_2 = [[pos_k_next[0][0:2], pos_k_next[0][0:2]]]
                                    no_coll = 2
                                    break
                                elif future_k == 0:
                                    print('j должен просто ждать 1 такт.', k)
                                    new_1 = [[pos_j_next[0][0:2], pos_j_next[0][0:2]]]
                                    new_2 = []
                                    no_coll = 2
                                    break
                            elif future_j != future_k:
                                print('future_j_k разные', future_j, future_k)
                                if ((future_j == 0) | (future_k == 0)):
                                    if future_j == 1:
                                        print('j должен просто ждать 1 такт..', j)
                                        future_j -= 1
                                        pos_j_next = search_by_index(j, pos[j][2] + future_j)
                                        new_1 = [[pos_j_next[0][0:2], pos_j_next[0][0:2]]]
                                        new_2 = []
                                        no_coll = 2
                                        break
                                    else:  # future_k == 1:
                                        print('k должен просто ждать 1 такт..', k)
                                        future_k -= 1
                                        pos_k_next = search_by_index(k, pos[k][2] + future_k)
                                        new_1 = []
                                        new_2 = [[pos_k_next[0][0:2], pos_k_next[0][0:2]]]
                                        no_coll = 2
                                        break
                                else:
                                    diff = abs(future_j - future_k) + 1
                                    future_j, future_k = min(future_j, future_k), min(future_j, future_k)
                                    pos_j_next = search_by_index(j, pos[j][2] + future_j)
                                    pos_k_next = search_by_index(k, pos[k][2] + future_k)
                                    print('future_j_k теперь равны', future_j, future_k)
                                    if pos_j_prev[0][0:2] == pos_j_next[0][0:2]:
                                        print('k должен просто ждать 1 такт...', k)
                                        future_k -= 1
                                        pos_k_next = search_by_index(k, pos[k][2] + future_k - 1)
                                        new_1 = []
                                        new_2 = [[pos_k_next[0][0:2], pos_k_next[0][0:2]]]
                                        no_coll = 2
                                        break
                                    elif pos_k_prev[0][0:2] == pos_k_next[0][0:2]:
                                        print('j должен просто ждать 1 такт...', j)
                                        future_j -= 1
                                        pos_j_next = search_by_index(j, pos[j][2] + future_j - 1)
                                        new_1 = [[pos_j_next[0][0:2], pos_j_next[0][0:2]]]
                                        new_2 = []
                                        no_coll = 2
                                        break

                        pos_j_next = search_by_index(j, pos[j][2] + future_j)
                        pos_k_next = search_by_index(k, pos[k][2] + future_k)
                        print("pos_j_next, pos_k_next", pos_j_next, pos_k_next)
                        exp = 2  # расширение зоны
                        x_min = min(pos_j_prev[0][0], pos_k_prev[0][0], pos_j_next[0][0], pos_k_next[0][0]) - exp
                        x_max = max(pos_j_prev[0][0], pos_k_prev[0][0], pos_j_next[0][0], pos_k_next[0][0]) + exp
                        y_min = min(pos_j_prev[0][1], pos_k_prev[0][1], pos_j_next[0][1], pos_k_next[0][1]) - exp
                        y_max = max(pos_j_prev[0][1], pos_k_prev[0][1], pos_j_next[0][1], pos_k_next[0][1]) + exp
                        sqr.append((x_min, y_min, x_max - x_min + 1, y_max - y_min + 1))
                        wall_zone = []
                        print('границы зоны', [x_min, y_min], [x_max, y_max])

                        find_other = False
                        for x in range(x_min, x_max + 1):
                            vrem = []
                            for y in range(y_min, y_max + 1):
                                for other in range(len(start_pos_pair)):
                                    if find_other:
                                        break
                                    find_other = False
                                    if ((other != j) & (other != k)):
                                        if not find_other:
                                            for el in range(len(line_12345[other])):
                                                if line_12345[other][el][0][2] == pos[other][2]:
                                                    if ((line_12345[other][el][0][0:2] == [x, y]) | (line_12345[other][el][1][0:2]  == [x,y])):
                                                        print('другой робот ', other, start_pos_pair[other], [x, y])
                                                        print()
                                                        vrem.append(-5)
                                                        find_other = True
                                                        break
                                if not find_other:
                                    vrem.append(wall[x + 1][y + 1])
                                find_other = False
                            wall_zone.append(vrem)

                        for i in range(len(wall_zone)):
                            wall_zone[i].insert(0, -1)
                            wall_zone[i].append(-1)
                        wall_zone.insert(0, [-1] * (len(wall_zone[0])))
                        wall_zone.append([-1] * (len(wall_zone[0])))
                        print('wall_zone')
                        for i in wall_zone:
                            print(i)

                        print(pos_j_next, pos_k_next)
                        start_pos_pair_abs = [pos_j_prev[0][0:2], pos_k_prev[0][0:2]]
                        finish_pos_pair_abs = [pos_j_next[0][0:2], pos_k_next[0][0:2]]
                        print('начальное положение абс', start_pos_pair_abs)
                        print('конечное положение абс', finish_pos_pair_abs)

                        start_pos_pair_otn = [[pos_j_prev[0][0] - x_min, pos_j_prev[0][1] - y_min],
                                              [pos_k_prev[0][0] - x_min, pos_k_prev[0][1] - y_min]]
                        finish_pos_pair_otn = [[pos_j_next[0][0] - x_min, pos_j_next[0][1] - y_min],
                                               [pos_k_next[0][0] - x_min, pos_k_next[0][1] - y_min]]
                        print('начальное положение отн', start_pos_pair_otn)
                        print('конечное положение отн', finish_pos_pair_otn)
                        break

    print('no_coll =', no_coll)
    if no_coll == 1:
        diff = 0
        new_way = avoid_collision(wall_zone, start_pos_pair_otn, finish_pos_pair_otn, x_min, y_min)
        print('new_way сырой', new_way)
        new_1, new_2 = split_new_way(new_way)
        add_new1_new2(new_1, new_2, coll_j, coll_k, ind_prev_j, ind_prev_k, diff)

    elif no_coll == 2:
        add_new1_new2(new_1, new_2, coll_j, coll_k, ind_j, ind_k, diff)
    return sqr

def avoid_collision(wall_zone, start_pos_pair_otn, finish_pos_pair_otn, x_min, y_min):
    save = 'vrem_wall_'
    # Запись в файл
    f = open(save, 'wb')
    pickle.dump(wall_zone, f)  # помещаем объект в файл
    f.close()

    save = 'vrem_st_pos_'
    # Запись в файл
    f = open(save, 'wb')
    pickle.dump(start_pos_pair_otn, f)  # помещаем объект в файл
    f.close()

    save = 'vrem_fin_pos_'
    # Запись в файл
    f = open(save, 'wb')
    pickle.dump(finish_pos_pair_otn, f)  # помещаем объект в файл
    f.close()

    offset = [x_min, y_min]
    save = 'vrem_offset_'
    # Запись в файл
    f = open(save, 'wb')
    pickle.dump(offset, f)  # помещаем объект в файл
    f.close()

    reload(online_1way_2rob_no_draw)

    save = 'vrem_new_way_'
    # Считываем из хранилища
    f = open(save, 'rb')
    new_way = pickle.load(f)  # загружаем объект из файла
    f.close()
    print('поиск в зоне закончен')
    return new_way



pg.init()
# save = 'map__3-3.data'
# Считываем из хранилища
# f = open(save, 'rb')
# wall = pickle.load(f) # загружаем объект из файла

WHITE = (200, 200, 200)
RED = (255, 0, 0)
RED_D = (255, 0, 0)
GREEN = (0, 255, 0)
GREEN_D = (0, 255, 0)
BLACK = (0, 0, 0)
BLUE = (0, 0, 255)
BLUE_D = (0, 0, 255)
PINK = (245, 66, 209)
PINK_D = (245, 66, 209)
ORANGE = (235, 137, 52)
ORANGE_D = (235, 137, 52)
WIDTH = 600
HIGH = 600
step = 40

wall_zone = [[-1, -1, -1, -1, -1, -1], [-1, 0, 0, 0, -1, 0, -1], [-1, 0, 0, 0, 0, 0, -1], [-1, 0, 0, 0, -1, 0, -1], [-1, -1, -1, -1, -1, -1]]
start_pos_pair_otn = [[0, 0], [2, 0]]
finish_pos_pair_otn = [[0, 4], [2, 4]]

save = 'vrem_wall_'
# Запись в файл
f = open(save, 'wb')
pickle.dump(wall_zone, f)  # помещаем объект в файл
f.close()

# save = 'vrem_st_pos_'
# # Запись в файл
# f = open(save, 'wb')
# pickle.dump(start_pos_pair_otn, f)  # помещаем объект в файл
# f.close()
#
# save = 'vrem_fin_pos_'
# # Запись в файл
# f = open(save, 'wb')
# pickle.dump(finish_pos_pair_otn, f)  # помещаем объект в файл
# f.close()

offset = [0, 0]
save = 'vrem_offset_'
# Запись в файл
f = open(save, 'wb')
pickle.dump(offset, f)  # помещаем объект в файл
f.close()

wall_zone = [[-1,-1,-1,-1,-1,-1],[-1,0,0,0,-1,0,-1],[-1,-5,-5,0,0,0,-1],[-1,0,0,0,-1,0,-1],[-1,-1,-1,-1,-1,-1]]
start_pos_pair_otn = [[0,0],[2,0]]
finish_pos_pair_otn = [[0,4],[2,4]]

save = 'vrem_wall_'
# Запись в файл
f = open(save, 'wb')
pickle.dump(wall_zone, f)  # помещаем объект в файл
f.close()
save = 'vrem_st_pos_'
# Запись в файл
f = open(save, 'wb')
pickle.dump(start_pos_pair_otn, f)  # помещаем объект в файл
f.close()
save = 'vrem_fin_pos_'
# Запись в файл
f = open(save, 'wb')
pickle.dump(finish_pos_pair_otn, f)  # помещаем объект в файл
f.close()
offset = [0,0]
save = 'vrem_offset_'
# Запись в файл
f = open(save, 'wb')
pickle.dump(offset, f)  # помещаем объект в файл
f.close()
import online_1way_2rob_no_draw


grid_x = []
grid_y = []
for i in range(0, WIDTH, step):
    grid_x.append(i)
for i in range(0, HIGH, step):
    grid_y.append(i)
wall = [0] * (len(grid_x) + 2)
for i in range(len(wall)):
    wall[i] = [0] * (len(grid_y) + 2)
for i in range(len(wall)):
    wall[i][0] = -1
    wall[i][-1] = -1
for j in range(len(wall[0])):
    wall[0][j] = -1
    wall[-1][j] = -1

max_dist = len(wall) * len(wall[0])
way = {}
turn = [[]]
dist = {}
wait = {}
line = []
step_to_step_rev = []
step_to_step = []
wind = pg.display.set_mode((WIDTH, HIGH))
start_pos_pair = []
finish_pos_pair = []


# save = 'wall_0.data'
# # Считываем из хранилища
# f = open(save, 'rb')
# wall = pickle.load(f) # загружаем объект из файла
#
# save = 'spp_0.data'
# # Считываем из хранилища
# f = open(save, 'rb')
# start_pos_pair = pickle.load(f) # загружаем объект из файла
#
# save = 'fpp_0.data'
# # Считываем из хранилища
# f = open(save, 'rb')
# finish_pos_pair = pickle.load(f) # загружаем объект из файла

click = 0
enter = 0
window = True
wind.fill(WHITE)
pg.display.update()
while window:
    for k in pg.event.get():
        if k.type == pg.QUIT:
            sys.exit()

        if k.type == pg.MOUSEBUTTONDOWN:
            draw_wall()
            x = k.pos[0] // step
            y = k.pos[1] // step
            if enter == 0:
                if (k.button == 1):
                    x = k.pos[0] // step
                    y = k.pos[1] // step
                    if (wall[x + 1][y + 1] == 0) & ([x, y] not in start_pos_pair) & ([x, y] not in finish_pos_pair):
                        wall[x + 1][y + 1] = 1
                        pg.draw.rect(wind, BLACK, (x * step, y * step, step, step))
                if (k.button == 3):
                    x = k.pos[0] // step
                    y = k.pos[1] // step
                    if (wall[x + 1][y + 1] == 1) & ([x, y] not in start_pos_pair) & ([x, y] not in finish_pos_pair):
                        wall[x + 1][y + 1] = 0
                        pg.draw.rect(wind, WHITE, (x * step, y * step, step, step))

            elif enter == 1:
                if (k.button == 1) & (click < 5):
                    if (wall[x + 1][y + 1] == 0) & ([x, y] not in start_pos_pair):
                        start_pos_pair.append([x, y])
                        if click == 0:
                            pg.draw.rect(wind, RED, (start_pos_pair[click][0] * step + step // 4, start_pos_pair[click][1] * step + step // 4, step // 2,step // 2))
                        elif click == 1:
                            pg.draw.rect(wind, GREEN, (start_pos_pair[click][0] * step + step // 4, start_pos_pair[click][1] * step + step // 4,step // 2, step // 2))
                        elif click == 2:
                            pg.draw.rect(wind, BLUE, (start_pos_pair[click][0] * step + step // 4, start_pos_pair[click][1] * step + step // 4,step // 2, step // 2))
                        elif click == 3:
                            pg.draw.rect(wind, PINK, (start_pos_pair[click][0] * step + step // 4, start_pos_pair[click][1] * step + step // 4,step // 2, step // 2))
                        elif click == 4:
                            pg.draw.rect(wind, ORANGE, (start_pos_pair[click][0] * step + step // 4, start_pos_pair[click][1] * step + step // 4,step // 2, step // 2))
                        click += 1

                elif (k.button == 1) & (click < 15) & (click%2 == 1):
                    if (wall[x + 1][y + 1] == 0):
                        vrem = []
                        vrem.append([x, y])
                        if click == 5:
                            pg.draw.rect(wind, RED_D, (vrem[0][0] * step + step // 8, vrem[0][1] * step + step // 8, step // 8 * 6,step // 8 * 6), 2)
                        elif click == 7:
                            pg.draw.rect(wind, GREEN_D, (vrem[0][0] * step + step // 8, vrem[0][1] * step + step // 8, step // 8 * 6,step // 8 * 6), 2)
                        elif click == 9:
                            pg.draw.rect(wind, BLUE_D, (vrem[0][0] * step + step // 8, vrem[0][1] * step + step // 8, step // 8 * 6,step // 8 * 6), 2)
                        elif click == 11:
                            pg.draw.rect(wind, PINK_D, (vrem[0][0] * step + step // 8, vrem[0][1] * step + step // 8, step // 8 * 6,step // 8 * 6), 2)
                        elif click == 13:
                            pg.draw.rect(wind, ORANGE_D, (vrem[0][0] * step + step // 8, vrem[0][1] * step + step // 8, step // 8 * 6,step // 8 * 6), 2)
                        click += 1

                elif (k.button == 1) & (click < 15) & (click%2 == 0):
                    if (wall[x + 1][y + 1] == 0):
                        vrem.append([x, y])
                        finish_pos_pair.append(vrem)
                        if click == 6:
                            pg.draw.rect(wind, RED_D, (vrem[1][0] * step + step // 8, vrem[1][1] * step + step // 8, step // 8 * 6,step // 8 * 6), 2)
                        elif click == 8:
                            pg.draw.rect(wind, GREEN_D, (vrem[1][0] * step + step // 8, vrem[1][1] * step + step // 8, step // 8 * 6,step // 8 * 6), 2)
                        elif click == 10:
                            pg.draw.rect(wind, BLUE_D, (vrem[1][0] * step + step // 8, vrem[1][1] * step + step // 8, step // 8 * 6,step // 8 * 6), 2)
                        elif click == 12:
                            pg.draw.rect(wind, PINK_D, (vrem[1][0] * step + step // 8, vrem[1][1] * step + step // 8, step // 8 * 6,step // 8 * 6), 2)
                        elif click == 14:
                            pg.draw.rect(wind, ORANGE_D, (vrem[1][0] * step + step // 8, vrem[1][1] * step + step // 8, step // 8 * 6,step // 8 * 6), 2)
                        click +=1

        if k.type == pg.KEYDOWN:
            if k.key == pg.K_1:
                for i in range(100):
                    stoooop = 0
                    x = random.randint(0, WIDTH // step - 1)
                    y = random.randint(0, HIGH // step - 1)
                    while (wall[x + 1][y + 1] == 1):
                        stoooop += 1
                        if stoooop > 100:
                            break
                        x = random.randint(0, WIDTH // step - 1)
                        y = random.randint(0, HIGH // step - 1)
                    if stoooop > 100:
                        break
                    wall[x + 1][y + 1] = 1
                    pg.draw.rect(wind, BLACK, (x * step, y * step, step, step))
            if k.key == pg.K_RETURN:
                if enter == 0:
                    print('WAAAAALLS')
                    # save = 'wall_0.data'
                    # Запись в файл
                    # f = open(save, 'wb')
                    # pickle.dump(wall, f)  # помещаем объект в файл
                    # f.close()
                    enter = 1

                elif enter == 1:
                    print('START')
                    # save = 'spp_0.data'
                    # Запись в файл
                    # f = open(save, 'wb')
                    # pickle.dump(start_pos_pair, f)  # помещаем объект в файл
                    # f.close()

                    # save = 'fpp_0.data'
                    # Запись в файл
                    # f = open(save, 'wb')
                    # pickle.dump(finish_pos_pair, f)  # помещаем объект в файл
                    # f.close()
                    window = False
                    pg.quit()
                    break


    if window:
        pg.display.update()
        pg.time.delay(30)

path_1 = []
path_2 = []
path_3 = []
path_4 = []
path_5 = []
line_1 = []
line_2 = []
line_3 = []
line_4 = []
line_5 = []
line_full = []

for i in range(5):     #число роботов
    start = start_pos_pair[i]
    for j in range(len(finish_pos_pair[i])):    #число финишных точек
        poisk = True
        if j == 0:
            start_key = (start[0], start[1], i+1)
        else:
            start = finish_pos_pair[i][j-1]
            start_key = (finish_pos_pair[i][j-1][0], finish_pos_pair[i][j-1][1], i+1)
        finish = finish_pos_pair[i][j]
        dist[start_key] = 0
        way[start_key] = -1
        turn[0].append(evrist_one(start[0], start[1], finish[0], finish[1]))
        turn[0].append(dist[start_key])
        turn[0].append((start[0],start[1], i+1))
        while (len(turn) > 0) & (poisk == True):
            turn.sort()
            pos_now_single = turn[0][2]
            combinations = []
            r1_move = []
            x1 = turn[0][2][0]
            y1 = turn[0][2][1]
            pos_now_pair = [x1, y1]
            combinations = possible_movement(x1, y1)
            del combinations[0]
            for el in combinations:
                x1_otn, y1_otn = relative_movement(el)
                x1_new = x1 + x1_otn
                y1_new = y1 + y1_otn
                pos_new_single = (x1_new, y1_new, i+1)
                one_step = straight_or_diagonal_one(pos_now_single, pos_new_single)
                add = False
                if pos_new_single not in dist.keys():
                    add = True
                elif (dist[pos_new_single] > dist[pos_now_single] + one_step):
                    add = True
                if add:
                    dist[pos_new_single] = dist[pos_now_single] + one_step
                    way[pos_new_single] = pos_now_single
                    evrist = evrist_one(pos_new_single[0], pos_new_single[1], finish[0], finish[1])
                    if evrist == 0:
                        poisk = False
                    turn_add = [round(evrist + dist[pos_new_single], 5), round(evrist, 5), pos_new_single]
                    for k in range(len(turn)):
                        if turn[k][2] == turn_add[2]:
                            if turn[k][0] > turn_add[0]:
                                turn[k] = turn_add
                                break
                            else:
                                break
                    else:
                        turn.append(turn_add)
            del turn[0]
        turn = [[]]

        neext = (finish[0], finish[1], i+1)
        while way[neext] != -1:
            previous = way[neext]
            line.append(draw_way(neext, previous))
            step_to_step_rev.append(neext)
            neext = previous
        step_to_step_rev.append(neext)
        for k in range(len(step_to_step_rev) - 1, 0 - 1, -1):
            step_to_step.append(step_to_step_rev[k])
        vreeem = 0
        if i == 0:
            for k in step_to_step:
                path_1.append(k)
        elif i == 1:
            for k in step_to_step:
                path_2.append(k)
        elif i == 2:
            for k in step_to_step:
                path_3.append(k)

        line_vrem = []
        for k in range(len(line)):
            line_vrem.append(line[k])
        line_vrem.append([line[-1][1], line[-1][1]])
        print(line_vrem[-1], i,j)
        for k in range(len(line_full)):
            line_vrem.append(line_full[k])
        line = []
        line_full = line_vrem.copy()
        dist = {}
        way = {}
        step_to_step_rev = []
        step_to_step = []
    if i == 0:
        line_1 = line_full.copy()
        del line_1[-1]
        line_full = []
    elif i == 1:
        line_2 = line_full.copy()
        del line_2[-1]
        line_full = []
    elif i == 2:
        line_3 = line_full.copy()
        del line_3[-1]
        line_full = []
    elif i == 3:
        line_4 = line_full.copy()
        del line_4[-1]
        line_full = []
    elif i == 4:
        line_5 = line_full.copy()
        del line_5[-1]
        line_full = []

vrem_inv = []
for i in range(len(line_1)-1, 0-1, -1):
    vrem_inv.append([line_1[i][1], line_1[i][0]])
line_1 = vrem_inv.copy()
vrem_inv = []
for i in range(len(line_2)-1, 0-1, -1):
    vrem_inv.append([line_2[i][1], line_2[i][0]])
line_2 = vrem_inv.copy()
vrem_inv = []
for i in range(len(line_3)-1, 0-1, -1):
    vrem_inv.append([line_3[i][1], line_3[i][0]])
line_3 = vrem_inv.copy()
del vrem_inv
vrem_inv = []
for i in range(len(line_4)-1, 0-1, -1):
    vrem_inv.append([line_4[i][1], line_4[i][0]])
line_4 = vrem_inv.copy()
vrem_inv = []
for i in range(len(line_5)-1, 0-1, -1):
    vrem_inv.append([line_5[i][1], line_5[i][0]])
line_5 = vrem_inv.copy()
del vrem_inv

for i in range(len(line_1)):
    vrem_1 = line_1[i][0].copy()
    line_1[i][0] = vrem_1 + [i,1]
    vrem_2 = line_1[i][1].copy()
    line_1[i][1] = vrem_2 + [i+1, 1]
    # line_1[i][0].append(i)
    # line_1[i][1].append(i+1)
    # line_1[i][0].append(1)
    # line_1[i][1].append(1)

for i in range(len(line_2)):
    vrem_1 = line_2[i][0].copy()
    line_2[i][0] = vrem_1 + [i, 1]
    vrem_2 = line_2[i][1].copy()
    line_2[i][1] = vrem_2 + [i + 1, 1]

for i in range(len(line_3)):
    vrem_1 = line_3[i][0].copy()
    line_3[i][0] = vrem_1 + [i, 1]
    vrem_2 = line_3[i][1].copy()
    line_3[i][1] = vrem_2 + [i + 1, 1]

for i in range(len(line_4)):
    vrem_1 = line_4[i][0].copy()
    line_4[i][0] = vrem_1 + [i, 1]
    vrem_2 = line_4[i][1].copy()
    line_4[i][1] = vrem_2 + [i + 1, 1]

for i in range(len(line_5)):
    vrem_1 = line_5[i][0].copy()
    line_5[i][0] = vrem_1 + [i, 1]
    vrem_2 = line_5[i][1].copy()
    line_5[i][1] = vrem_2 + [i + 1, 1]

print("*1*")
print(path_1)
print(line_1)
print("*2*")
print(path_2)
print(line_2)
print("*3*")
print(path_3)
print(line_3)
print("*4*")
print(path_4)
print(line_4)
print("*5*")
print(path_5)
print(line_5)


line_12345 = all_line_in_one()
print()
ind_goals = all_goals_ind()
print('ind_goals',ind_goals)

cost_1 = cost(line_1)
cost_2 = cost(line_2)
cost_3 = cost(line_3)
cost_4 = cost(line_4)
cost_5 = cost(line_5)
print('Вес', cost_1,cost_2,cost_3,cost_4,cost_5)
print("Тактов", len(line_1), len(line_2), len(line_3),len(line_4), len(line_5))
div = 10
piece = 1/div

need_change = True
sqr = []
iterat = 0
while ((need_change) & (iterat < 400)):
# for i in range(100):
    print()
    print()
    print()
    iterat += 1
    print(iterat, 'iterat')
    line_1_big = split_line(line_1)
    line_2_big = split_line(line_2)
    line_3_big = split_line(line_3)
    line_4_big = split_line(line_4)
    line_5_big = split_line(line_5)
    line = move_together()
    ind_goals = all_goals_ind()
    print('совместное движение', len(line), "тактов")
    # print(line)

    vrem = collision_detect()
    if len(vrem) > 0:
        sqr = []
        # print(vrem)
        # print('Зона x, y, del_x, del_y', sqr)
        sqr.append((vrem[0][0]*step, vrem[0][1]*step, vrem[0][2]*step, vrem[0][3]*step))

# del_wait_all()
print('line_1 2 3 4 5')
print(line_1)
print(line_2)
print(line_3)
print(line_4)
print(line_5)

line_1_big = split_line(line_1)
line_2_big = split_line(line_2)
line_3_big = split_line(line_3)
line_4_big = split_line(line_4)
line_5_big = split_line(line_5)

line = move_together()
print('line together')
print(line)
print('iterat',iterat)


# save = 'draw_0.data'
# Запись в файл
# f = open(save, 'wb')
# pickle.dump(line_1, f)  # помещаем объект в файл
# f.close()

# save = 'draw_1.data'
# Запись в файл
# f = open(save, 'wb')
# pickle.dump(line_2, f)  # помещаем объект в файл
# f.close()

# save = 'draw_2.data'
# Запись в файл
# f = open(save, 'wb')
# pickle.dump(line_3, f)  # помещаем объект в файл
# f.close()

# save = 'draw_start_pos_pair_0.data'
# Запись в файл
# f = open(save, 'wb')
# pickle.dump(start_pos_pair, f)  # помещаем объект в файл
# f.close()

# save = 'draw_finish_pos_pair_0.data'
# Запись в файл
# f = open(save, 'wb')
# pickle.dump(finish_pos_pair, f)  # помещаем объект в файл
# f.close()




pg.init()
wind = pg.display.set_mode((WIDTH, HIGH))
window = True
draw_one = True
draw_iter = 0
wind.fill(WHITE)
pg.display.update()
while window:
    for k in pg.event.get():
        if k.type == pg.QUIT:
            sys.exit()
        # if k.type == pg.KEYDOWN:
            # if k.key == pg.K_1:
            #     draw_iter += 1
            #     draw_one = True
        if draw_one:
            draw_one = False
            wind.fill(WHITE)
            draw_wall()
            # for i in range(len(sqr)):
            #     pg.draw.rect(wind, RED, sqr[i], 5)
            #     pg.display.update()
            #     time.sleep(0.5)
            for i in range(len(line)):
                # print(draw_iter)
                # if i  < len(line):
                draw_move_robots(line[i][0], line[i][1], 1)
                # else:
                #         draw_move_robots(line[-1][0], line[-1][1], 1)

            # if k.key == pg.K_2:
            for i in range(len(line_1) - 1, 0 - 1, -1):
                pg.draw.line(wind, RED, [(line_1[i][0][0] + 0.5) * step - 5, (line_1[i][0][1] + 0.5) * step - 5],
                             [(line_1[i][1][0] + 0.5) * step - 5, (line_1[i][1][1] + 0.5) * step - 5], 3)
            for i in range(len(line_2) - 1, 0 - 1, -1):
                pg.draw.line(wind, GREEN, [(line_2[i][0][0] + 0.5) * step, (line_2[i][0][1] + 0.5) * step],
                             [(line_2[i][1][0] + 0.5) * step, (line_2[i][1][1] + 0.5) * step], 3)
            for i in range(len(line_3) - 1, 0 - 1, -1):
                pg.draw.line(wind, BLUE, [(line_3[i][0][0] + 0.5) * step + 5, (line_3[i][0][1] + 0.5) * step + 5],
                             [(line_3[i][1][0] + 0.5) * step + 5, (line_3[i][1][1] + 0.5) * step + 5], 3)
            for i in range(len(line_4) - 1, 0 - 1, -1):
                pg.draw.line(wind, PINK, [(line_4[i][0][0] + 0.5) * step + 5, (line_4[i][0][1] + 0.5) * step + 5],
                             [(line_4[i][1][0] + 0.5) * step + 5, (line_4[i][1][1] + 0.5) * step + 5], 3)
            for i in range(len(line_5) - 1, 0 - 1, -1):
                pg.draw.line(wind, ORANGE, [(line_5[i][0][0] + 0.5) * step + 5, (line_5[i][0][1] + 0.5) * step + 5],
                             [(line_5[i][1][0] + 0.5) * step + 5, (line_5[i][1][1] + 0.5) * step + 5], 3)

        pg.display.update()
        pg.time.delay(30)