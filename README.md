# latency-sample-summary

Created and owned by Shoukhin.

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
