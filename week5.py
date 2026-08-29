def rec(n):
    #based case/ exit case
    if n == 0:
        return
    print(n)
    rec(n-1)

def count_num(n):
    if n == 0:
        return 0
    else:
        return 1 + count_num(n-1)

def sum_num(n):
    if n == 0:
        return 0
    else:
        return n + sum_num(n-1)
def digit_count(n):
    if n == 0:
        return 0
    return 1 + digit_count(n//10)

def even_count(n):
    if n == 0:
        return 0
    if n % 2 == 0:
        return 1 + even_count(n//10)
    return even_count(n//10)



def main():
   # rec(1)
   # print(count_num(10))
   # print(sum_num(8))
   # print(digit_count(897))
   print(even_count(1234))

if __name__ == "__main__":
    main()
