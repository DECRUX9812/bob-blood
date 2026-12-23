# bob-blood benchmarks (same 32-part set as Bob)

Engine | source | binary
--- | --- | ---
Bob | Rattle | reference/bob-src/dist/bob-linux-x86_64 (1,163,344 B)
bob-blood | Blood | ./bob (built by `blood build`)

- Tasks: **32**; port reports identical parts (faces, watertight, genus, volume ±0.5%): **32/32**
- Whole-process wall time, median of 5: Bob 3.21 ms geomean, bob-blood 5.39 ms geomean → bob-blood is **1.68x** the time of Bob (geomean)

| Task | Bob ms | bob-blood ms | ratio | match | watertight | faces | volume |
|---|---:|---:|---:|---|---|---|---:|
| arched_bridge | 1.91 | 3.019 | 1.58 | yes | ok | 109 | 5.373 |
| beveled_enclosure | 1.72 | 2.198 | 1.28 | yes | ok | 42 | 1.497 |
| bolt | 1.857 | 3.231 | 1.74 | yes | ok | 129 | 0.4827 |
| chess_pawn | 8.111 | 14.699 | 1.81 | yes | ok | 2563 | 0.9751 |
| cone_funnel | 7.716 | 10.574 | 1.37 | yes | ok | 583 | 0.7161 |
| crossed_cyls | 2.181 | 3.073 | 1.41 | yes | ok | 96 | 0.6638 |
| cup_holder | 4.288 | 7.011 | 1.64 | yes | ok | 522 | 0.2055 |
| dice | 8.327 | 14.729 | 1.77 | yes | ok | 2446 | 0.9598 |
| flange_plate | 6.246 | 9.824 | 1.57 | yes | ok | 577 | 2.575 |
| gear_blank | 7.349 | 9.895 | 1.35 | yes | ok | 377 | 1.436 |
| hex_nut | 2.084 | 3.667 | 1.76 | yes | ok | 210 | 1.393 |
| hollow_cube | 1.711 | 2.819 | 1.65 | yes | ok | 48 | 0.832 |
| keycap | 2.337 | 4.368 | 1.87 | yes | ok | 157 | 0.4578 |
| knob | 6.075 | 8.304 | 1.37 | yes | ok | 540 | 0.9992 |
| l_bracket | 2.936 | 5.135 | 1.75 | yes | ok | 407 | 1.283 |
| lens_cap | 4.562 | 8.706 | 1.91 | yes | ok | 551 | 0.5585 |
| mirrored_bracket | 2.795 | 4.361 | 1.56 | yes | ok | 250 | 0.214 |
| pedestal_bowl | 1.511 | 2.97 | 1.97 | yes | ok | 513 | 0.582 |
| pegboard | 7.328 | 11.485 | 1.57 | yes | ok | 661 | 1.145 |
| pipe_elbow | 7.267 | 10.929 | 1.50 | yes | ok | 1638 | 3.097 |
| pipe_tee | 11.678 | 18.044 | 1.55 | yes | ok | 1431 | 3.13 |
| shelled_box | 1.006 | 1.785 | 1.77 | yes | ok | 14 | 0.3963 |
| slotted_block | 2.335 | 4.183 | 1.79 | yes | ok | 282 | 5.308 |
| spool | 4.032 | 7.149 | 1.77 | yes | ok | 437 | 1 |
| step_block | 1.346 | 2.279 | 1.69 | yes | ok | 34 | 1.8 |
| stepped_shaft | 1.901 | 3.94 | 2.07 | yes | ok | 641 | 3.596 |
| subdiv_blob | 1.364 | 2.228 | 1.63 | yes | ok | 224 | 0.5684 |
| subdiv_mug | 4.53 | 9.152 | 2.02 | yes | ok | 1000 | 0.6895 |
| table_frame | 1.335 | 2.769 | 2.07 | yes | ok | 53 | 0.4539 |
| torus_link | 4.91 | 9.546 | 1.94 | yes | ok | 2048 | 1.529 |
| vent_panel | 2.038 | 3.859 | 1.89 | yes | ok | 116 | 0.36 |
| washer | 3.359 | 5.217 | 1.55 | yes | ok | 256 | 0.1807 |

Published Bob-vs-Blender-vs-Sculta figures for the same tasks are in `reference/bob-src/bench/results/BLENDER.md`.

