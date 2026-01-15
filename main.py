# ABRI EL ARCHIVO INVITED_NAMES Y ASIGNE LOS NOMBRES  AUNA LISTA CON READLINES
with open("./Input/Names/invited_names.txt") as names:
    names_list = names.readlines()

# ABRI STARTING_LETTER Y LA ASIGNE A UNA VARIABLE
with open("./Input/Letters/starting_letter.txt") as letter:
    letter_body = letter.read()


for name in names_list:
    updated_name = name.strip("\n")
    letter_by_name = letter_body.replace("[name]", f"{updated_name}")
    with open(f"./Output/ReadyToSend/{updated_name}_letter.txt", mode="x") as completed_letters:
        completed_letters.write(letter_by_name)