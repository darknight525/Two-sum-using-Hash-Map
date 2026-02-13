import array as arr

arr = [2,7,11,15]
target = 9

mp = {}

for i in range(len(arr)):
    x = arr[i]
    need = target - x

    if need in mp:
        print([mp[need], i])
        break

    mp[x] = i

