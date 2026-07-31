with open(r'D:\github项目\ai视频\VideoAgent-Studio-release\config.toml.example', 'r', encoding='utf-8') as f:
    lines = f.readlines()
for i in range(33, 40):
    if i < len(lines):
        print(f'{i+1}: {lines[i]}', end='')
