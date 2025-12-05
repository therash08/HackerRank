n = int(input())
arr = list(map(int, input().split()))

max_score = max(arr)

# Remove all occurrences of the maximum number
while max_score in arr:
    arr.remove(max_score)

# Runner-up is the new max
print(max(arr))
