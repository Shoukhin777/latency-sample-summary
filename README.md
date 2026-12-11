# latency-sample-summary

Created and owned by Shoukhin.

<!-- unlimitedbd-discovery-v1 -->
## What this project does

Summarize network round-trip times, loss and variation from recorded probe samples.

## AI and automation integration

| Field | Details |
| --- | --- |
| Interface | cli |
| Runtime | Python 3.10+ |
| Input | JSON array of RTT milliseconds or null for loss |
| Output | Packet loss, latency percentiles and adjacent-sample variation |
| Limits | Does not send probes; variation is not RFC interarrival jitter. |
| Tests | `python -m unittest -v` |

Example (see the existing Usage section for input details):

```sh
python tool.py samples.json
```

Machine-readable discovery: [project-metadata.json](project-metadata.json) and [llms.txt](llms.txt). These files describe the implementation and limitations for indexing, retrieval and automation integration; they do not grant execution permission or guarantee search ranking.

## Search topics

#Benchmark #Latency #NetworkMonitoring #PacketLoss #Python #UnlimitedbdLabs #OpenSource #Automation #OfflineTools

<!-- /unlimitedbd-discovery-v1 -->


Offline latency and packet-loss statistics from synthetic or authorized probe samples.

## Usage (Python 3.10+)

```sh
python tool.py samples.json
python -m unittest -v
```

Example JSON input:

```json
[12.5,null,10.0,15.0,13.0]
```

Input is a JSON array of nonnegative finite round-trip times in milliseconds, with null indicating a failed probe. Percentiles use linear interpolation at rank (n-1)*p. Consecutive successful-sample variation is the mean absolute difference of adjacent successful probes; losses break adjacency. This is not the RFC interarrival jitter estimator. Empty input is invalid. Does not send packets or retain host identifiers.

## License
MIT. See LICENSE.
