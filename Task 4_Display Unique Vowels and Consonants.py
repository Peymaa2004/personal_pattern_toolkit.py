#Task 4: Display Unique Vowels and Consonants

def find_unique_vowels_consonants(full_name, keyword):
    combined = (full_name + keyword).replace(" ", "").lower()
    vowels = set()
    consonants = set()
    for ch in combined:
        if ch.isalpha():
            if ch in "aeiou":
                vowels.add(ch)
            else:
                consonants.add(ch)
    return sorted(vowels), sorted(consonants)

v, c = find_unique_vowels_consonants("Pema K Rinchen", "Peyma")
print("Vowels:", v)
print("Consonants:", c)