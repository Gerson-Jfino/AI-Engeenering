from pathlib import Path


folder = Path('documents')


expected_files = [
    'policy.txt',
    'handbook.txt',
    'report.txt'
]

for file_name in expected_files:
    file = folder / file_name
    if file.exists():
        content = file.read_text(encoding="utf-8")
        if content.strip():
            print('file ', file_name, ' has content')
        else:
            print('file ', file_name, ' is empty')
    else:
        print('file ', file_name, ' doesnt exists')
