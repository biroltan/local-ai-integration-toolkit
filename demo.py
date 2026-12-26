import json
from datetime import datetime, timezone
from src.local_ai import Client, FixtureTransport, Settings, in_window
from report_view import write_report

def run():
    fixture=FixtureTransport();settings=Settings();result=Client(settings,fixture).summarize('Synthetic enquiry: summarise the local integration workflow.')
    payload={'transport':'offline fixture','live_enabled':settings.live_enabled,'automatic_startup':False,
             'requests_to_fixture':fixture.calls,'network_requests':0,'sample_window_open':in_window(datetime(2026,12,26,6,0,tzinfo=timezone.utc)),
             'response':result}
    write_report('Local AI Integration Toolkit','Inspect an Ollama-compatible protocol workflow with a deterministic fixture and explicit transport boundaries.',
        {'Fixture requests':fixture.calls,'Network requests':0,'Live transport':'Disabled','Response':'Validated'},
        ['Validate a numeric loopback configuration','Build an Ollama-compatible JSON request','Call a deterministic injected fixture','Validate completed structured output'],payload)
    return payload

if __name__=='__main__':print(json.dumps(run(),indent=2))
