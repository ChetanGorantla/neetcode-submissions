class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> List[str]:
        # construct all possible sentences that can be made by splitting words
        # at each index we need to survey how much space is left in the string
        # and choose word candidates from there that match
        
        # possible optimization: memoize and store the possible extensions
        # we can make from this position?
        # and if we locate a memoized answer we need to combine the current path
        # with all possible extensions?

        # actually we can't do that because we have to maintain curr and that state is unique

        # instead of finding candidates in wordDict, we can make a trie
        # and search through all our candidates from there
        # the trie node should contain: curr value, 26 children, and if this is a word or not
        # 

        # at a step, we need to do dfs on our trie in comparison to where we are at
        # in the string
        # 
        class TrieNode:
            def __init__(self, isWord: bool):
                self.children = {}
                self.isWord = isWord

        
        root = TrieNode(False)
        for word in wordDict:
            curr = root
            for char in word:
                curr = curr.children.setdefault(char, TrieNode(False))
            curr.isWord = True

        out = []
        def search(i, curr):
            if i == len(s):
                out.append(" ".join(curr))
                return
            
            # we are not at the end yet
            # we still have more space to go, but not sure if we have any good
            # extensions
            # look for candidates
            
            # walk down and search what we find as matching
            j = i
            node = root
            while j < len(s) and s[j] in node.children:
                node = node.children[s[j]]
                j+=1

                if node.isWord:
                    curr.append(s[i:j])
                    search(j, curr)
                    curr.pop()
                    
            
        
        search(0, [])
        return out
