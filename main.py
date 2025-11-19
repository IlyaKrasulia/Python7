import string

# Функція для безпечного відкриття файлу (як у прикладі)
def Open(file_name, mode):
    try:
        file = open(file_name, mode, encoding='utf-8')
    except IOError:
        print("File", file_name, "wasn't opened!")
        return None
    else:
        print("File", file_name, "was opened!")
        return file

# Допоміжна функція: перевірка, чи є в слові подвоєні літери
def has_double_letters(word):
    # Переводимо в нижній регістр, щоб 'A' == 'a'
    word_lower = word.lower() 
    for i in range(len(word_lower) - 1):
        # Перевіряємо, чи поточна літера дорівнює наступній і чи це буква (а не цифра)
        if word_lower[i] == word_lower[i+1] and word_lower[i].isalpha():
            return True
    return False

# --- ЕТАП А: Створення файлу TF7_1 ---
file1_name = "TF7_1.txt"
file2_name = "TF7_2.txt"

file_1_w = Open(file1_name, "w")

if file_1_w:
    # Записуємо речення з різними словами (і з подвоєнням, і без) та розділовими знаками
    text_content = "Summer is coming soon. We need to collect berries, apples, and coffee! Success is waiting."
    file_1_w.write(text_content)
    print(f"Information was successfully added to {file1_name}!")
    file_1_w.close()
    print(f"File {file1_name} was closed!")

# --- ЕТАП Б: Читання TF7_1 та запис у TF7_2 ---
file_1_r = Open(file1_name, "r")
file_2_w = Open(file2_name, "w")

if file_1_r and file_2_w:
    content = file_1_r.read()
    
    # Заміна пунктуації на пробіли, щоб коректно виділити слова (наприклад "apple," -> "apple")
    for p in string.punctuation:
        content = content.replace(p, " ")
    
    # Розбиваємо текст на окремі слова
    words = content.split()
    
    found_any = False
    for word in words:
        if has_double_letters(word):
            file_2_w.write(word + '\n')
            found_any = True
            
    # Якщо слів з подвоєнням не знайдено
    if not found_any:
        file_2_w.write("Words with double letters not found.")

    file_1_r.close()
    file_2_w.close()
    print("Files were closed!")

# --- ЕТАП В: Виведення результату з TF7_2 ---
print("\n--- Result in TF7_2.txt ---")
file_2_r = Open(file2_name, "r")

if file_2_r:
    for line in file_2_r:
        print(line.strip()) # .strip() прибирає зайві переноси рядків
    
    file_2_r.close()
    print(f"File {file2_name} was closed!")