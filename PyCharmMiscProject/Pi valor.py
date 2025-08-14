def cal_pi(n):
    soma = 0
    for i in range(10):
        termo = 1/(2*i+1)*(-1)**(i)
        soma += termo
    pi = 4*soma
    return pi

print(cal_pi(1000))