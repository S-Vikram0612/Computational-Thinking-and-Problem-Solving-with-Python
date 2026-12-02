'''
Write a Python program that reads a social media post and displays all hashtags present in it.
Input: Learning #Python and #AI at #SNUChennai
Output: #Python #AI #SNUChennai
'''

post = input("Enter a social media post: ")
words = post.split()
print("Hashtags:")
for word in words:
    if word.startswith("#"):
            print(word)
