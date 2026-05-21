#Task 3: Character Frequency Using Dictionary

def count_character_frequency(name):
    freq = {}
    for ch in name.replace(" ", "").lower():
        freq[ch] = freq.get(ch, 0) + 1
    return freq

freq = count_character_frequency("Pema K Rinchen")
print(freq)