# AI vs ML vs DL vs Data Science: A Real‑World Story Powered by Sensor Data and Tiger Cloud

## Introduction
If you’ve ever found yourself confused by the buzzwords “AI,” “ML,” “DL,” and “Data Science,” you’re not alone. They’re often used interchangeably, but each represents a distinct layer of the same technological stack. In this post, we’ll untangle the distinctions—using a concrete, hands‑on example from a Krish Naik video on *Real‑Time Sensor Data Analytics & AI Implementation with Tiger Cloud*. By the end, you’ll see how sensor data pipelines, time‑series databases, and hybrid search techniques map to each concept, and why the boundaries blur in practice.

## Data Science: The Broadest Lens
**Data Science** is the umbrella discipline of extracting knowledge and insights from data. It encompasses everything from problem framing and data cleaning to exploratory analysis and visualization. In the video, the journey begins with *expected‑value modeling per hour* for sensor readings, flagging deviations using a 3.5σ rule. This is classic data‑science thinking: define what “normal” looks like, compute statistics, and raise alerts when reality deviates.

Beyond the basics, data science also involves managing data at scale. The video demonstrated **columnar compression** on a TimescaleDB hypertable: chunks older than 7 days shrank from ~249 MB to ~52 MB (roughly a 70 % reduction), with zero query modification required. This compression is a data‑science‑friendly feature—it shrinks storage costs while keeping data instantly queryable for analysis.

Perhaps most telling is the use of **fork and retention policies**. The creator spun up an instant copy of the Tiger Cloud service (named “retention experiment DB”), applied a policy to drop data older than 30 days, and verified that the original service remained untouched. This sandbox experiment is a data‑science workflow: explore, manipulate, and validate without risking the production pipeline.

## Machine Learning: Learning from Data
**Machine Learning (ML)** sits one layer deeper: it’s about algorithms that automatically learn patterns from data and make predictions or decisions. In the Tiger Cloud demo, **continuous aggregates** embody an ML‑adjacent pattern. The benchmark showed that a raw hypertable query over all rows took ~1105.6 ms (plus network overhead), while the continuous aggregate—pre‑computed, incrementally refreshed—read ~60× fewer rows and finished in a fraction of the time.

Think of continuous aggregates as a lightweight “model” that summarizes historical data so downstream queries don’t have to scan everything. They’re not a neural network, but they follow the ML spirit: replace expensive full‑table scans with learned, incremental summaries. This pattern powers real‑time dashboards, trend detection, and forecasting—core ML use cases.

## Deep Learning: Neural Networks for Complex Patterns
**Deep Learning (DL)** is a subset of ML that uses neural networks with many layers to model highly complex, non‑linear patterns—especially in unstructured data like images, audio, or long sequences. While the video didn’t showcase a DL model per se, the *anomaly detection* flagging via 3.5σ deviation could be implemented with a deep autoencoder or LSTM that learns the normal temporal profile of sensor readings. 

DL shines when the relationships in the data aren’t easily captured by simple statistics. For instance, if sensor readings have multi‑day seasonal patterns, cross‑sensor dependencies, or noise that varies over time, a DL model could learn those representations end‑to‑end. The video’s sensor pipeline could be extended with a DL model to predict the next hour’s reading or detect subtle anomalies that a 3.5σ threshold would miss.

## AI: The Overarching Umbrella
**Artificial Intelligence (AI)** is the broadest term—any technique that enables machines to mimic intelligent behavior. In the video, AI manifests in several ways:

1. **Anomaly detection** (the 3.5σ flagging) is a simple AI rule.
2. **Hybrid keyword‑semantic search** on