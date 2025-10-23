def chai_machine(chai_type, size):
    """Returns a message based on chai type and size using match-case"""
    
    match chai_type:
        case "Ginger":
            match size:
                case "Small":
                    return "Ginger Chai (Small) - ₹15 🍵"
                case "Medium":
                    return "Ginger Chai (Medium) - ₹25 🍵"
                case "Large":
                    return "Ginger Chai (Large) - ₹35 🍵"
                case _:
                    return "Invalid size selected for Ginger Chai ❌"
        
        case "Masala":
            match size:
                case "Small":
                    return "Masala Chai (Small) - ₹20 🌿"
                case "Medium":
                    return "Masala Chai (Medium) - ₹30 🌿"
                case "Large":
                    return "Masala Chai (Large) - ₹40 🌿"
                case _:
                    return "Invalid size selected for Masala Chai ❌"
        
        case "Lemon":
            return f"Lemon Tea ({size}) - ₹25 🍋"
        
        case _:
            return "Sorry, this chai is not available 😔"


print(chai_machine("Ginger" ,"Small"))
print(chai_machine("Lemon" ,"Small"))
print(chai_machine("Black" ,"Small"))
