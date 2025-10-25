import random

pole = [[random.randint(1,9) for _ in range(3)] for _ in range(3)]

print('''
Правила игры «Максит» следующие:
Первый игрок начинает с любого числа на поле 3x3, а второй должен выбрать число из того же столбца, что и предыдущий ход.
Далее игроки ходят по очереди, выбирая числа из строки (первый) или столбца (второй), где был сделан предыдущий ход соперника.
Победил тот, у кого в сумме получится больше!
''')

def vivod_pola(s_1, s_2):
    print(' ', 'a', 'b', 'c', sep = '  ')
    for i in range(3):
        print(i+1, *pole[i], sep = '  ')
    print(f'Сумма игрока 1: {s_1}')
    print(f'Сумма игркоа 2: {s_2}')
    return ''
print(vivod_pola(0,0))

igrok = 1
s_1 = s_2 = 0
kord2 = [0,[0,1,2]]
c = 0
while True:
    if all(pole[i] == ['*', '*', '*'] for i in range(3)):
        if s_1 > s_2:
            print('Победил игрок 1')
        elif s_1 < s_2:
            print('Победил игрок 2')
        else:
            print('Ничья')
        break

    c += 1
    if igrok == 1:
        kord1 = input('Игрок 1 ведите корды, например, a1: ')
        if c == 1:
            while kord1 not in ['a1','a2','a3','b1','b2','b3','c1','c2','c3'] or pole[int(kord1[1])-1][ord(kord1[0])-97] == '*':
                kord1 = input(f'Попробуйте снова, например, a1:')
        else:
            while kord1 not in ['a1','a2','a3','b1','b2','b3','c1','c2','c3'] or pole[int(kord1[1])-1][ord(kord1[0])-97] == '*' or kord1[1] not in kord2[1]:
                kord1 = input(f'Попробуйте снова, например, a1:')

        s_1 += pole[int(kord1[1])-1][ord(kord1[0])-97]

        pole[int(kord1[1])-1][ord(kord1[0])-97] = '*'
        print(vivod_pola(s_1,s_2))

        if all(pole[i][ord(kord1[0])-97] == '*' for i in range(3)):
            continue

    if igrok == 2:
        kord2 = input(f'Игрок {igrok} ведите корды, например, a1: ')
        while kord2 not in ['a1', 'a2', 'a3', 'b1', 'b2', 'b3', 'c1', 'c2', 'c3'] or pole[int(kord2[1]) - 1][ord(kord2[0]) - 97] == '*' or kord2[0] != kord1[0]:
            kord2 = input(f'Попробуйте снова:')

        s_2 += pole[int(kord2[1]) - 1][ord(kord2[0]) - 97]

        pole[int(kord2[1]) - 1][ord(kord2[0]) - 97] = '*'
        print(vivod_pola(s_1,s_2))

        if pole[int(kord2[1]) - 1] == ['*', '*', '*']:
            continue

    igrok = (igrok + int(igrok == 1) - int(igrok == 2))