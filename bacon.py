print("If you would like to stop, enter 'stop' in the input box.")
code = str(input("Enter the full code in A B sequence: ")).lower()
five_chunk = 5
def exit(letter):
    if code == "stop":
        print("Have a happy and nice day!")
        exit
    else:
        next_letter = True
        return next_letter

def five_spilt(code, length):
    its_split = [code[i:i+length] for i in range(0, len(code), length)]
    return its_split

its_split = five_spilt(code, five_chunk)
print("Split chunks:", its_split)

def bacon_check(its_split):
    bacon_dict = {
        "aaaaa": "A",
        "aaaab": "B",
        "aaaba": "C",
        "aaabb": "D",
        "aabaa": "E",
        "aabab": "F",
        "aabba": "G",
        "aabbb": "H",
        "abaaa": "I",
        "abaab": "K",
        "ababa": "L",
        "ababb": "M",
        "abbaa": "N",
        "abbab": "O",
        "abbba": "P",
        "abbbb": "Q",
        "baaaa": "R",
        "baaab": "S",
        "baaba": "T",
        "baabb": "U",
        "babaa": "W",
        "babab": "X",
        "babba": "Y",
        "babbb": "Z"
    }
    decoded = ""
    for j in its_split:
        if j in bacon_dict:
            decoded += bacon_dict[j]
        else:
            decoded += "?"  # For invalid chunks
    return decoded

result = bacon_check(its_split)
print("Decoded message:", result)