partial function
```
from functools import partial run_stats_model_a = partial(run_stats_model, model="model_a", output_path="project_a/stats/") run_stats_model_a("dataset_a") # output: 123
```