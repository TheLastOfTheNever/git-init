s = "Python - пойдет"
print(s[0:6])             
print(s[::-1])            
print(len(s))

print(s.lower(), s.upper())
print("  текст  ".strip())
print(s.replace("пойдет", "удобно"))
words = s.split()  
print("-".join(words))
print("это" in s, s.startswith("Py"), s.count("о"))
print("42".isdigit(), "abc".isalpha())

price = 1234.5678
print(f"{price:,.2f} ₽")
print(f"{'итог':>10}|")