# Windows Event Triage

Windows Event Triage is a Python tool for ingesting Windows Event Log (`.evtx`) files, normalizing their contents, identifying potentially suspicious events, and creating a document that describes the investigated attack timeline.

The project combines related event logs into a SQLite database, matches events against a set of Hayabusa rules, and exports the findings as JSON. Sensitive data is redacted or altered to keep it private. The resulting JSON is intended to be small enough to send to an LLM for creating a summary of the attack timeline.

If further investigation is needed, a small agentic loop is used with a configured rate limit, allowing the LLM to query the database for events that may be relevant to the investigation. The retrieved data is then structured into a well-defined document for a forensic report.
 
See [PROGRESS.md](./misc/PROGRESS.md) for implemented features, planned work, and scrapped ideas.

███████╗██╗   ██╗████████╗    
██╔════╝██║   ██║╚══██╔══╝   
█████╗  ██║   ██║   ██║      
██╔══╝  ╚██╗ ██╔╝   ██║      
███████╗ ╚████╔╝    ██║      
╚══════╝  ╚═══╝     ╚═╝      

       E V T . A I
  WINDOWS EVENT INTELLIGENCE

  > Parse. Correlate. Investigate.

## Why This Project

EVTX files are binary and can contain large volumes of event data. This project narrows that data down to:

- Related events from multiple EVTX files
- Structured JSON that is easier to review and send to downstream tools
- Agentic loops used to cross-examine findings

The original EVTX files remain available for full analysis in Event Viewer or another forensic tool.

## AI-Assisted Development

Most of the project implementation and test cases were written by me. AI assistance was used for selected tasks, but the majority of the code was written by hand.

