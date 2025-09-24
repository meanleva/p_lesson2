a = float(input('Введите 1ое число: '))
b = float(input('Введите 2ое число: '))
c = float(input('Введите 3е число: '))
if a<b and a<c:
    print(f'Минимальное число:  {a}')
elif b <a and b <c:
    print(f'Минимальное число:  {b}')
elif c <b and c <a:
    print(f'Минимальное число:  {c}')