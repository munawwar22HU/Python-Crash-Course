# Strings 

name = "ada lovelace"
print(name.title())

# Changing Case in a String with Methods
name = "Ada Lovelace"
print(name.upper())
print(name.lower())

# Combining or Concatenating Strings
first_name = "ada"
last_name = "lovelace"
full_name = first_name +  " " + last_name
print(full_name)


print("Hello, " + full_name.title() + "!")

# Adding Whitespace to Strings with Tabs or Newlines

print("Python")
print("\tPython")
print("Languages:\nPython\nC\nJavaScript")
print("Languages:\n\tPython\n\tC\n\tJavaScript")

# Stripping Whitespace

favorite_language = 'python '
print(favorite_language,end=":\n")
print(favorite_language.rstrip(),end=":\n")
favorite_language =  favorite_language.rstrip()
print(favorite_language,end=":\n")

favorite_language = ' python '
print(":"+favorite_language+":")
print(favorite_language.rstrip(),end=":\n")
print(favorite_language.lstrip(),end=":\n")
print(favorite_language.strip(),end=":\n")
