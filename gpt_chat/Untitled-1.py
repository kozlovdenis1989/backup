def words(text: str) -> str:
    words = text.split(' ')
    while True:
        if '' in words:
            words.remove('')
            continue
        else:
            break
        
    
    return reversed(words)


print(list(words('dgtg grtgrtg    rtgrtg rtgrtt   rtgrt')))