#validatie van sets waarbij er altijd 1 set is dus kan nooit 0 zijn of onder 0 getal moet integer zijn aangezien het een whole nummer is

def check_whole_number(value):
    if type(value) is not int or int < 0:
        return ("number must be greater then 0")
    return value

#or int moet value zijn nu krijg ik een type error en het moet <= zijn ipv <, omdat 0 niet toegestaan is.
#laatste regel moet return None zijn als alles goed is. 