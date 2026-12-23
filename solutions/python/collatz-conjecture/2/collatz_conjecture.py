def steps(number):
    if number <= 0:
        raise ValueError("Only positive integers are allowed")

    count = 0
    while number != 1:
        '''number = 3*(number+1) if number%2 else number/2
        steps +=1
        return steps
        '''
        if number %2 == 0:
            
            number /=2
        else:
            number = number * 3+1
        count += 1
       
    return count

"""def steps(n):
    if n <= 0:
        raise ValueError('Only positive integers are allowed')
    steps = 0
    while n != 1:
        n = 3 * n + 1 if n % 2 else n / 2
        steps += 1
    return steps
"""