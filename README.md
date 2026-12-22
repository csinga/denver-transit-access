# How many jobs are reachable in half an hour?

[Portfolio study](https://csinga.github.io/projects/denver/) · [Figure 1](https://csinga.github.io/media/denver-1.png)

I use a small Denver-inspired network to compare walking with a walk-and-transit trip. Staying on a bus and changing lines have different time costs. The search retains the active line at each stop so those costs are counted consistently.

At 30 minutes, the example reaches 150 jobs on foot and 1,300 with transit. The disconnected destination remains unreachable in both scenarios.

## Run the example

The example uses only the Python 3.11+ standard library. Run these commands from the repository root.

```sh
python transit.py
python transit.py example.json -o report.json
python -m unittest -v
```

[Sample input](example.json) · [Example output](result.json) · [Implementation](transit.py) · [Tests](test_transit.py)

## How it works

Edges are directed and specify from, to, minutes and mode. A boarding or transfer incurs half of the supplied headway. Walking clears the active route. Dijkstra's algorithm finds the minimum expected time for each destination across all arrival modes. Each reachable job site is counted once, including exactly at the cutoff.

## Interpretation and limits

The graph is simulated and does not represent present routes, employment counts or schedules. Expected waiting time assumes a random arrival and regular service. For a real study replace the sample with observed pedestrian links, service data and job counts.

Author · Cedric Singa
