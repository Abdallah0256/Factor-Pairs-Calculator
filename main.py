# Vars
info = {'name': 'N/A', 'age': 0, 'Country': 'USA'}

# Main

print("Willkommen bei meiner App\nKann Ich einige Infos erhalten?")
for key in info:
    print(f'Kann ich es haben: {key}?')
    value = input('>>')
    value = int(value) if key == 'age' else value
    info[key] = value
if info['age'] <= 30:
    msg = f'{info["age"]}! Sie sind noch jung!'
else:
    msg = f'{info["age"]}! Sie sind sehr alt!'
print(f'Guten Tag, Hr. {info["name"]}!\nDas ist das erste Mal einen aus {info["Country"]} zu sehen!\n{msg}')
print('==================')
factor = int(input("Please insert the number to get its factor:\n>> "))
print("Factor(s) of ", factor, " is/are:")
for i in range(1, int(factor ** 0.5) + 1):
    
    if factor % i == 0:
        pair = factor // i
        print(f'{i}, {pair}')
