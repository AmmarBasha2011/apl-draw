"""
APL - draw: رسم بسيط بالعربي. بيطلع ملف SVG بيتفتح في أي متصفح وأي برنامج صور.

    ل = لوحة_رسم(400, 300, خلفية="ابيض")
    ل.مستطيل(20, 20, 100, 60, لون="ازرق")
    ل.دائرة(200, 150, 50, لون="احمر", حد="اسود")
    ل.خط(0, 0, 400, 300, لون="اخضر", سمك=3)
    ل.كلام(200, 40, "أهلاً", حجم=24)
    ل.احفظ("رسمتي.svg")

الإحداثيات بالبكسل، والنقطة (0, 0) في الركن العلوي الأيسر.
اللون: اسم عربي (احمر، ازرق...) أو اسم إنجليزي (red) أو كود (#ff8800).
"""
import html as _html
import os as _os
import webbrowser as _web

_COLORS = {
    "احمر": "red", "أحمر": "red", "ازرق": "blue", "أزرق": "blue", "اخضر": "green", "أخضر": "green",
    "اصفر": "gold", "أصفر": "gold", "برتقالي": "orange", "بنفسجي": "purple", "وردي": "pink",
    "اسود": "black", "أسود": "black", "ابيض": "white", "أبيض": "white", "رمادي": "gray",
    "بني": "saddlebrown", "سماوي": "deepskyblue", "ذهبي": "gold", "شفاف": "none", "بدون": "none",
}


def _color(value):
    value = str(value).strip()
    return _COLORS.get(value, value)


def _num(value, name):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError("%s لازم يكون رقم" % name)
    return value


class لوحة:
    """لوحة رسم. استدعي الأشكال بالترتيب والأحدث فوق."""

    def __init__(self, عرض=400, ارتفاع=300, خلفية="ابيض"):
        _num(عرض, "العرض")
        _num(ارتفاع, "الارتفاع")
        if عرض <= 0 or ارتفاع <= 0:
            raise ValueError("العرض والارتفاع لازم يكونوا أكبر من صفر")
        self.عرض, self.ارتفاع = عرض, ارتفاع
        self._items = ['<rect width="100%%" height="100%%" fill="%s"/>' % _html.escape(_color(خلفية))]

    def _style(self, لون, حد, سمك):
        return 'fill="%s" stroke="%s" stroke-width="%s"' % (
            _html.escape(_color(لون)), _html.escape(_color(حد)), _num(سمك, "السمك"))

    def مستطيل(self, س, ص, عرض, ارتفاع, لون="ازرق", حد="بدون", سمك=1):
        self._items.append('<rect x="%s" y="%s" width="%s" height="%s" %s/>' % (
            _num(س, "س"), _num(ص, "ص"), _num(عرض, "العرض"), _num(ارتفاع, "الارتفاع"), self._style(لون, حد, سمك)))
        return self

    def دائرة(self, س, ص, نق, لون="احمر", حد="بدون", سمك=1):
        self._items.append('<circle cx="%s" cy="%s" r="%s" %s/>' % (
            _num(س, "س"), _num(ص, "ص"), _num(نق, "نصف القطر"), self._style(لون, حد, سمك)))
        return self

    def بيضاوي(self, س, ص, نقس, نقص, لون="اخضر", حد="بدون", سمك=1):
        self._items.append('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" %s/>' % (
            _num(س, "س"), _num(ص, "ص"), _num(نقس, "نق س"), _num(نقص, "نق ص"), self._style(لون, حد, سمك)))
        return self

    def خط(self, س1, ص1, س2, ص2, لون="اسود", سمك=2):
        self._items.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="%s"/>' % (
            _num(س1, "س1"), _num(ص1, "ص1"), _num(س2, "س2"), _num(ص2, "ص2"),
            _html.escape(_color(لون)), _num(سمك, "السمك")))
        return self

    def مضلع(self, نقاط, لون="برتقالي", حد="بدون", سمك=1):
        """نقاط: قائمة أزواج [(س, ص), ...]."""
        if len(نقاط) < 3:
            raise ValueError("المضلع محتاج 3 نقاط على الأقل")
        pts = " ".join("%s,%s" % (_num(a, "س"), _num(b, "ص")) for a, b in نقاط)
        self._items.append('<polygon points="%s" %s/>' % (pts, self._style(لون, حد, سمك)))
        return self

    def كلام(self, س, ص, كلمات, حجم=20, لون="اسود"):
        """النص بيتوسّط حوالين النقطة (س, ص)."""
        self._items.append(
            '<text x="%s" y="%s" font-size="%s" fill="%s" text-anchor="middle" '
            'font-family="Tahoma, Arial, sans-serif">%s</text>' % (
                _num(س, "س"), _num(ص, "ص"), _num(حجم, "الحجم"),
                _html.escape(_color(لون)), _html.escape(str(كلمات))))
        return self

    def svg(self):
        """نص ملف SVG."""
        return ('<?xml version="1.0" encoding="UTF-8"?>\n'
                '<svg xmlns="http://www.w3.org/2000/svg" width="%s" height="%s" viewBox="0 0 %s %s">\n%s\n</svg>\n'
                % (self.عرض, self.ارتفاع, self.عرض, self.ارتفاع, "\n".join(self._items)))

    def احفظ(self, مسار="رسمتي.svg"):
        with open(مسار, "w", encoding="utf-8") as out:
            out.write(self.svg())
        return مسار

    def افتح(self, مسار="رسمتي.svg"):
        """يحفظ ويفتح الرسمة في المتصفح."""
        path = _os.path.abspath(self.احفظ(مسار))
        _web.open("file://" + path)
        return path


لوحة_رسم = لوحة

DRAW_FUNCS = {"لوحة_رسم": "_apl_draw.لوحة"}
DRAW_PATTERN = r"(?<![\w.\u0600-\u06FF])(لوحة_رسم)\s*\("

DRAW_HELP = [
    "# draw - رسم بسيط (ملف SVG)",
    "ل = لوحة_رسم(400, 300, خلفية='ابيض')",
    "ل.مستطيل(س, ص, عرض, ارتفاع, لون=..)  ل.دائرة(س, ص, نق, لون=..)",
    "ل.بيضاوي / ل.خط / ل.مضلع / ل.كلام(س, ص, 'كلام')",
    "ل.احفظ('رسمتي.svg')  أو  ل.افتح()  - يفتحها في المتصفح",
    "الألوان: احمر ازرق اخضر اصفر برتقالي بنفسجي وردي اسود ابيض رمادي أو #ff8800",
]

IMPORT_CHECK = r"_apl_draw\."
IMPORT_STATEMENT = ("from core.libraries import registry as _apl_reg; "
                    "_apl_draw = _apl_reg.module(next(e for e in _apl_reg.entries() if e['module'] == 'draw_funcs'))")
