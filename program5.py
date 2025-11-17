def find_max_min(*nums):
    if not nums:
        return None
    min_val=max_val=nums[0]
    for n in nums[1:]:
        if n<min_val:
            min_val=n
        if n>max_val:
            max_val=n
    return min_val,max_val
a,b=find_max_min(10,25,5,80,12,8)
print("Minimum:",a)
print("Maximum:",b)