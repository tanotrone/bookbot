letters = {'a' : 0,
           "b" : 0,
           "c" : 0,
           "d" : 0,
           "e" : 0,
           "f" : 0,
           "g" : 0,
           "h" : 0,
           "i" : 0,
           "j" : 0,
           "k" : 0,
           "l" : 0,
           "m" : 0,
           "o" : 0,
           "p" : 0,
           "q" : 0,
           "r" : 0,
           "s" : 0,
           "t" : 0,
           "u" : 0,
           "v" : 0,
           "w" : 0,
           "x" : 0,
           "y" : 0,
           "z" : 0,
           " " : 0,
           "." : 0,
           "," : 0,
           "?" : 0,
           ";" : 0,
           ":" : 0,
           "'" : 0,
           "!" : 0}

def word_count(text):
    nums = text.split()
    counter = 0
    for i in nums:
        counter += 1
    return counter

#def char_count(text):
    #low = text.lower()
    #for i in low:
        #if i in letters.keys():
            #letters[i] += 1
    #return letters

# python
def char_count(text):
    counts = {}
    for ch in text.lower():
        if 'a' <= ch <= 'z':
            counts[ch] = counts.get(ch, 0) + 1
    return counts

def sort_on(d):
    return d["num"]

def sortdict(dict):
    sorted = []
    for item in dict:
        sorted.append({"char": item, "num": dict[item]})
    sorted.sort(reverse=True, key=sort_on)
    return sorted  # Add this line!

         


