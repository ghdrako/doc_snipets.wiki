---
tags:
  - cloud
  - gcp
---

# Gcs bigquery permissions roles

Role sa predefiniowan e ja zazwyczaj daje coś takiego:
``` 
role = "roles/bigquery.dataOwner"      members = [ "group:gcp.lab-daml.editor@test.pl",
```

jest tez taka np: `"roles/bigquery.dataViewer"`
ale wtedy nie możesz zmieniać danych

tutaj pełna lista i info co pozwala dana rola https://cloud.google.com/bigquery/docs/access-control?utm_source