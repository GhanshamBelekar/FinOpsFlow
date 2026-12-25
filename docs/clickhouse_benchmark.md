# ClickHouse Performance Benchmark

# Objective

The objective of this test is to check the performance of ClickHouse while performing monthly cloud cost aggregation over 10 million records.

## Database Setup

- Database: ClickHouse
- Database Name: finopsflow
- Table: cloud_cost
- Benchmark Table: cloud_costs_benchmark
- Storage Engine: MergeTree
- Data Format: Parquet

## Benchmark Details

- Total Records: 10,000,000
- Query: Monthly SUM of EffectiveCost
- Grouping: Billing Month

## Performance Results

 

 Run 1 :0.048 sec
 Run 2 :0.043 sec
 Run 3 :0.040 sec