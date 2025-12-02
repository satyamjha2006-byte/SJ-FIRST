class VowelProcessor:
    def __init__(self):
        # Define vowels for efficient lookup
        self.vowels = set("aeiouAEIOU")

    def count_vowels(self, s: str) -> int:
        """
        Count the number of vowels in a string.
        
        Args:
            s: Input string to process
            
        Returns:
            Integer count of vowels in the string
        """
        count = 0
        for char in s:
            if char in self.vowels:
                count += 1
        return count
	# write your code here...
    def reverse_words(self, s):
        return ' '.join(reversed(s.split()))
          
obj = VowelProcessor()
print("1. count")
print("2. reverse")
choice = int(input("Select: "))
if choice == 1:
	b = input()
	c = input()
	obj.count_vowels(b, c)
elif choice == 2:
	a = input()
	obj.reverse_words(a)
else:
	print("Invalid")