
class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        result = []

        def backtrack(choice, open_count, close_count):

            if len(choice) == 2 * n:
                result.append(choice)
                return

            # Make choice: add opening parenthesis
            if open_count < n:
                backtrack(choice + "(", open_count + 1, close_count)

            # Make choice: add closing parenthesis
            if close_count < open_count:
                backtrack(choice + ")", open_count, close_count + 1)

        backtrack("", 0, 0)
        return result
