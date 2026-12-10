# given the list of integers and a goal k
# check if you can find a subset of this list and sum up to k
# return True if yes, and False if not. Gimme the solution in Python

def intSumToKRec(loi, k, i):
    print(loi, k, i)
    if k == 0:
        return True
    if i < 0:
        return False
    if loi[i] > k:
        return intSumToKRec(loi, k, i - 1)
    return intSumToKRec(loi, k - loi[i], i - 1) or intSumToKRec(loi, k, i - 1)

def intSumToK(loi , k):
    # for i in l:
    #     self.intSumToK(l[:1], k - i)
    return intSumToKRec(loi, k, len(loi) - 1)

test1, k1 = [1, 2, 3], 6
print(intSumToK(test1, k1) == True)
test2, k2 = [1, 3, 2, 6, 1000], 1001
print(intSumToK(test2, k2) == True)