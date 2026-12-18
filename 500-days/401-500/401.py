def fun(a, *args, s = '!') :
    print(a, s)
    for i in args :
        print(i, s)
fun(100)
