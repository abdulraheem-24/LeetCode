class Solution:
    def interpret(self, command: str) -> str:
        result = ""
        for i in range(len(command)):
            if command[i] == "G":
                result += command[i]
            elif command[i] == "(" and command[i:i+2] == "()" :
                result += "o"  
            elif command[i] == "(" and command[i:i+4] == "(al)":
                result += "al"
        return result 