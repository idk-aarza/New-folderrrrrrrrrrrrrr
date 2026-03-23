def multiply_once(N, M):
    return N*M

def multiply_iterative(N,M):
    result= 0
    for _ in range(N):
        result += M
    return result

#Example
N,M = 5, 7
print("One iteration:", multiply_once(N,M))
print("N iterations:", multiply_iterative(N,M))