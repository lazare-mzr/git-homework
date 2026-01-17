def fvs(s):
    result = {}
    for ca in s:
        if ca in result:
            result[ca] += 1
        else:
            result[ca] = 1
    return result

print(fvs('hello'))
