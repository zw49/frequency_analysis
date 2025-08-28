import matplotlib.pyplot as plt
import re
import sys


def main():
    text = ""

    with open(sys.argv[1], "r") as f:
        text = f.read()

    alphabet_distribution = {
        "a": 0,
        "b": 0,
        "c": 0,
        "d": 0,
        "e": 0,
        "f": 0,
        "g": 0,
        "h": 0,
        "i": 0,
        "j": 0,
        "k": 0,
        "l": 0,
        "m": 0,
        "n": 0,
        "o": 0,
        "p": 0,
        "q": 0,
        "r": 0,
        "s": 0,
        "t": 0,
        "u": 0,
        "v": 0,
        "w": 0,
        "x": 0,
        "y": 0,
        "z": 0,
    }

    clean_text = re.sub(r"[^a-zA-Z]", "", text)

    for letter in clean_text.lower().replace(" ", ""):
        alphabet_distribution[letter] += 1

    sorted_keys = sorted(alphabet_distribution, key=alphabet_distribution.get, reverse=True)
    sorted_vals = []
    for key in sorted_keys:
        print(key, alphabet_distribution[key])
        sorted_vals.append(alphabet_distribution[key])
     

    plt.bar(sorted_keys, sorted_vals)
    for key in alphabet_distribution.keys():
        print(key)
    plt.ylabel("Frequency")
    plt.xlabel("Letter")
    plt.show()


if __name__ == "__main__":
    main()
