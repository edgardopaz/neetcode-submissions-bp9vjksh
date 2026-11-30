class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        sentence = ""

        for letter in s:
            if letter.isalnum():
                sentence += letter
            
        rev_sentence = sentence[::-1]

        return sentence == rev_sentence
