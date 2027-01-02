"""从五章 Markdown 更新应用中的目录和示例注册。无需第三方包。"""
from pathlib import Path
import argparse
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
APP = ROOT / "src/app.vue"
DEMOS = ROOT / "src/demos"


def quote(value):
    return json.dumps(value, ensure_ascii=False)


def lessons():
    seen = set()
    groups = set()
    for source in sorted((ROOT / "docs").glob("[0-9][0-9]-*.md")):
        head, *sections = source.read_text(encoding="utf-8").split("\n## ")
        group = head.splitlines()[0].removeprefix("# ").strip()
        if not group or group in groups or not sections:
            raise ValueError(f"章节名为空、重复或缺少内容 {source.name}")
        groups.add(group)
        titles = set()
        for part in sections:
            lines = [s.strip() for s in part.splitlines() if s.strip()]
            title, tag = lines[0].split(" · ", 1)
            if title in titles or not title or not tag:
                raise ValueError(f"{source.name} 中标题重复或标签为空 {title}")
            titles.add(title)
            files = re.findall(r"\(\.\./src/demos/([a-z_0-9]+\.(?:vue|css))\)", part)
            rows = []
            for line in lines:
                if line.startswith("| ") and not line.startswith("| 写法 |"):
                    key, value = (x.strip().strip(chr(96)) for x in line.strip("|").split("|"))
                    if not key or not value:
                        raise ValueError(line)
                    rows.append(f"{key}|{value}")
            if len(files) not in (1, 2) or not files[0].endswith(".vue") or len(rows) < 3:
                raise ValueError(f"{source.name} / {title} 需要 Vue 主文件、可选的关联文件和至少三条说明")
            for filename in files:
                if not (DEMOS / filename).is_file():
                    raise ValueError(f"找不到示例文件 {filename}")
            if files[0] in seen:
                raise ValueError(f"重复登记 {files[0]}")
            seen.add(files[0])
            yield dict(group=group, title=title, tag=tag, intro=lines[1],
                       action=next(s[6:].strip() for s in lines if s.startswith("**动手**")),
                       rows="\n".join(rows), tip=next(s[2:] for s in lines if s.startswith("> ")),
                       file=files[0], extra=files[1] if len(files) > 1 else "")


def render(template):
    pages = list(lessons())
    if not pages:
        raise ValueError("没有找到文档")
    imports, items, tabs, demos = [], [], [], []
    groups = set()
    components = {"Cat"}
    for i, page in enumerate(pages):
        group = page["group"]
        if group not in groups:
            groups.add(group)
            tabs.append(f'''        <Button variant="Ghost" class="tab" :class="{{ active: group === '{group}' }}"
                @click="select({i})">{group}
        </Button>''')
        name = "".join(word.capitalize() for word in Path(page["file"]).stem.split("_"))
        if not name[0].isalpha() or name in components:
            raise ValueError(f"组件名重复或无效 {name}")
        components.add(name)
        imports.append(f"import {name} from './demos/{page['file']}'")
        demos.append(f'                  <{name} v-if="page === {i}"/>')
        members = [f"    {k}: {quote(v)}" for k, v in page.items()]
        for key, field in (("file", "code"), ("extra", "other")):
            filename = page[key]
            suffix = "CssSource" if filename.endswith(".css") else "Source"
            symbol = Path(filename).stem + suffix if filename else "''"
            if filename:
                imports.append(f"import {symbol} from './demos/{filename}?raw'")
            members.append(f"    {field}: {symbol}")
        items.append("  {\n" + ",\n".join(members) + "\n  }")
    catalog = "\n".join(dict.fromkeys(imports)) + "\n\nconst lessons = ref([\n" + ",\n".join(items)
    catalog += "\n])\nconst group = ref(" + quote(pages[0]["group"]) + ")"
    notice = "本区块由 tools/sync_guide.py 自动生成，请勿手动修改。请编辑 docs/ 下的章节。"
    catalog = f"// {notice}\n{catalog}"
    tabs.insert(0, f"        <!-- {notice} -->")
    demos.insert(0, f"                  <!-- {notice} -->")
    for marker, content in (("catalog", catalog), ("tabs", "\n".join(tabs)), ("demos", "\n".join(demos))):
        pattern = rf"(?m)(^.*guide:{marker}:begin.*\n)[\s\S]*?(^.*guide:{marker}:end.*$)"
        template, count = re.subn(pattern, lambda m: m[1] + content + "\n" + m[2], template)
        if count != 1:
            raise ValueError(f"缺少唯一的 guide:{marker} 标记")
    print(f"{len(groups)} 章，{len(pages)} 节")
    return template


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="检查是否同步，不改动文件")
    args = parser.parse_args()
    original = APP.read_text(encoding="utf-8")
    current = render(original)
    if original != current:
        if args.check:
            sys.exit("文档有变化，请运行 python tools/sync_guide.py")
        APP.write_bytes(current.encode("utf-8"))
