class TrieNode:
        def __init__(self, isWord = False):
            self.isWord = isWord
            self.next = {}

class PrefixTree:
    # each node needs to store:
    # map of each extension character to their node,
    # and a flag that declares if this is a valid word

    # for insertion, traverse through the characters of your word
    # we need to maintain the current node to insert into
    # 

    

    def __init__(self):
        self.head = TrieNode(False)


    def insert(self, word: str) -> None:
        curr = self.head

        for char in word:
            if char not in curr.next:
                curr.next[char] = TrieNode(False)
            
            curr = curr.next[char]
        
        curr.isWord = True

    def search(self, word: str) -> bool:
        curr = self.head

        for char in word:
            if char not in curr.next:
                return False
            
            # the extension exists, jump to it
            curr = curr.next[char]
        
        return curr.isWord

    def startsWith(self, prefix: str) -> bool:
        
        curr = self.head
        for char in prefix:
            if char not in curr.next:
                return False
            
            curr = curr.next[char]

        if curr.isWord:
            return True

        for char_int in range(ord('a'), ord('z')+1):
            if chr(char_int) in curr.next:
                return True
        
        return False
        