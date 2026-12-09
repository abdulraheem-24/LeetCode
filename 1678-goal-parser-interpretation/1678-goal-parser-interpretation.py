class Solution:
    def interpret(self, command: str) -> str:
        result = ""
        for i in range(len(command)):
            if command[i] not in ["(",")"]:
                result += command[i]
            if command[i] == ")" :
                if command[i-1] == "(" :
                    result += "o"  

        return result 