
with open("notes.txt" , "r") as file:
   # file.write("learning python")

   content = file.read()
   print(content)

with open("notes.txt", "a", encoding="utf-8") as file:
    file.write("Learning Generative AI\n")

print("Append mode(a): New content added.")



#Read and write mode (r+)
with open("notes.txt", "r+", encoding="utf-8") as file:
    print("\n4. Read and write mode (r+):")

    print("Before writing:")
    print(file.read())
    file.write("Practising Python\n")

    file.seek(0)

    print("After writing:")
    print(file.read())


# Write and read mode (w+)
with open("notes.txt", "w+", encoding="utf-8") as file:
    file.write("Starting a new file using w+\n")

    file.seek(0)

    print("5. Write and read mode (w+):")
    print(file.read())


#Append and read mode (a+)
with open("notes.txt", "a+", encoding="utf-8") as file:
    file.write("Adding another line using a+\n")

    file.seek(0)

    print("6. Append and read mode (a+):")
    print(file.read())
# Exclusive creation
try:
    with open("exclusive_practice.txt", "x", encoding="utf-8") as file:
        file.write("This file was created using x mode.\n")

    print("Exclusive creation mode (x): New file created.")

except FileExistsError:
    print("Exclusive creation mode (x): File already exists.")
