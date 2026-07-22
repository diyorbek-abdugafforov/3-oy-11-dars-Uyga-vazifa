sozlar =  input("So'z kiriting: ")
natija = ""
unli = "aeiouAEIOU"
for i in sozlar:
    if i in unli:
        natija+="*"
        
    else:
        natija+=i
print(natija)