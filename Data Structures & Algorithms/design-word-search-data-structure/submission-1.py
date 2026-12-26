class TrieNode:
    def __init__(self, isWord = False):
        self.isWord = isWord
        self.next = {}

class WordDictionary:
    # define a recursive function so that we can support .
    # implement a trie
    def __init__(self):
        self.head = TrieNode()

    def addWord(self, word: str) -> None:
        curr = self.head
        for char in word:
            if char not in curr.next:
                curr.next[char] = TrieNode()
            curr = curr.next[char]
        
        curr.isWord = True

    def search(self, word: str) -> bool:
        
        def dfs(i, curr):
            if i == len(word):
                return curr.isWord
            
            # we are not at the end of the word yet
            # look for this character
            if word[i] == '.':
                # try all options
                
                for char in curr.next:
                    if dfs(i+1, curr.next[char]):
                        return True
                return False
            else:
                # this is a regular character
                # if the extension doesn't exist, return false
                if word[i] not in curr.next:
                    return False
                
                # the extension exists, pursue it
                return dfs(i+1, curr.next[word[i]])
        return dfs(0, self.head)
            
