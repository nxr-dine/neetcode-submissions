class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:

        words = set(wordList)

        if endWord not in words:
            return 0

        queue = deque([(beginWord, 1)])
        visited = {beginWord}

        while queue:

            word, level = queue.popleft()

            if word == endWord:
                return level

            chars = list(word)

            for i in range(len(chars)):

                original = chars[i]

                for c in 'abcdefghijklmnopqrstuvwxyz':

                    chars[i] = c
                    new_word = ''.join(chars)

                    if new_word in words and new_word not in visited:

                        visited.add(new_word)
                        queue.append((new_word, level + 1))

                chars[i] = original

        return 0