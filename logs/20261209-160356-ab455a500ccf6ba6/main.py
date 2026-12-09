nums = list(map(int, input().split()))
k = int(input())
result =[]
for i in range(len(nums)):
    for j in range(i + 1, len(nums)):
        if nums[i] + nums[j] == k:
           pair = (nums[i], nums[j])
           if pair not in result:
              result.append((nums[i],nums[j]))
result.sort(key=lambda p : p[0])
print(result)
          