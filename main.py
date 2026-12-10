import argparse
from pathlib import Path


FROG = r"""
███████╗██╗   ██╗████████╗    █████╗ ██╗
██╔════╝██║   ██║╚══██╔══╝   ██╔══██╗██║
█████╗  ██║   ██║   ██║      ███████║██║
██╔══╝  ╚██╗ ██╔╝   ██║      ██╔══██║██║
███████╗ ╚████╔╝    ██║      ██║  ██║██║
╚══════╝  ╚═══╝     ╚═╝      ╚═╝  ╚═╝╚═╝

       E V T . A I
  WINDOWS EVENT INTELLIGENCE

  > Parse. Correlate. Investigate.
"""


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
    parser.add_argument(
        "-f",
        "--file",
        required=True,
        help="EVTX file to ingest",
    )
    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()

    source = Path(args.file).expanduser()
    if not source.is_file():
        parser.error(f"file does not exist: {source}")

    if (
        not args.scenario
        or Path(args.scenario).name != args.scenario
        or args.scenario in {".", ".."}
    ):
        parser.error("scenario must be a name, not a path")

    from core.ingestNstore import digestion
    from core.scenario import scenarios

    print(FROG)
    scenario = scenarios()
    scenario.newSetup(args.scenario)
    folder, connection = scenario.openSetup(args.scenario)
    scenario.addFile(source, folder, connection)

    ingest = digestion(args.scenario)
    try:
        ingest.store(source.name)
    finally:
        ingest.con.close()

    print(f"Ingested {source.name} into scenario '{args.scenario}'.")


if __name__ == "__main__":
    main()
