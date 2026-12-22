class Solution:
    def isAlienSorted(self, words: List[str], order: str) -> bool:
        alphabet = {}
        for l in range(len(order)):
            alphabet[order[l]] = l


        for w in range(len(words) - 1):
            for l in range(len(words[w])):
                if l > len(words[w + 1]) - 1:
                    return False
                letter = words[w][l]
                letter2 = words[w + 1][l]
                if alphabet[letter] < alphabet[letter2]:
                    break
                if alphabet[letter] > alphabet[letter2]:
                    return False
        return True           