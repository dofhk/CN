def char_count(d): return str(len(d)) + "|" + d
def char_deframe(f): l, d = f.split("|"); return d[:int(l)]

def char_stuff(d): return "#" + d.replace("\\", "\\\\").replace("#", "\\#") + "#"
def char_unstuff(f): return f[1:-1].replace("\\#", "#").replace("\\\\", "\\")

def bit_stuff(d):
    c = 0; r = ""
    for b in d:
        r += b
        if b == '1':
            c += 1
            if c == 5:
                r += '0'; c = 0
        else:
            c = 0
    return "01111110" + r + "01111110"

def bit_unstuff(f):
    d = f[8:-8]
    c = 0; r = ""; i = 0
    while i < len(d):
        r += d[i]
        if d[i] == '1':
            c += 1
            if c == 5:
                i += 1; c = 0
        else:
            c = 0
        i += 1
    return r


data = "HELLO"

print("Character Count:")
f = char_count(data)
print("Frame:", f)
print("Deframed:", char_deframe(f))

print("\nCharacter Stuffing:")
f = char_stuff(data)
print("Frame:", f)
print("Deframed:", char_unstuff(f))

print("\nBit Stuffing:")
bits = "0111110111110"
f = bit_stuff(bits)
print("Frame:", f)
print("Deframed:", bit_unstuff(f))