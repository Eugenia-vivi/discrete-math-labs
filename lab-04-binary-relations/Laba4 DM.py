R = [
    [0, 1, 0, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 1, 0, 0],
    [0, 0, 0, 1, 0],
    [1, 0, 0, 1, 0]
]

# ФУНКЦІЇ ДЛЯ ПЕРЕВІРКИ ВЛАСТИВОСТЕЙ

def reflexive(M):
    #Перевірка рефлексивності: M[i][i] == 1 для всіх i
    n = len(M) #Всі елементи головної діагоналі мають = 1
    for i in range(n):
        if M[i][i] != 1:
            return False
    return True

print("\nРефлексивне:", reflexive(R))

def symmetric(M):
    #Перевірка симетричності: M[i][j] == M[j][i] для всіх i, j
    n = len(M) #Матриця симетрична щодо головної діагоналі
    for i in range(n):
        for j in range(n):
            if M[i][j] != M[j][i]:
                return False
    return True

print("\nСиметричне:", symmetric(R))

def antisymmetric(M):
    #Антисиметричність: якщо M[i][j] = M[j][i] = 1, то i == j
    n = len(M) #Матриця не має жодної пари одиниць симетричної відносно
    for i in range(n): #головної діагоналі окрім одиниць на самій діагоналі
        for j in range(n):
            if i != j and M[i][j] == 1 and M[j][i] == 1:
                return False
    return True

print("\nАнтисиметричне:", antisymmetric(R))

def transitive(M):
    #Транзитивність: якщо (i,j) і (j,k) у відношенні, то має бути (i,k)
    n = len(M) #З aRb i bRc випливає aRc
    for i in range(n):
        for j in range(n):
            if M[i][j] == 1:
                for k in range(n):
                    if M[j][k] == 1 and M[i][k] != 1:
                        return False
    return True

print("\nТранзитивне:", transitive(R))


# ВИЗНАЧЕННЯ ТИПУ ВІДНОШЕННЯ

def equivalence(M):
    return reflexive(M) and symmetric(M) and transitive(M)
    #Відношення еквівалентності: рефлексивне, симетричне, транзитивне
    
print("\nВідношення еквівалентності:", equivalence(R))

def partial_order(M):
    return reflexive(M) and antisymmetric(M) and transitive(M)
    #Частковий порядок: рефлексивне, антисиметричне, транзитивне
    
print("\nЧастковий порядок:", partial_order(R))

def strict_order(M):
    return (not reflexive(M)) and transitive(M) and antisymmetric(M)
    #Строгий порядок: іррефлексивний, транзитивний, асиметричний

print("\nСтрогий порядок:", strict_order(R))


# ЗАМИКАННЯ

def reflexive_closure(M):
    #Додає всі (i,i), роблячи відношення рефлексивним
    n = len(M)
    C = [row[:] for row in M]
    for i in range(n):
        C[i][i] = 1
    return C

print("\nРефлексивне замикання: ", reflexive_closure(R))

def symmetric_closure(M):
    #Додає (j,i) для кожного (i,j)
    n = len(M)
    C = [row[:] for row in M]
    for i in range(n):
        for j in range(n):
            if M[i][j] == 1:
                C[j][i] = 1
    return C

print("\nСиметричне замикання: ", symmetric_closure(R))

def transitive_closure(M):
    #Використовує алгоритм Флойда–Уоршелла
    n = len(M)
    C = [row[:] for row in M]
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if C[i][k] and C[k][j]:
                    C[i][j] = 1
    return C

print("\nТранзитивне замикання: ", transitive_closure(R))

# СТЕПЕНІ ВІДНОШЕННЯ


def matrix_mul(A, B):
    #Множення двох булевих матриць (логічне OR замість '+')
    n = len(A)
    C = [[0]*n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            for k in range(n):
                if A[i][k] == 1 and B[k][j] == 1:
                    C[i][j] = 1
                    break
    return C

def power_relation(M, p):
    #Обчислює p‑й степінь відношення
    result = M
    for _ in range(p-1):
        result = matrix_mul(result, M)
    return result

print("\nR^2: ", power_relation(R, 2))
print("\nR^3: ", power_relation(R, 3))