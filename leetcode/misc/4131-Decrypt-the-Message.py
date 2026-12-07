class Solution:
    def decryptMessage(self, s: str) -> str:
        tokens = s.split(" ")
        result = []

        for token in tokens:
            word, key = token.split("#")
            key = int(key)

            decrypted = ""

            for ch in word:
                pos = ord(ch) - ord('a')
                new_pos = (pos - key) % 26
                new_ch = chr(ord('a') + new_pos)

                decrypted += new_ch

            result.append(decrypted)

        return " ".join(result)
        