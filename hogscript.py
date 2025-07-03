import sys

def translate_line(line):
    
    indent = len(line) - len(line.lstrip())
    leading_spaces = line[:indent]
    stripped = line.strip()

    
    if stripped.startswith("accio "):
        return f"{leading_spaces}import {stripped[6:]}"
    
    if stripped.startswith("lumos "):
        condition = stripped[6:]
        if not condition.endswith(":"):
            condition += ":"
        return f"{leading_spaces}if {condition}"
    
    if stripped == "nox:":
        return f"{leading_spaces}else:"
    
    if stripped.startswith("expecto "):  
        func = stripped[8:]
        if not func.endswith(":"):
            func += ":"
        return f"{leading_spaces}def {func}"
    
    if stripped.startswith("reducio "):  # For loops
        loop = stripped[8:]
        if not loop.endswith(":"):
            loop += ":"
        return f"{leading_spaces}for {loop}"
    
    if stripped == "wingardium leviosa":  # return
        return f"{leading_spaces}return"
    
    if stripped == "avada kedavra":  # exit
        return f"{leading_spaces}exit()"

    if stripped.startswith("patronus("):  # Keep it as is
        return leading_spaces + stripped

    # Pass through other lines unchanged
    return leading_spaces + stripped

def translate_file(filename):
    with open(filename, "r") as f:
        lines = f.readlines()

    translated_lines = [translate_line(line) for line in lines]

    # Inject patronus function at top
    patronus_def = [
        "def patronus(msg):",
        "    print(msg)",
        ""
    ]
    translated_lines = patronus_def + translated_lines

    output_file = filename.replace(".hp", "_translated.py")
    with open(output_file, "w") as f:
        f.write("\n".join(translated_lines))

    print(f"Translated code saved to {output_file}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 hogscript.py <file.hp>")
        sys.exit(1)
    
    translate_file(sys.argv[1])
