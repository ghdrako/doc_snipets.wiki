* https://www.gnu.org/software/bash/manual/html_node/Filename-Expansion.html
```
for file in *.jpg; do
convert "$file" "${file%.jpg}.png"
# Replaces '.jpg' extension with '.png'
done
```

#### Negation with !
```
rm !(*.zip) # Delete everything EXCEPT .zip files
find . -type f ! -name ".*" # # Find non-hidden files (those NOT starting with '.')
```

#### Use { } for generating several filenames.
```
mkdir project_{a,b,c} # Creates directories project_a, project_b, project_c
touch report_{01..05}.txt # Creates report_01.txt through report_05.txt
```