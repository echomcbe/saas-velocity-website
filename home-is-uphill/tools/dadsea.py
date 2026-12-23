# Dad for the opening at sea: the same man as folk.py makes, but his red hat comes off and there is hair under it.
# python dadsea.py <output folder> [hair]
import sys, os
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'folk.py')
if not os.path.exists(F): F = '/tmp/claude-0/s/386481457695/scratchpad/wt/open/home-is-uphill/tools/folk.py'
OUTD = sys.argv[1]; HAIR = sys.argv[2] if len(sys.argv) > 2 else 'short04'; sys.argv = ['folk.py', OUTD, 'dad', 'see']
s = open(F).read()
def sub(a, b):
    global s
    assert s.count(a) >= 1, a; s = s.replace(a, b, 1)
sub("skin='middleage_caucasian_male', warm=(1, .93, .85), hair=None", "skin='middleage_caucasian_male', warm=(1, .93, .85), hair=('%s', (.5, .46, .42))" % HAIR)
sub("with bpy.context.temp_override(active_object=outs[0], object=outs[0], selected_objects=outs, selected_editable_objects=outs): bpy.ops.object.join()\none = outs[0]", """names = [o.name.lower() for o, *_ in parts]; print(names); ones = []
for key, pick in (('body', lambda n: 'beanie' not in n and '%s' not in n), ('hair', lambda n: '%s' in n), ('hat', lambda n: 'beanie' in n)):
    g = [o for o, n in zip(outs, names) if pick(n)]
    if len(g) > 1:
        with bpy.context.temp_override(active_object=g[0], object=g[0], selected_objects=g, selected_editable_objects=g): bpy.ops.object.join()
    g[0].name = key; g[0].data.name = key; ones.append(g[0])
one = ones[0]""" % (HAIR, HAIR))
sub("mm = one.matrix_world.copy(); one.parent = arm; one.matrix_world = mm; md = one.modifiers.new('a', 'ARMATURE'); md.object = arm", """
for q in ones: mm = q.matrix_world.copy(); q.parent = arm; q.matrix_world = mm; md = q.modifiers.new('a', 'ARMATURE'); md.object = arm""")
sub("if SEE:", "ones[2].hide_render = True\nif SEE:")
sub("C.data.lens = 88", "C.data.lens = 300")
sub("Vector((0, 0, hi * .53))", "Vector((0, 0, hi * .93))")
exec(compile(s, F, 'exec'))
