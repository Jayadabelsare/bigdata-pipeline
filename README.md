# Mini Big-Data Pipeline with PySpark

- Simulates micro-batch event data
- Processes events with PySpark
- Outputs aggregated stats

(This is a simplified version: no Docker or Airflow required, but you can add them later.)

## Quick start

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt

python data_generator/stream_gen.py
python spark/process.py
```
