[![make.fun · u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd) [![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/syarifuddin14okt-svg/make-fun-vertex-cover-01/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/leaderboard) [![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/syarifuddin14okt-svg/make-fun-vertex-cover-01/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
# Minimum Vertex Cover: Fast Exact Graph Kernel

Exact minimum vertex cover size for a batch of undirected graphs
(T up to 64, N up to 40), in pure Python 3 standard library.

## Algorithm

A minimum vertex cover has size `N - alpha(G)`, where `alpha(G)` is the
maximum independent set size, and a maximum independent set of `G` is a
maximum clique of the complement graph. The complement clique is solved
with a Tomita-style MCS branch and bound:

- adjacency as Python integer bitmasks, so intersection and candidate
  removal are single big-int operations;
- vertices reordered by complement degree (highest first) for tighter
  colouring bounds;
- greedy colouring of the candidate set (bitmask colour classes) gives a
  per-vertex upper bound used to prune the search;
- a greedy clique seeds the lower bound.

This handles dense and sparse graphs alike: dense inputs have a sparse
complement (tiny cliques), sparse inputs a dense complement where the
colouring bound is strong. Duplicate edges are absorbed by the bitmask.

## Run/test

The program reads the only file in `$MAKEFUN_INPUT_DIR` (default `/input`,
`<id>.in`) and writes one answer per graph to `$MAKEFUN_OUTPUT_DIR`
(default `/output`, `<id>.out`):

```sh
MAKEFUN_INPUT_DIR=in MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Sample batch (5-cycle, K4, path of 4) answers `3`, `3`, `2`. Verified
against brute force on random graphs up to 16 vertices and against the
kit's public examples including the practice test.

## License

MIT — see [LICENSE](LICENSE).
