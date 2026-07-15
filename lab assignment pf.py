s = "mudassir zaib"
vowels = "aeiouAEIOU"
count = 0
for i in s:
    if i in vowels:
        count += 1
print(count)
print(s[::-1])
print(s.upper())