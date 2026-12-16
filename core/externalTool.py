from pathlib import Path 
import subprocess

# checks if hayabusa is anywhere in the project .
# honeslty why am i doing this , it's not a app for UX. extra work
def check(name):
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

#god can't the file systems just work? also it's for mac and linux 
#i can't windows , i'm lazy 
def use(secnario):
    project_dir = Path(__file__).resolve().parent.parent
    evtx_dir = project_dir / "scenarios" / secnario
    output_file = evtx_dir / "events.json"

    subprocess.run(
        [
            str(project_dir / "misc" / "hayabusa-4.5.2-mac-aarch64"),
            "dfir-timeline",
            "-t", "json",
            "-d", str(evtx_dir),
            "-o", str(output_file),
        ],
        check=True,
        text=True,
    )
    # many errors , give the process it's own terminal
