# Simple Spam Mail Detection Program
# List of spam keywords
spam_words = [
    "lottery",
    "winner",
    "prize",
    "free",
    "click here",
    "offer",
    "money",
    "click",
    "claim"
]

# Get email from user
email = input("Enter your email message:\n")

# Convert email to lowercase
email = email.lower()

# Check for spam words
spam = False

for word in spam_words:
    if word in email:
        spam = True
        break

# Display result
if spam:
    print("\nResult: Spam Mail")
else:
    print("\nResult: Not Spam Mail")