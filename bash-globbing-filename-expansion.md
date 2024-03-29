* https://www.gnu.org/software/bash/manual/html_node/Filename-Expansion.html
```
for file in *.jpg; do
convert "$file" "${file%.jpg}.png"
# Replaces '.jpg' extension with '.png'
done
```