# GDELT-Hive-Spark

Queries, per-run measurements and analysis scripts for the paper

> **Benchmarking Query Processing in Hive and Spark: Engine–Layout Interactions and Latency–Cost Trade-offs on Spatio-Temporal Big Data**
> Azizi Ariffin, Muhammad Aiman Akmal Pardan, Azlan Ismail — Universiti Teknologi MARA (UiTM)

The study runs three analytical queries on Apache Hive and Apache Spark SQL over ten table layouts of the GDELT 1.0 Event Database (9,393,641 events added between 1 December 2025 and 28 February 2026), five times each (300 runs). Every number, table and figure in the paper can be regenerated from the files in this repository.

## Repository layout

```text
Query/
  Hive_Query/    HiveQL scripts, one per query and layout
  Spark_Query/   PySpark (Spark SQL) scripts, one per query and layout
    Join_GroupBy/      Q1: actor self-join, Goldstein classification, polarity ratio
    Global_Summary/    Q2: full-row character/word/number counts (wide projection)
    Regional_Filter/   Q3: per-actor daily volatility (narrow aggregation)
data/measurements/   per-run measurements exported from the benchmark logs (CSV)
analysis/            scripts that compute all results and figures of the paper
  output/            results.md, summary tables and figures produced by the scripts
Figures/             overview figures of the three query types
```

File names follow `<query><GDELT><layout>`, e.g. `1QGDELTA1.sql` is Q1 on layout A1. `<Table_Name>` stands for the table of that layout and `<credential>` for the Hive database name; replace both before running.

## Dataset

The data (90 daily files, about 585 MB zipped) are archived on Zenodo: **https://doi.org/10.5281/zenodo.20107567**

1. Download the ZIP file from Zenodo.
2. Create a folder named `data/raw` in this repository.
3. Unzip the files into it and load them into Hive tables for each layout below.

## Table layouts

| ID | Table type | Format   | Partitioned (`DATEADDED`) | Bucketed (`Actor1Code`, 128) |
|----|------------|----------|:---:|:---:|
| A1 | Internal   | TextFile |     |     |
| A2 | Internal   | Parquet  |     |     |
| B1 | External   | TextFile |     |     |
| B2 | External   | Parquet  |     |     |
| C1 | Internal   | TextFile | ✓ |     |
| C2 | Internal   | Parquet  | ✓ |     |
| D1 | Internal   | TextFile |     | ✓ |
| D2 | Internal   | Parquet  |     | ✓ |
| E1 | Internal   | TextFile | ✓ | ✓ |
| E2 | Internal   | Parquet  | ✓ | ✓ |

### Access-path variants

Layouts A and B are queried with the base form of each query. Layouts C, D and E add the predicate the layout is designed to serve, so cross-group comparisons include a reduction in the data processed (see the paper, Table 5):

| Group | Hive | Spark |
|-------|------|-------|
| A, B  | none | none |
| C     | `DATEADDED = 20260215` | same |
| D     | Q1, Q2: `TABLESAMPLE(BUCKET 64 OUT OF 128 ON Actor1Code)`; Q3: `pmod(hash(Actor1Code),128) < 64` | `pmod(hash(Actor1Code),128) < 64` |
| E     | C and D combined | C and D combined |

## Measurements (`data/measurements`)

| File | Content |
|------|---------|
| `layouts.csv` | table type, format, partitioning/bucketing and size (MB) of each layout |
| `runtimes.csv` | end-to-end runtime (s) of every run: query × engine × layout × run 1–5 |
| `reserved_resources.csv` | YARN reserved memory (MB-seconds) and CPU (vCore-seconds) per stage and run |
| `hive_counters.csv` | Hive stages, mappers, reducers and HDFS bytes read per query and layout |
| `spark_stage_metrics.csv` | Spark per-stage maxima of scheduler delay, task deserialization, GC, result serialization and shuffle-read blocked time (ms), and shuffle read (MB) |
| `spark_job_counters.csv` | Spark executors, jobs, stages, tasks and peak allocated memory (MB) |
| `reservation_rate_index_inputs.csv` | footprint (GB) used by the reservation-rate index discussed in the paper |
| `q1_output.csv`, `q2_output.csv`, `q3_output.csv` | query results on the full dataset |

## Reproducing the analysis

```bash
cd analysis
pip install -r requirements.txt
python analysis.py   # writes output/results.md and summary CSVs
python figures.py    # writes the figures to output/
```

`analysis.py` computes run-to-run variability, the engine × layout two-way ANOVA, the Query 2 decomposition, reserved-resource cost (AWS Fargate on-demand prices), the Latency–Cost Index with Pareto fronts and switch weights, the price/complexity sensitivity analysis, bootstrap stability and the leave-one-query-out transfer test.

## Changes since the original upload

- Hive Q1 base form (A1, A2, B1, B2): added the join condition `a.GLOBALEVENTID = b.GLOBALEVENTID`, which was missing from the uploaded files.
- Hive Q2 layout E (E1, E2): `TABLESAMPLE` moved after the table name; the uploaded `WHERE … AND TABLESAMPLE` form is not valid HiveQL.
- Spark Q3 B1: hard-coded table name replaced by the `<Table_Name>` placeholder.
- Added the per-run measurements, the analysis scripts and this README.

The query scripts were originally written and uploaded by Muhammad Aiman Akmal Pardan.

## Licence

The queries, scripts and measurements in this repository are released under the MIT License (see `LICENSE`). The GDELT data on Zenodo carry their own licence (CC BY 4.0).
