import argparse
from pathlib import Path


FROG = r"""
███████╗██╗   ██╗████████╗    
██╔════╝██║   ██║╚══██╔══╝   
█████╗  ██║   ██║   ██║      
██╔══╝  ╚██╗ ██╔╝   ██║      
███████╗ ╚████╔╝    ██║      
╚══════╝  ╚═══╝     ╚═╝      

       E V T . A I
  WINDOWS EVENT INTELLIGENCE

  > Parse. Correlate. Investigate.
"""

# so yeah the cli was built with ai and my edits.
# so much slop i had to sit through , my lazy ahh should've just code it
#but hey makes my life easier

def build_parser():
    parser = argparse.ArgumentParser(
        description=f"Windows Event Triage\n{FROG}",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "-s",
        "--scenario",
        required=True,
        help="scenario name to create or use",
    )
    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()

    if (
        not args.scenario
        or Path(args.scenario).name != args.scenario
        or args.scenario in {".", ".."}
    ):
        parser.error("scenario must be a name, not a path")

    from core.ingestNstore import digestion
    from core.scenario import scenarios
    from core.externalTool import use

    print(FROG)
    scenario = scenarios()
    scenario.newSetup(args.scenario)
    while True:
        try:
            location = input("EVTX file path (or 'exit' to run Hayabusa): ").strip()
        except EOFError:
            print()
            break

        if location.lower() == "exit":
            break
        if not location:
            continue

        source = Path(location).expanduser()
        if not source.is_file():
            print(f"File does not exist: {source}")
            continue

        folder, connection = scenario.openSetup(args.scenario)
        scenario.addFile(source, folder, connection)

        ingest = digestion(args.scenario)
        try:
            ingest.store(source.name)
        finally:
            ingest.con.close()

        print(f"Ingested {source.name} into scenario '{args.scenario}'.")

    use(args.scenario)


if __name__ == "__main__":
    main()
