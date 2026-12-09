[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![make.fun · rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/inifikry/maze-blitz-makefun/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![make.fun · reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/inifikry/maze-blitz-makefun/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

# 64-Maze Blitz: Fastest Python Solver

Bidirectional BFS maze solver for the make.fun bounty
`u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142`.

## Cara kerja

- Program membaca satu-satunya file di `/input/<id>.in` dan menulis
  jawaban ke `/output/<id>.out` (stdin/stdout tidak dipakai).
- Tiap maze diubah jadi grid flat (bytes) ber-padding tembok, jadi
  tetangga tidak pernah keluar array dan tidak perlu cek batas.
- Pencarian memakai **bidirectional BFS**: dua frontier (dari `S` dan
  dari `E`) diperluas satu lapis penuh bergantian, selalu sisi yang
  frontier-nya lebih kecil dulu. Jarak disimpan dalam satu array
  integer (`d+1` dari sisi `S`, `-(d+1)` dari sisi `E`), jadi tiap
  tetangga hanya butuh satu baca array. Pertemuan pertama kedua sisi
  adalah jalur terpendek.
- Jawaban: jarak terpendek `S` ke `E` per maze, atau `-1` bila tak
  terjangkau, satu angka per baris.

## Contoh

```
$ python3 main.py   # dengan /input/ex1-brief.in terpasang
$ cat /output/ex1-brief.out
8
-1
```

Python 3.13, standard library saja, tanpa network.
