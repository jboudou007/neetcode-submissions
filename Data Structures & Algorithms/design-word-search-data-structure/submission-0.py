class TreeNode:
    def __init__(self):
        self.children = {}
        self.end_of_word = False

class WordDictionary:

    def __init__(self):
        self.root = TreeNode()
        

    def addWord(self, word: str) -> None:
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TreeNode()
            node = node.children[char]
        node.end_of_word = True        
        

    def search(self, word: str) -> bool:
        #We dfs recursively through the trie
        #if the character at the index is '.', then we try all the children
        #otherwise, we go down the branch of that character
        def dfs(index, node):
            if index == len(word):
                return node.end_of_word

            char = word[index]
            if char == '.':
                for child in node.children.values():
                    if dfs(index + 1, child):
                        return True
                return False

            else:
                if char not in node.children:
                    return False
                else:
                    return dfs(index + 1, node.children[char])    

        return dfs(0, self.root)
