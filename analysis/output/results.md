# Revision analysis results

Price ratio kappa (vCPU-s / GB-s, AWS Fargate US-East Linux/x86): 9.104

## 1. Run-to-run variability (5 runs)

- Median CV of runtime across all 60 cells: 0.073; max 0.309 (['S-E2', np.int64(1)])
- Cells with CV > 0.10: 22 of 60
- Excluding run 1 changes cell means by median 1.3% (max 11.5%)
- Kendall tau between option rankings with/without run 1 (Q1,Q2,Q3): 0.916, 0.989, 0.958

## 2. Check against published values

Means recomputed from the 5 runs (should equal Fig. 12 / CIA sheet):

|   query | option   |   T_mean |           R_mean |   V_mean |
|--------:|:---------|---------:|-----------------:|---------:|
|       1 | H-A1     |   199.42 |      5.71961e+06 |   1764.2 |
|       1 | H-A2     |   147.95 |      2.68657e+06 |    834.8 |
|       1 | H-B1     |   186.16 |      5.53877e+06 |   1683.2 |
|       1 | H-B2     |   160.11 |      2.83753e+06 |    896.6 |
|       1 | H-C1     |    75.24 | 193036           |    115   |
|       1 | H-C2     |    61.55 | 124792           |     73.8 |
|       1 | H-D1     |    90.02 |      1.469e+06   |    418   |
|       1 | H-D2     |    74.74 | 506394           |    191.2 |
|       1 | H-E1     |    63.95 | 170953           |     97.8 |
|       1 | H-E2     |    70.27 | 184909           |    105.8 |
|       1 | S-A1     |    63.17 |      1.99546e+06 |   1311.2 |
|       1 | S-A2     |    62.93 |      1.9024e+06  |   1251.8 |
|       1 | S-B1     |    63.12 |      1.97946e+06 |   1300.8 |
|       1 | S-B2     |    64.31 |      1.95922e+06 |   1286.6 |
|       1 | S-C1     |    39.45 | 712877           |    470   |
|       1 | S-C2     |    40.09 | 872477           |    573.8 |
|       1 | S-D1     |    69.93 |      2.21001e+06 |   1452.2 |
|       1 | S-D2     |    58.55 |      1.81957e+06 |   1194.8 |
|       1 | S-E1     |    48.19 |      1.43458e+06 |    938.6 |
|       1 | S-E2     |    30.21 | 367274           |    242.2 |
|       2 | H-A1     |    64.19 |      1.20993e+06 |    607.6 |
|       2 | H-A2     |    97.42 | 832699           |    447   |
|       2 | H-B1     |    60.82 |      1.17514e+06 |    588.4 |
|       2 | H-B2     |   102.48 | 877061           |    471   |
|       2 | H-C1     |    27.22 |  66071.6         |     41   |
|       2 | H-C2     |    26.25 |  67610.6         |     41.2 |
|       2 | H-D1     |    26.94 |  68754.4         |     42.2 |
|       2 | H-D2     |    28.07 |  73253.2         |     44   |
|       2 | H-E1     |    24.87 |  58496.6         |     36.2 |
|       2 | H-E2     |    23.6  |  56758.6         |     34.6 |
|       2 | S-A1     |    74.03 |      2.39705e+06 |   1579   |
|       2 | S-A2     |    50.06 |      1.04469e+06 |    692.6 |
|       2 | S-B1     |    74.5  |      2.41714e+06 |   1589   |
|       2 | S-B2     |    51.5  |      1.08837e+06 |    716.4 |
|       2 | S-C1     |    14.42 |  56807.8         |     42.4 |
|       2 | S-C2     |    15.86 |  62130           |     46.2 |
|       2 | S-D1     |    49.33 |      1.54499e+06 |   1011.6 |
|       2 | S-D2     |    36.12 | 856305           |    562   |
|       2 | S-E1     |    29.76 | 850108           |    550   |
|       2 | S-E2     |    21.09 | 161987           |    112.4 |
|       3 | H-A1     |   107.98 |      3.57109e+06 |   1096   |
|       3 | H-A2     |    72.84 |      1.43884e+06 |    428   |
|       3 | H-B1     |   107.54 |      3.623e+06   |   1105   |
|       3 | H-B2     |    71.21 |      1.40424e+06 |    415.6 |
|       3 | H-C1     |    48.5  | 119655           |     72   |
|       3 | H-C2     |    44.89 | 112486           |     67.4 |
|       3 | H-D1     |    53.78 | 127050           |     77.4 |
|       3 | H-D2     |    48.87 | 117914           |     72.2 |
|       3 | H-E1     |    48    | 118724           |     71.2 |
|       3 | H-E2     |    48.29 | 116173           |     71   |
|       3 | S-A1     |    40.45 |      1.22257e+06 |    798.8 |
|       3 | S-A2     |    31.04 | 625967           |    409.8 |
|       3 | S-B1     |    42.61 |      1.30168e+06 |    854.6 |
|       3 | S-B2     |    29.54 | 590734           |    387.6 |
|       3 | S-C1     |    21.99 |  99274.8         |     69.6 |
|       3 | S-C2     |    16.33 |  88577.2         |     60.6 |
|       3 | S-D1     |    43.82 |      1.32796e+06 |    872.4 |
|       3 | S-D2     |    29.82 | 711160           |    452.8 |
|       3 | S-E1     |    31.99 | 904136           |    589.2 |
|       3 | S-E2     |    20.51 | 163898           |    111.8 |

## 3. Diagnosis of the reservation-rate index C_rr

- chi used in the original index = file size in GB (Hive) / allocated memory in GB (Spark).
- Spearman(C_rr, average reserved GB / chi) = 0.9818  -> the index is an average reservation rate; duration cancels.
- Spearman(C_rr, mean runtime) = 0.208
- Kendall tau of C_rr ranking when memory is expressed in GB-s instead of MB-s (Q1..Q3): 0.989, 0.958, 1.000

## 4. Engine x layout two-way ANOVA on log runtime (5 runs per cell)

Q1: engine: F(1, 80)=1111.5, p=1.1e-48, partial eta2=0.933, SS share=44.2%; layout: F(9, 80)=117.1, p=2.8e-42, partial eta2=0.929, SS share=42.0%; engine x layout: F(9, 80)=29.6, p=5.7e-22, partial eta2=0.769, SS share=10.6%; residual 3.2%
Q2: engine: F(1, 80)=31.3, p=3e-07, partial eta2=0.281, SS share=1.1%; layout: F(9, 80)=251.4, p=8.1e-55, partial eta2=0.966, SS share=81.4%; engine x layout: F(9, 80)=45.0, p=1.1e-27, partial eta2=0.835, SS share=14.6%; residual 2.9%
Q3: engine: F(1, 80)=999.6, p=5.7e-47, partial eta2=0.926, SS share=54.7%; layout: F(9, 80)=68.6, p=6.8e-34, partial eta2=0.885, SS share=33.8%; engine x layout: F(9, 80)=14.4, p=1.6e-13, partial eta2=0.618, SS share=7.1%; residual 4.4%

Same-SQL subset (A1,A2,B1,B2 only; identical query text across layouts):
Q1: engine: SS share=95.4%, p=1.3e-28; layout: SS share=1.3%, p=0.0011; engine x layout: SS share=1.3%, p=0.00087
Q2: engine: SS share=24.1%, p=2.6e-13; layout: SS share=1.1%, p=0.12; engine x layout: SS share=69.4%, p=2.6e-18
Q3: engine: SS share=84.7%, p=3.3e-29; layout: SS share=13.5%, p=1.3e-15; engine x layout: SS share=0.2%, p=0.2

## 5. Query 2 cross-engine gap (Hive - Spark), mean of 5 runs, Welch 95% CI

| config   | format   | layout               | table    |    hive |   spark |     gap |      lo |      hi |     p |   hive_mappers |   hive_hdfs_mb |   spark_tasks |           hive_R |          spark_R |
|:---------|:---------|:---------------------|:---------|--------:|--------:|--------:|--------:|--------:|------:|---------------:|---------------:|--------------:|-----------------:|-----------------:|
| A1       | TextFile | none                 | Internal |  64.188 |  74.026 |  -9.838 | -15.993 |  -3.683 | 0.01  |             14 |       3682.07  |           581 |      1.20993e+06 |      2.39705e+06 |
| A2       | Parquet  | none                 | Internal |  97.424 |  50.064 |  47.36  |  38.277 |  56.443 | 0     |              5 |       1191.33  |           429 | 832699           |      1.04469e+06 |
| B1       | TextFile | none                 | External |  60.819 |  74.498 | -13.679 | -18.441 |  -8.917 | 0     |             14 |       3682.07  |           581 |      1.17514e+06 |      2.41714e+06 |
| B2       | Parquet  | none                 | External | 102.484 |  51.498 |  50.986 |  34.053 |  67.919 | 0.001 |              5 |       1191.08  |           429 | 877061           |      1.08837e+06 |
| C1       | TextFile | partitioned          | Internal |  27.225 |  14.416 |  12.809 |   6.785 |  18.833 | 0.001 |              1 |         25.774 |           405 |  66071.6         |  56807.8         |
| C2       | Parquet  | partitioned          | Internal |  26.247 |  15.856 |  10.391 |   7.704 |  13.078 | 0     |              1 |          5.001 |           405 |  67610.6         |  62130           |
| D1       | TextFile | bucketed             | Internal |  26.942 |  49.328 | -22.386 | -24.482 | -20.291 | 0     |              1 |         45.974 |           671 |  68754.4         |      1.54499e+06 |
| D2       | Parquet  | bucketed             | Internal |  28.069 |  36.116 |  -8.047 | -12.041 |  -4.053 | 0.002 |              1 |         16.322 |           435 |  73253.2         | 856305           |
| E1       | TextFile | partitioned+bucketed | Internal |  24.871 |  29.76  |  -4.889 | -10.153 |   0.374 | 0.065 |              1 |          0.38  |           657 |  58496.6         | 850108           |
| E2       | Parquet  | partitioned+bucketed | Internal |  23.599 |  21.09  |   2.509 |  -2.698 |   7.716 | 0.292 |              1 |          0.141 |           409 |  56758.6         | 161987           |

Q1 gap Hive-Spark: A1:+136.2, A2:+85.0, B1:+123.0, B2:+95.8, C1:+35.8, C2:+21.5, D1:+20.1, D2:+16.2, E1:+15.8, E2:+40.1

Q3 gap Hive-Spark: A1:+67.5, A2:+41.8, B1:+64.9, B2:+41.7, C1:+26.5, C2:+28.6, D1:+10.0, D2:+19.1, E1:+16.0, E2:+27.8

One-factor format effect (Parquet vs TextFile, same layout group, same SQL), runtime ratio P/T:
Q1: H-A:0.74, H-B:0.86, H-C:0.82, H-D:0.83, H-E:1.10, S-A:1.00, S-B:1.02, S-C:1.02, S-D:0.84, S-E:0.63
Q2: H-A:1.52, H-B:1.69, H-C:0.96, H-D:1.04, H-E:0.95, S-A:0.68, S-B:0.69, S-C:1.10, S-D:0.73, S-E:0.71
Q3: H-A:0.67, H-B:0.66, H-C:0.93, H-D:0.91, H-E:1.01, S-A:0.77, S-B:0.69, S-C:0.74, S-D:0.68, S-E:0.64

Hive mappers / HDFS MB per query (A1,A2,C1,C2,D1,D2,E1,E2):
Q1: A1:20m/4053.8MB, A2:11m/474.0MB, B1:20m/4053.8MB, B2:11m/473.9MB, C1:3m/28.6MB, C2:2m/0.8MB, D1:9m/1501.5MB, D2:7m/34.7MB, E1:4m/25.8MB, E2:4m/2.4MB
Q2: A1:14m/3682.1MB, A2:5m/1191.3MB, B1:14m/3682.1MB, B2:5m/1191.1MB, C1:1m/25.8MB, C2:1m/5.0MB, D1:1m/46.0MB, D2:1m/16.3MB, E1:1m/0.4MB, E2:1m/0.1MB
Q3: A1:17m/3683.5MB, A2:8m/15.3MB, B1:17m/3683.5MB, B2:8m/15.2MB, C1:2m/25.8MB, C2:2m/0.2MB, D1:2m/46.0MB, D2:2m/0.3MB, E1:2m/0.4MB, E2:2m/0.0MB

## 6. Spark/Hive reserved-resource ratios (mean MB-s, vCore-s, cost)

Q1: A1: mem 0.35x, vc 0.74x, cost 0.64x; A2: mem 0.71x, vc 1.50x, cost 1.30x; B1: mem 0.36x, vc 0.77x, cost 0.66x; B2: mem 0.69x, vc 1.43x, cost 1.25x; C1: mem 3.69x, vc 4.09x, cost 4.03x; C2: mem 6.99x, vc 7.78x, cost 7.65x; D1: mem 1.50x, vc 3.47x, cost 2.93x; D2: mem 3.59x, vc 6.25x, cost 5.66x; E1: mem 8.39x, vc 9.60x, cost 9.41x; E2: mem 1.99x, vc 2.29x, cost 2.24x
Q2: A1: mem 1.98x, vc 2.60x, cost 2.49x; A2: mem 1.25x, vc 1.55x, cost 1.50x; B1: mem 2.06x, vc 2.70x, cost 2.59x; B2: mem 1.24x, vc 1.52x, cost 1.47x; C1: mem 0.86x, vc 1.03x, cost 1.01x; C2: mem 0.92x, vc 1.12x, cost 1.09x; D1: mem 22.47x, vc 23.97x, cost 23.75x; D2: mem 11.69x, vc 12.77x, cost 12.61x; E1: mem 14.53x, vc 15.19x, cost 15.10x; E2: mem 2.85x, vc 3.25x, cost 3.19x
Q3: A1: mem 0.34x, vc 0.73x, cost 0.63x; A2: mem 0.44x, vc 0.96x, cost 0.82x; B1: mem 0.36x, vc 0.77x, cost 0.67x; B2: mem 0.42x, vc 0.93x, cost 0.80x; C1: mem 0.83x, vc 0.97x, cost 0.95x; C2: mem 0.79x, vc 0.90x, cost 0.88x; D1: mem 10.45x, vc 11.27x, cost 11.15x; D2: mem 6.03x, vc 6.27x, cost 6.24x; E1: mem 7.62x, vc 8.28x, cost 8.18x; E2: mem 1.41x, vc 1.57x, cost 1.55x

## 7. Latency-Cost Index (LCI)

Q1 Pareto front (T, cost mUSD): S-E2 (30.2s, 3.166), H-C2 (61.6s, 0.980)
Q2 Pareto front (T, cost mUSD): S-C1 (14.4s, 0.545), H-E2 (23.6s, 0.457)
Q3 Pareto front (T, cost mUSD): S-C2 (16.3s, 0.788)

Per-option table (T mean, cost mUSD, LCI w=0.5, C_rr):

Q1
| option   |   T_mean |   T_sd |           R_mean |   V_mean |   E_mUSD |   avg_res_GB |   avg_res_vcores |   LCI50 |   old_CI |
|:---------|---------:|-------:|-----------------:|---------:|---------:|-------------:|-----------------:|--------:|---------:|
| H-C2     |   61.551 |  3.561 | 124792           |     73.8 |    0.98  |        1.98  |            1.199 |   1.427 |    1.623 |
| H-E1     |   63.946 |  4.366 | 170953           |     97.8 |    1.306 |        2.611 |            1.529 |   1.679 |    0.735 |
| S-E2     |   30.206 |  9.323 | 367274           |    242.2 |    3.166 |       11.874 |            8.018 |   1.797 |    9.006 |
| H-E2     |   70.272 |  4.398 | 184909           |    105.8 |    1.413 |        2.57  |            1.506 |   1.831 |    1.854 |
| H-C1     |   75.242 |  3.731 | 193036           |    115   |    1.526 |        2.505 |            1.528 |   1.969 |    0.705 |
| H-D2     |   74.743 |  3.301 | 506394           |    191.2 |    2.761 |        6.616 |            2.558 |   2.64  |    4.373 |
| S-C1     |   39.446 |  5.579 | 712877           |    470   |    6.144 |       17.649 |           11.915 |   2.861 |   22.015 |
| S-C2     |   40.094 |  4.532 | 872477           |    573.8 |    7.504 |       21.251 |           14.311 |   3.188 |   22.014 |
| H-D1     |   90.019 |  3.198 |      1.469e+06   |    418   |    6.472 |       15.936 |            4.643 |   4.436 |    4.376 |
| S-E1     |   48.194 |  2.326 |      1.43458e+06 |    938.6 |   12.284 |       29.069 |           19.475 |   4.471 |   22.014 |
| S-D2     |   58.552 |  0.831 |      1.81957e+06 |   1194.8 |   15.629 |       30.348 |           20.406 |   5.559 |   22.014 |
| S-A2     |   62.93  |  8.104 |      1.9024e+06  |   1251.8 |   16.37  |       29.522 |           19.892 |   5.898 |   22.014 |
| S-B1     |   63.118 |  1.272 |      1.97946e+06 |   1300.8 |   17.014 |       30.626 |           20.609 |   6.022 |   22.014 |
| S-B2     |   64.314 |  2.777 |      1.95922e+06 |   1286.6 |   16.829 |       29.749 |           20.005 |   6.046 |   22.014 |
| S-A1     |   63.172 |  7.155 |      1.99546e+06 |   1311.2 |   17.15  |       30.847 |           20.756 |   6.049 |   22.014 |
| S-D1     |   69.93  |  9.37  |      2.21001e+06 |   1452.2 |   18.994 |       30.862 |           20.766 |   6.697 |   22.014 |
| H-A2     |  147.952 |  7.318 |      2.68657e+06 |    834.8 |   12.627 |       17.733 |            5.642 |   7.943 |   12.191 |
| H-B2     |  160.115 |  7.268 |      2.83753e+06 |    896.6 |   13.504 |       17.306 |            5.6   |   8.545 |   11.898 |
| H-B1     |  186.159 |  6.555 |      5.53877e+06 |   1683.2 |   25.606 |       29.056 |            9.042 |  12.688 |    8.087 |
| H-A1     |  199.416 | 28.578 |      5.71961e+06 |   1764.2 |   26.735 |       28.01  |            8.847 |  13.418 |    7.796 |

Q2
| option   |   T_mean |   T_sd |           R_mean |   V_mean |   E_mUSD |   avg_res_GB |   avg_res_vcores |   LCI50 |   old_CI |
|:---------|---------:|-------:|-----------------:|---------:|---------:|-------------:|-----------------:|--------:|---------:|
| S-C1     |   14.416 |  3.258 |  56807.8         |     42.4 |    0.545 |        3.848 |            2.941 |   1.092 |    2.001 |
| S-C2     |   15.856 |  0.942 |  62130           |     46.2 |    0.594 |        3.827 |            2.914 |   1.195 |    2.001 |
| H-E2     |   23.599 |  2.783 |  56758.6         |     34.6 |    0.457 |        2.349 |            1.466 |   1.279 |    1.695 |
| H-E1     |   24.871 |  3.477 |  58496.6         |     36.2 |    0.478 |        2.297 |            1.456 |   1.342 |    0.647 |
| H-C2     |   26.247 |  2.198 |  67610.6         |     41.2 |    0.545 |        2.516 |            1.57  |   1.472 |    2.062 |
| H-C1     |   27.225 |  4.697 |  66071.6         |     41   |    0.541 |        2.37  |            1.506 |   1.494 |    0.667 |
| H-D1     |   26.942 |  1.606 |  68754.4         |     42.2 |    0.557 |        2.492 |            1.566 |   1.509 |    0.685 |
| H-D2     |   28.069 |  2.886 |  73253.2         |     44   |    0.583 |        2.549 |            1.568 |   1.575 |    1.685 |
| S-E2     |   21.09  |  4.073 | 161987           |    112.4 |    1.459 |        7.501 |            5.33  |   2.16  |    5.003 |
| S-E1     |   29.76  |  3.731 | 850108           |    550   |    7.209 |       27.896 |           18.481 |   5.704 |   22.014 |
| S-D2     |   36.116 |  2.569 | 856305           |    562   |    7.352 |       23.154 |           15.561 |   6.345 |   17.011 |
| S-A2     |   50.064 |  0.875 |      1.04469e+06 |    692.6 |    9.048 |       20.378 |           13.834 |   8.287 |   14.009 |
| S-B2     |   51.498 |  2.148 |      1.08837e+06 |    716.4 |    9.368 |       20.639 |           13.911 |   8.553 |   14.009 |
| H-B1     |   60.819 |  1.827 |      1.17514e+06 |    588.4 |    8.033 |       18.869 |            9.675 |   8.607 |    5.253 |
| H-A1     |   64.188 |  5.027 |      1.20993e+06 |    607.6 |    8.291 |       18.408 |            9.466 |   8.983 |    5.125 |
| H-A2     |   97.424 |  7.343 | 832699           |    447   |    6.03  |        8.347 |            4.588 |   9.438 |    5.739 |
| H-B2     |  102.484 | 13.722 | 877061           |    471   |    6.354 |        8.357 |            4.596 |   9.936 |    5.747 |
| S-D1     |   49.328 |  1.198 |      1.54499e+06 |   1011.6 |   13.238 |       30.587 |           20.508 |   9.95  |   22.014 |
| S-A1     |   74.026 |  1.358 |      2.39705e+06 |   1579   |   20.645 |       31.622 |           21.33  |  15.223 |   22.014 |
| S-B1     |   74.498 |  3.886 |      2.41714e+06 |   1589   |   20.782 |       31.685 |           21.329 |  15.321 |   22.014 |

Q3
| option   |   T_mean |   T_sd |           R_mean |   V_mean |   E_mUSD |   avg_res_GB |   avg_res_vcores |   LCI50 |   old_CI |
|:---------|---------:|-------:|-----------------:|---------:|---------:|-------------:|-----------------:|--------:|---------:|
| S-C2     |   16.334 |  4.557 |  88577.2         |     60.6 |    0.788 |        5.296 |            3.71  |   1     |    4.003 |
| S-C1     |   21.992 |  0.661 |  99274.8         |     69.6 |    0.902 |        4.408 |            3.165 |   1.241 |    3.002 |
| S-E2     |   20.51  |  4.847 | 163898           |    111.8 |    1.455 |        7.804 |            5.451 |   1.522 |    5.003 |
| H-C2     |   44.886 |  4.964 | 112486           |     67.4 |    0.894 |        2.447 |            1.502 |   1.765 |    2.006 |
| H-E1     |   48.004 |  3.869 | 118724           |     71.2 |    0.944 |        2.415 |            1.483 |   1.876 |    0.68  |
| H-E2     |   48.294 |  5.159 | 116173           |     71   |    0.938 |        2.349 |            1.47  |   1.876 |    1.695 |
| H-C1     |   48.497 |  4.296 | 119655           |     72   |    0.954 |        2.409 |            1.485 |   1.896 |    0.678 |
| H-D2     |   48.872 |  5.817 | 117914           |     72.2 |    0.954 |        2.356 |            1.477 |   1.903 |    1.558 |
| H-D1     |   53.775 | 11.498 | 127050           |     77.4 |    1.024 |        2.307 |            1.439 |   2.068 |    0.634 |
| S-B2     |   29.544 |  3.526 | 590734           |    387.6 |    5.071 |       19.526 |           13.119 |   3.411 |   14.009 |
| S-A2     |   31.042 |  1.962 | 625967           |    409.8 |    5.363 |       19.693 |           13.201 |   3.596 |   14.009 |
| S-D2     |   29.818 |  1.87  | 711160           |    452.8 |    5.949 |       23.291 |           15.185 |   3.712 |   17.011 |
| S-E1     |   31.992 |  3.111 | 904136           |    589.2 |    7.715 |       27.599 |           18.417 |   4.379 |   22.014 |
| S-A1     |   40.446 |  1.827 |      1.22257e+06 |    798.8 |   10.456 |       29.519 |           19.75  |   5.731 |   22.014 |
| H-B2     |   71.212 |  7.115 |      1.40424e+06 |    415.6 |    6.367 |       19.257 |            5.836 |   5.934 |   13.238 |
| S-B1     |   42.608 |  1.122 |      1.30168e+06 |    854.6 |   11.179 |       29.834 |           20.057 |   6.082 |   22.014 |
| H-A2     |   72.837 |  5.868 |      1.43884e+06 |    428   |    6.548 |       19.291 |            5.876 |   6.086 |   13.262 |
| S-D1     |   43.824 |  0.791 |      1.32796e+06 |    872.4 |   11.411 |       29.592 |           19.907 |   6.232 |   22.014 |
| H-A1     |  107.976 |  4.548 |      3.57109e+06 |   1096   |   16.63  |       32.298 |           10.15  |  11.81  |    8.99  |
| H-B1     |  107.545 |  5.036 |      3.623e+06   |   1105   |   16.794 |       32.899 |           10.275 |  11.844 |    9.157 |

Weight sweep (w = weight on latency): selected option and switch points
Q1: w in [0.00,0.62] -> H-C2; w in [0.63,1.00] -> S-E2
Q2: w in [0.00,0.26] -> H-E2; w in [0.27,1.00] -> S-C1
Q3: w in [0.00,1.00] -> S-C2

## 8. Sensitivity of LCI rankings (Kendall tau vs baseline kappa=9.10, lambda=0)

- min Kendall tau over all (q, w, kappa, lambda): 0.411; median 0.821
- min tau with lambda=0 (kappa varied only): 0.926
- Q1 w=0.25: top choices across kappa x lambda grid: {'H-C2': np.int64(18)}; min tau 0.695
- Q1 w=0.5: top choices across kappa x lambda grid: {'H-C2': np.int64(18)}; min tau 0.632
- Q1 w=0.75: top choices across kappa x lambda grid: {'S-E2': np.int64(12), 'H-C2': np.int64(6)}; min tau 0.421
- Q2 w=0.25: top choices across kappa x lambda grid: {'S-C1': np.int64(15), 'H-E2': np.int64(3)}; min tau 0.653
- Q2 w=0.5: top choices across kappa x lambda grid: {'S-C1': np.int64(18)}; min tau 0.726
- Q2 w=0.75: top choices across kappa x lambda grid: {'S-C1': np.int64(18)}; min tau 0.705
- Q3 w=0.25: top choices across kappa x lambda grid: {'S-C2': np.int64(18)}; min tau 0.779
- Q3 w=0.5: top choices across kappa x lambda grid: {'S-C2': np.int64(18)}; min tau 0.600
- Q3 w=0.75: top choices across kappa x lambda grid: {'S-C2': np.int64(18)}; min tau 0.411
- Top choice is Pareto-optimal (base T,E) in 100% of grid cells (lambda>0 can move the choice off the T-E front by design).
- with lambda=0: 100%

## 9. Bootstrap over runs (2000 resamples of the 5 runs per cell), w=0.5

Q1: H-C2: 90.2%, S-E2: 9.7%, H-E1: 0.2%
Q2: S-C1: 82.6%, S-C2: 15.0%, H-E2: 2.4%
Q3: S-C2: 94.0%, S-C1: 6.0%

## 10. Leave-one-query-out transfer test

Select on two queries (geometric mean of the rule's score), evaluate on held-out query.
Regret = held-out value of the selected option / best held-out value (1.00 = optimal).

| space                     | held_out   | rule                        | pick   |   regret_T |   regret_E |   regret_LCI50 | on_front   |
|:--------------------------|:-----------|:----------------------------|:-------|-----------:|-----------:|---------------:|:-----------|
| all 20 options            | Q1         | LCI w=0.25                  | S-C2   |      1.327 |      7.655 |          2.233 | False      |
| all 20 options            | Q1         | LCI w=0.50                  | S-C2   |      1.327 |      7.655 |          2.233 | False      |
| all 20 options            | Q1         | LCI w=0.75                  | S-C2   |      1.327 |      7.655 |          2.233 | False      |
| all 20 options            | Q1         | latency only (w=1)          | S-C2   |      1.327 |      7.655 |          2.233 | False      |
| all 20 options            | Q1         | cost only (w=0)             | H-E2   |      2.326 |      1.441 |          1.283 | False      |
| all 20 options            | Q1         | reservation-rate C_rr (min) | H-D1   |      2.98  |      6.602 |          3.107 | False      |
| all 20 options            | Q1         | Spark + fastest layout      | S-C2   |      1.327 |      7.655 |          2.233 | False      |
| all 20 options            | Q2         | LCI w=0.25                  | H-C2   |      1.821 |      1.191 |          1.349 | False      |
| all 20 options            | Q2         | LCI w=0.50                  | H-C2   |      1.821 |      1.191 |          1.349 | False      |
| all 20 options            | Q2         | LCI w=0.75                  | S-E2   |      1.463 |      3.19  |          1.979 | False      |
| all 20 options            | Q2         | latency only (w=1)          | S-E2   |      1.463 |      3.19  |          1.979 | False      |
| all 20 options            | Q2         | cost only (w=0)             | H-C2   |      1.821 |      1.191 |          1.349 | False      |
| all 20 options            | Q2         | reservation-rate C_rr (min) | H-C1   |      1.889 |      1.182 |          1.368 | False      |
| all 20 options            | Q2         | Spark + fastest layout      | S-E2   |      1.463 |      3.19  |          1.979 | False      |
| all 20 options            | Q3         | LCI w=0.25                  | H-C2   |      2.748 |      1.134 |          1.765 | False      |
| all 20 options            | Q3         | LCI w=0.50                  | H-C2   |      2.748 |      1.134 |          1.765 | False      |
| all 20 options            | Q3         | LCI w=0.75                  | S-C1   |      1.346 |      1.145 |          1.241 | False      |
| all 20 options            | Q3         | latency only (w=1)          | S-C1   |      1.346 |      1.145 |          1.241 | False      |
| all 20 options            | Q3         | cost only (w=0)             | H-C2   |      2.748 |      1.134 |          1.765 | False      |
| all 20 options            | Q3         | reservation-rate C_rr (min) | H-C1   |      2.969 |      1.21  |          1.896 | False      |
| all 20 options            | Q3         | Spark + fastest layout      | S-C1   |      1.346 |      1.145 |          1.241 | False      |
| same-SQL (A/B, 8 options) | Q1         | LCI w=0.25                  | S-B2   |      1.022 |      1.333 |          1.025 | False      |
| same-SQL (A/B, 8 options) | Q1         | LCI w=0.50                  | S-B2   |      1.022 |      1.333 |          1.025 | False      |
| same-SQL (A/B, 8 options) | Q1         | LCI w=0.75                  | S-B2   |      1.022 |      1.333 |          1.025 | False      |
| same-SQL (A/B, 8 options) | Q1         | latency only (w=1)          | S-B2   |      1.022 |      1.333 |          1.025 | False      |
| same-SQL (A/B, 8 options) | Q1         | cost only (w=0)             | H-A2   |      2.351 |      1     |          1.347 | True       |
| same-SQL (A/B, 8 options) | Q1         | reservation-rate C_rr (min) | H-A1   |      3.169 |      2.117 |          2.275 | False      |
| same-SQL (A/B, 8 options) | Q1         | Spark + fastest layout      | S-B2   |      1.022 |      1.333 |          1.025 | False      |
| same-SQL (A/B, 8 options) | Q2         | LCI w=0.25                  | S-B2   |      1.029 |      1.553 |          1.032 | False      |
| same-SQL (A/B, 8 options) | Q2         | LCI w=0.50                  | S-B2   |      1.029 |      1.553 |          1.032 | False      |
| same-SQL (A/B, 8 options) | Q2         | LCI w=0.75                  | S-B2   |      1.029 |      1.553 |          1.032 | False      |
| same-SQL (A/B, 8 options) | Q2         | latency only (w=1)          | S-B2   |      1.029 |      1.553 |          1.032 | False      |
| same-SQL (A/B, 8 options) | Q2         | cost only (w=0)             | H-A2   |      1.946 |      1     |          1.139 | True       |
| same-SQL (A/B, 8 options) | Q2         | reservation-rate C_rr (min) | H-A1   |      1.282 |      1.375 |          1.084 | False      |
| same-SQL (A/B, 8 options) | Q2         | Spark + fastest layout      | S-B2   |      1.029 |      1.553 |          1.032 | False      |
| same-SQL (A/B, 8 options) | Q3         | LCI w=0.25                  | H-A2   |      2.465 |      1.291 |          1.784 | False      |
| same-SQL (A/B, 8 options) | Q3         | LCI w=0.50                  | S-A2   |      1.051 |      1.058 |          1.054 | False      |
| same-SQL (A/B, 8 options) | Q3         | LCI w=0.75                  | S-A2   |      1.051 |      1.058 |          1.054 | False      |
| same-SQL (A/B, 8 options) | Q3         | latency only (w=1)          | S-A2   |      1.051 |      1.058 |          1.054 | False      |
| same-SQL (A/B, 8 options) | Q3         | cost only (w=0)             | H-A2   |      2.465 |      1.291 |          1.784 | False      |
| same-SQL (A/B, 8 options) | Q3         | reservation-rate C_rr (min) | H-A1   |      3.655 |      3.28  |          3.462 | False      |
| same-SQL (A/B, 8 options) | Q3         | Spark + fastest layout      | S-A2   |      1.051 |      1.058 |          1.054 | False      |

Summary:
| space                     | rule                        |   mean_regret_T |   mean_regret_E |   max_regret_T |   max_regret_E |   mean_regret_LCI50 |   on_front |
|:--------------------------|:----------------------------|----------------:|----------------:|---------------:|---------------:|--------------------:|-----------:|
| all 20 options            | LCI w=0.25                  |           1.965 |           3.326 |          2.748 |          7.655 |               1.782 |      0     |
| all 20 options            | LCI w=0.50                  |           1.965 |           3.326 |          2.748 |          7.655 |               1.782 |      0     |
| all 20 options            | LCI w=0.75                  |           1.379 |           3.996 |          1.463 |          7.655 |               1.818 |      0     |
| all 20 options            | Spark + fastest layout      |           1.379 |           3.996 |          1.463 |          7.655 |               1.818 |      0     |
| all 20 options            | cost only (w=0)             |           2.298 |           1.255 |          2.748 |          1.441 |               1.465 |      0     |
| all 20 options            | latency only (w=1)          |           1.379 |           3.996 |          1.463 |          7.655 |               1.818 |      0     |
| all 20 options            | reservation-rate C_rr (min) |           2.613 |           2.998 |          2.98  |          6.602 |               2.124 |      0     |
| same-SQL (A/B, 8 options) | LCI w=0.25                  |           1.505 |           1.393 |          2.465 |          1.553 |               1.28  |      0     |
| same-SQL (A/B, 8 options) | LCI w=0.50                  |           1.034 |           1.315 |          1.051 |          1.553 |               1.037 |      0     |
| same-SQL (A/B, 8 options) | LCI w=0.75                  |           1.034 |           1.315 |          1.051 |          1.553 |               1.037 |      0     |
| same-SQL (A/B, 8 options) | Spark + fastest layout      |           1.034 |           1.315 |          1.051 |          1.553 |               1.037 |      0     |
| same-SQL (A/B, 8 options) | cost only (w=0)             |           2.254 |           1.097 |          2.465 |          1.291 |               1.423 |      0.667 |
| same-SQL (A/B, 8 options) | latency only (w=1)          |           1.034 |           1.315 |          1.051 |          1.553 |               1.037 |      0     |
| same-SQL (A/B, 8 options) | reservation-rate C_rr (min) |           2.702 |           2.257 |          3.655 |          3.28  |               2.274 |      0     |