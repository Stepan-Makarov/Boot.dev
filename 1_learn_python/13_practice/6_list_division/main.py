def divide_list(nums, divisor):
    output_list = []
    for num in nums:
        num /= divisor
        output_list.append(num)
    return output_list
