class Solution:
    def simplifyPath(self, path: str) -> str:
        stack = []
        path2 = path.split("/")
        print(path2)
        for p in path2:
            if stack and p == "..":
                stack.pop()
                continue
            if not stack and p == "..":
                continue
            if p == "" or p == '.':
                continue
            stack.append(p)
        final_str = ""
        for s in stack:
            final_str += "/"
            final_str += s
        if not stack:
            return '/'
        return final_str