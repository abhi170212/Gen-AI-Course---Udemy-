# {expression for item in}

fav_lang = [
     'js','python' ,'js','python','typescript','rust','go','solana','c#','c++'
]

unique_lang = {lang for lang in fav_lang if(len(lang) >4)}

print(unique_lang);

receipes = {
     "masala chai" :["ginger","cardamom","cloves"],
     "Elaichi Chai" :["cardamom","milk"],
     "Spicy Chai":["ginger","black pepper","clove"]
}

unique_spices = { spice for ing in receipes.values() for spice in ing}

print(unique_spices)