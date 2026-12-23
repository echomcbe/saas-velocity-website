"""fairykit.py: lets the young stages of the fairy class reuse the functions of the grown one, so that all three are clearly one family.
borrow(globals(), 'fairy_01', 'petal', 'mushroom', ..., change={'petal': [(old, new)]}) runs only the named functions, classes and values of that creature file."""
import ast, os
HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'creatures')
def borrow(g, file, *names, change={}):
    s = open(os.path.join(HERE, file + '.py')).read(); left = set(names)
    for n in ast.parse(s).body:
        own = {n.name} if isinstance(n, (ast.FunctionDef, ast.ClassDef)) else {q.id for t in n.targets for q in ast.walk(t) if isinstance(q, ast.Name)} if isinstance(n, ast.Assign) else set()
        for k in own & left:
            c = ast.get_source_segment(s, n)
            for a, b in change.get(k, ()): assert c.count(a) >= 1, f'borrow {k}: not found: {a}'; c = c.replace(a, b)
            exec(compile(c, f'{file}:{k}', 'exec'), g); left -= own
    assert not left, f'borrow: {file} has no {left}'
