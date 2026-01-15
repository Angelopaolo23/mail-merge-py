# Mail Merge

Automatically generate personalized letters from a template.

## How it Works

- Reads names from a text file
- Uses a letter template with placeholder
- Generates individual letters for each name

## Run

```bash
python3 main.py
```

## Structure

```
├── main.py
├── Input/
│   ├── Letters/
│   │   └── starting_letter.txt    # Template with [name] placeholder
│   └── Names/
│       └── invited_names.txt      # List of names
└── Output/
    └── ReadyToSend/               # Generated letters
```
