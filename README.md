# Shortest Path Blitz

Answers every query with one binary-heap Dijkstra run per distinct source (queries grouped by source, repeated pairs cached, each run stopping once all of that source's targets are settled), reusing a single stamp-tagged distance array across sources so a run only pays for the nodes it reaches.
