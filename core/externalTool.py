from pathlib import Path 

name = "hayabusa"


def check():
    matches = [
        path for path in Path(__file__).resolve().parent.parent.rglob("*")
        if path.is_file() and name.lower() in path.name.lower()
    ]

    if matches :
        print("Found matching files:")
        for path in matches:
            return(path)
    else:
        print("please install latest version of hayabusa for you pc")

def use(file):
    pass

if __name__ == "__main__":
    path = check()