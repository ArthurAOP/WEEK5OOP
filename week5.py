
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

def count_given_digits(n, c):
    if  n == 0:
        return 0
    if n % 10  == c:
        return 1 + count_given_digits(n//10,c)
    return count_given_digits(n//10,c)
def count_item(lst):
    if lst == []:
        return 0
    return 1 + count_item(lst[:-1])
def count_even_item(lst):
    if lst == []:
        return 0
    if lst[-1] % 2 == 0:
        return 1 + count_even_item(lst[:-1])
    return count_even_item(lst[:-1])
def count_odd_item(lst):
    if lst == []:
        return 0
    if lst[-1] % 2 != 0:
        return 1 + count_odd_item(lst[:-1])
    return count_odd_item(lst[:-1])
def count_given_item(lst,c):
    if lst == []:
        return 0
    if lst[-1] == c:
        return 1 + count_given_item(lst[:-1],c)
    return count_given_item(lst[:-1],c)
def count_given_item2(lst,c):
    if lst == []:
        return 0
    if lst[0] == c:
        return 1 + count_given_item(lst[1:],c)
    return count_given_item(lst[1:],c)
def count_cha(mystr):
    if mystr == "":
        return 0
    return 1 + count_cha(mystr[:-1])
def count_Capitalcha(mystr):
    if mystr == "":
        return 0
    if mystr[-1].isupper() == True:
        return 1 + count_cha(mystr[:-1])
    return count_cha(mystr[:-1])


def main():
   # rec(1)
   # print(count_num(10))
   # print(sum_num(8))
   # print(digit_count(897))
   #print(even_count(1234))
   #print(count_given_digits(734717,7))
   #print(count_item([1,2,3,4,5]))
    #print(count_even_item([1,2,3,4,5]))
    #print(count_odd_item([1, 2, 3, 4, 5]))
    #print(count_given_item([1,2,3,4,5,25,5],5))
    #print(count_given_item2([1, 2, 3, 4, 5, 25, 5], 5))
    #print(count_cha("Watermelon"))
    print(count_Capitalcha("Watermelon"))
if __name__ == "__main__":
    main()
