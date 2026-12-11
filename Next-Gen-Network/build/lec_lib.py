# -*- coding: utf-8 -*-
"""(Lấy từ skill build-complete-self-study-system, templates/ustm-suite/lecture-walkthrough.) Lecture walkthrough: constructors for the script files (S slide, E exercise), text formatting and the exercise checker.
Each lecture file lists, for every slide of the lecturers' original deck, a bilingual (English / Vietnamese) teaching script,
a value level, an optional "why it matters" note and exercises whose answers are checked by sympy when the pages are built."""
import hashlib, html, json, os, re

LEVELS = {3: ("Core", "Cốt lõi"), 2: ("Important", "Quan trọng"), 1: ("Context", "Bổ trợ")}

def S(n, title, en, vi, v=2, why=None, ex=()):
    """Slide n (PDF page) of the original deck: title (EN, VI), script in English and Vietnamese, value level 3/2/1, why (EN, VI), exercises."""
    return dict(n=n, t=tuple(title), en=en.strip(), vi=vi.strip(), v=v, why=tuple(why) if why else None, ex=list(ex))

def E(q, qv, ans, sol, solv, chk=None):
    """Exercise: statement (EN, VI), answer in LaTeX (one string, or (EN, VI) when it has words), solution (EN, VI) and chk = sympy expression(s) that must evaluate to True (None = conceptual, no check)."""
    a = tuple(x.strip() for x in ans) if isinstance(ans, (tuple, list)) else ans.strip()
    assert not isinstance(a, tuple) or (len(a) == 2 and all(a)), "answer: one string or (English, Vietnamese)"
    return dict(q=q.strip(), qv=qv.strip(), a=a, s=sol.strip(), sv=solv.strip(), chk=chk)

# ---------------------------------------------------------------- text
_MATH = re.compile(r"\$\$.*?\$\$|\$.*?\$", re.S)

def fmt(text):
    """Blank line = new paragraph; a line starting with '- ' is a list item; **bold**, *italic*; $...$ and $$...$$ are kept for KaTeX."""
    keep = []
    def hold(m):
        keep.append(m.group(0)); return "\x00%d\x00" % (len(keep) - 1)
    t = html.escape(_MATH.sub(hold, text), quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<i>\1</i>", t)
    out = []
    for block in re.split(r"\n\s*\n", t.strip()):
        lines = block.split("\n")
        if all(l.lstrip().startswith("- ") for l in lines):
            out.append("<ul>%s</ul>" % "".join("<li>%s</li>" % l.lstrip()[2:] for l in lines))
        else:
            head = [l for l in lines if not l.lstrip().startswith("- ")]
            items = [l.lstrip()[2:] for l in lines if l.lstrip().startswith("- ")]
            out.append("<p>%s</p>" % "<br>".join(head) if head else "")
            if items:
                out.append("<ul>%s</ul>" % "".join("<li>%s</li>" % i for i in items))
    h = "".join(out)
    return re.sub("\x00(\\d+)\x00", lambda m: html.escape(keep[int(m.group(1))], quote=False), h)

# ---------------------------------------------------------------- exercise checks
def _namespace():
    ns = {}
    exec("from sympy import *\nfrom sympy.calculus.util import continuous_domain, function_range, periodicity, maximum, minimum\nfrom sympy.calculus.singularities import is_strictly_increasing, is_strictly_decreasing, is_increasing, is_decreasing, singularities", ns)
    exec("x, y, z, t, u, v, w, a, b, c, d, h, k, m, n, p, r, s = symbols('x y z t u v w a b c d h k m n p r s', real=True)\nj, i_ = symbols('j i_', integer=True)\neps, delta = symbols('eps delta', positive=True)", ns)
    exec("def close(p, q, tol=1e-6):\n    return abs(N(p) - N(q)) < tol\n"
         "def same(p, q):\n    return simplify(p - q) == 0\n"
         "def nlim(f, a, side=0, eps=1e-7):\n    g = lambdify(x, f, 'mpmath')\n    return g(a + side * eps) if side else (g(a - eps) + g(a + eps)) / 2\n", ns)
    exec("K_E = 8.9875517923e9\nEPS0 = 8.8541878128e-12\nE_CH = 1.602176634e-19\nM_E = 9.1093837015e-31\nM_P = 1.67262192369e-27\n"   # physics constants (SI) for the Physics II checks
         "MU0 = 4e-7*3.141592653589793\nC_LIGHT = 2.99792458e8\nG_N = 6.674e-11\nN_A = 6.02214076e23\nR_GAS = 8.314462618\nK_B = 1.380649e-23\nG_ACC = 9.80665\n"
         "def rel(p, q, tol=1e-3):\n    p, q = N(p), N(q)\n    return abs(p - q) <= tol * abs(q)\n", ns)                          # relative closeness, for measured quantities
    exec("def nsol(aug):\n    A = aug[:, :-1]; r = A.rank()\n    return 0 if aug.rank() > r else (1 if r == A.shape[1] else oo)\n"          # number of solutions of [A|b]: 0, 1 or oo (rank test)
         "def is_ref(M):\n    last = -1; zero = False\n    for i in range(M.rows):\n        nz = [j for j in range(M.cols) if M[i, j] != 0]\n"
         "        if not nz:\n            zero = True; continue\n        if zero or M[i, nz[0]] != 1 or nz[0] <= last:\n            return False\n        last = nz[0]\n    return True\n"
         "def is_rref(M):\n    if not is_ref(M):\n        return False\n    for i in range(M.rows):\n        nz = [j for j in range(M.cols) if M[i, j] != 0]\n"
         "        if nz and any(M[k, nz[0]] != 0 for k in range(M.rows) if k != i):\n            return False\n    return True\n", ns)
    return ns

_NS = None
_CACHE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".lecture_check_cache.json")     # passed checks, by hash of the expression (git-ignored; USTM_RECHECK=1 ignores it)
_PASSED = None

def _passed():
    global _PASSED
    if _PASSED is None:
        try:
            _PASSED = set() if os.environ.get("NGN_RECHECK") else set(json.load(open(_CACHE_FILE)))
        except (OSError, ValueError):
            _PASSED = set()
    return _PASSED

def run_check(e, where):
    """Evaluate the exercise's check expressions; any falsy result stops the build (the answer printed must be the computed one)."""
    global _NS
    if e["chk"] is None:
        return False
    passed = _passed(); new = False
    for expr in ([e["chk"]] if isinstance(e["chk"], str) else e["chk"]):
        key = hashlib.sha1(expr.encode("utf-8")).hexdigest()
        if key in passed:
            continue
        _NS = _NS or _namespace()
        try:
            ok = bool(eval(expr, _NS))
        except Exception as err:
            raise AssertionError("%s: check raised %r in %s\n  exercise: %s" % (where, err, expr, e["q"][:90]))
        if not ok:
            raise AssertionError("%s: check FAILED: %s\n  exercise: %s" % (where, expr, e["q"][:90]))
        passed.add(key); new = True
    if new and not os.environ.get("NGN_NOCACHE"):                 # several authors checking at once must not write the cache together
        json.dump(sorted(passed), open(_CACHE_FILE, "w"))
    return True
