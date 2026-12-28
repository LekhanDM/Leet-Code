class Solution:
    def letterCasePermutation(self, s: str) -> list[str]:
        result = []
        path = []
        def backtrack(index):
            if index == len(s):
                result.append("".join(path))
                return 
            if s[index].isalpha():
                # choice 1 : lowercase
                path.append(s[index].lower())
                backtrack(index+1)
                path.pop()

                #choice 2 : uppercase
                path.append(s[index].upper())
                backtrack(index+1)
                path.pop()
            else:
                path.append(s[index])
                backtrack(index+1)
                path.pop()
        backtrack(0)
        return result