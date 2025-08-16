import hashlib
SALT = "DECILVL4"

def MasterkeyEvaluation(password):
    booleanFlag1 = len(password) >= 16
    booleanFlag2 = sum(c.isalpha() for c in password) >= 8
    booleanFlag3 = sum(c.isdigit() for c in password) >= 2
    booleanFlag4 = sum(not c.isalnum() for c in password) >= 2

    if booleanFlag1 and booleanFlag2 and booleanFlag3 and booleanFlag4:
        return True
    else:
        non_compliant_message = "Non-compliant. The given password did not pass the following criteria:"
        if not booleanFlag1:
            non_compliant_message += "\n  - Rule 1: Password length should be at least 16 characters."
        if not booleanFlag2:
            non_compliant_message += "\n  - Rule 2: Password should contain at least 8 letters."
        if not booleanFlag3:
            non_compliant_message += "\n  - Rule 3: Password should contain at least 2 numbers."
        if not booleanFlag4:
            non_compliant_message += "\n  - Rule 4: Password should contain at least 2 symbols."
        return non_compliant_message

def HashPaswrd(masterKey):
    return hashlib.sha256((masterKey + SALT).encode()).hexdigest()

def comparePaswrd(file_path, InputedPasswrd):
    try:
        with open(file_path, 'r') as file:
            return HashPaswrd(InputedPasswrd) == file.read().strip()
    except FileNotFoundError:
        return False

def CreateMasterKey(file_path):
    while True:
        print("Create a new Master Key: ", end="", flush=True)
        MasterKey = input().strip()
        
        if MasterKey:
            evaluation = MasterkeyEvaluation(MasterKey)
            if evaluation is not True:
                print(evaluation, flush=True)
                print("Please create a stronger master key\n", flush=True)
                continue
            
            print("Confirm your master Key: ", end="", flush=True)
            ConfirmKey = input().strip()
            
            if MasterKey == ConfirmKey:
                with open(file_path, 'w') as file:
                    file.write(HashPaswrd(MasterKey))
                print("Master Key created successfully!", flush=True)
                break
            else:
                print("Master Key doesn't match. Try again.", flush=True)
        else:
            print("Try again\n", flush=True)

def main():
    file_path = "masterkey.txt"
    maxTrys = 3
    
    try:
        with open(file_path, 'r') as file:
            for tries in range(maxTrys):
                print("Enter your master Key: ", end="", flush=True)
                InputedPasswrd = input().strip()
                
                if comparePaswrd(file_path, InputedPasswrd):
                    print("Master Key verified.\nWelcome to your password vault!!", flush=True)
                    return
                else:
                    TriesRemaning = maxTrys - (tries + 1)
                    print(f"Incorrect master Key. {TriesRemaning} tries remaining.", flush=True)
                    
            print("Incorrect master Key. No tries remaining.", flush=True)
            print("Would you like to create a new master Key? (yes/no): ", end="", flush=True)
            create_new = input().strip().lower()
            if create_new == "yes":
                CreateMasterKey(file_path)
            else:
                print("Exiting the program!", flush=True)
    except FileNotFoundError:
        print("Welcome! Let's set up your master Key.", flush=True)
        CreateMasterKey(file_path)

if __name__ == "__main__":
    main()