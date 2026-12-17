class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        res = []
        digitToChar = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "qprs",
            "8": "tuv",
            "9": "wxyz",
        }
        def dfs(digit_index,subset):
            if subset and len(subset) == len(digits):
                res.append(subset)
                return 
            digits_letters = digitToChar.get(digits[digit_index],"")
            for i in digits_letters:
                dfs(digit_index+1, subset+i)
        if not digits:
            return []
        dfs(0,"")
        return res
