```
# List all available CLI options
k9s help
# Get info about K9s runtime (logs, configs, etc..)
k9s info
# Run K9s in a given namespace.
k9s -n mycoolns
# Run K9s and launch in pod view via the pod command.
k9s -c pod
# Start K9s in a non default KubeConfig context
k9s --context coolCtx
# Start K9s in readonly mode - with all modification commands disabled
k9s --readonly
```

Command | Action | Comments
---        | --- | ---
?          |  Show active keyboard mnemonics and help
:q, ctrl-c | Exit
:po⏎       | View a Kubernetes resource using singular/plural or short-name
shift-f    | port forward
:pf ctrl-d | remove port forward
ctrl-d     | remove resource
esc        | Bails out of view/command/filter mode
/filter⏎   | Filter out a resource view given a filter | Regex2 supported ie fred|blee to filter resources named fred or blee
/! filter⏎ | Inverse regex filer
/-l label-selector⏎ | Filter resource view by labels
