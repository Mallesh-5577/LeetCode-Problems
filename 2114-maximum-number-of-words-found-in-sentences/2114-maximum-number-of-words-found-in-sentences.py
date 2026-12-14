class Solution(object):
    def mostWordsFound(self, sentences):

        max_count = 0
        for i in range(len(sentences)):
            count = len(sentences[i].split())

            if count>max_count:
                max_count = count
        
        return max_count