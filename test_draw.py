"""Builds a drawing and checks the SVG. Usage: python test_draw.py"""
import os
import sys
import tempfile
import xml.dom.minidom as minidom
import draw_funcs as d

ok = True


def check(name, cond):
    global ok
    print(("PASS  " if cond else "FAIL  ") + name)
    ok = ok and cond


p = d.لوحة_رسم(400, 300, خلفية="ابيض")
p.مستطيل(20, 20, 100, 60, لون="ازرق").دائرة(200, 150, 50, لون="احمر", حد="اسود").خط(0, 0, 400, 300, لون="اخضر", سمك=3)
p.بيضاوي(300, 80, 40, 20).مضلع([(10, 200), (60, 200), (35, 150)]).كلام(200, 40, "أهلاً <&>", حجم=24)
doc = minidom.parseString(p.svg().encode("utf-8"))
check("the SVG is valid XML", doc.documentElement.tagName == "svg")
tags = [n.tagName for n in doc.documentElement.childNodes if n.nodeType == 1]
check("every shape is there", tags == ["rect", "rect", "circle", "line", "ellipse", "polygon", "text"])
check("Arabic color names become real colors", 'fill="blue"' in p.svg() and 'stroke="black"' in p.svg())
check("text is escaped", "&lt;&amp;&gt;" in p.svg() and "أهلاً" in p.svg())
path = os.path.join(tempfile.mkdtemp(), "a.svg")
check("save writes the file", p.احفظ(path) == path and os.path.getsize(path) > 200)
for bad in (lambda: p.دائرة("x", 1, 1), lambda: d.لوحة(0, 5), lambda: p.مضلع([(1, 1), (2, 2)])):
    try:
        bad()
        check("bad input refused", False)
    except (TypeError, ValueError):
        check("bad input refused", True)
sys.exit(0 if ok else 1)
