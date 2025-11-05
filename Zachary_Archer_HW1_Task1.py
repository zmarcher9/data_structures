def next_greater_elements(arr):
    n = len(arr)
    result = [-1] * n # Initialize result with -1
    stack = []

    for i in range (n -1, -1, -1): # Array travels from right to left
        while stack and stack[-1] <= arr[i]: # Pop elements from stack smaller than or equal to current
            stack.pop()
        if stack: 
            result[i] = stack[-1]
        # Push current element to stack
        stack.append(arr[i])

    return result

#driver code
arr = [2,1,4,3]
print(f'Output {next_greater_elements(arr)}')


            