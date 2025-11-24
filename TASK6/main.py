textinfile = open("text.txt", "r", encoding="utf8") # Открываем файл в этой переменной файл контент
newfile = open("NewCoolTextfile.txt", "w+") # cоздаем новый файл
textinfile = textinfile.read() # Перезаписываем в переменную содержимое файла
newfile.write(textinfile) # записываем в новй файл значение переменной