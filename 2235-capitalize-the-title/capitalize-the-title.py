class Solution:
    def capitalizeTitle(self, title: str) -> str:
        result = []
        words = title.strip().split()
        for word in words:
            if len(word) >= 3:
                result.append(word.capitalize())
            else:
                result.append(word.lower())

        return " ".join(result)
        