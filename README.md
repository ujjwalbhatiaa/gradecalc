# gradecalc

Small Python CLI that computes a weighted course grade from a CSV gradebook and tells you what you need on the final to hit a target.

```
python gradecalc.py grades.csv --final-weight 50 --target 80
```

CSV columns: `item,weight,score,max`. Run tests with `pytest`.
