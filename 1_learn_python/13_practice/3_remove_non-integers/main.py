def remove_nonints(nums):
    output_list = []
    for num in nums:
        if type(num) == int:
            output_list.append(num)
    return output_list