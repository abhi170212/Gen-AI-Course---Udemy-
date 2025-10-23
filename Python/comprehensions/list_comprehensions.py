## [expression for items in iterable if condition]
menu =[
     "javascript ",
     "python ",
     "typescript",
     "java",
     "c#",
     "ruby"
] ;

scripting_lang = [lang for lang in menu if 'script' in lang]
print(scripting_lang);