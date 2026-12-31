# débruiteur OpenImageDenoise fourni avec Blender (appel direct)
import ctypes as c, glob, os, sys, numpy as np, bpy
def _lib():
    d = [os.path.dirname(bpy.__file__)] + [os.path.join(p, 'bpy') for p in sys.path]; return c.CDLL([f for p in d for f in glob.glob(p + '/lib/libOpenImageDenoise.so.2')][0])
O = None
def filtre(L, col=None, nor=None):
    global O
    if O is None:
        O = _lib(); P = c.c_void_p
        for n, r, a in [('oidnNewDevice', P, [c.c_int]), ('oidnCommitDevice', None, [P]), ('oidnNewFilter', P, [P, c.c_char_p]), ('oidnSetSharedFilterImage', None, [P, c.c_char_p, P, c.c_int, c.c_size_t, c.c_size_t, c.c_size_t, c.c_size_t, c.c_size_t]), ('oidnSetFilterBool', None, [P, c.c_char_p, c.c_bool]), ('oidnCommitFilter', None, [P]), ('oidnExecuteFilter', None, [P]), ('oidnReleaseFilter', None, [P]), ('oidnGetDeviceError', c.c_int, [P, c.POINTER(c.c_char_p)])]: f = getattr(O, n); f.restype = r; f.argtypes = a
        O.dev = O.oidnNewDevice(1); O.oidnCommitDevice(O.dev)
    h, w = L.shape[:2]; f = O.oidnNewFilter(O.dev, b'RT'); K = []; S = np.zeros((h, w, 3), np.float32)
    for n, a in [(b'color', L), (b'albedo', col), (b'normal', nor), (b'output', S)]:
        if a is None: continue
        if n != b'output': a = np.ascontiguousarray(a[..., :3].astype(np.float32))
        K.append(a); O.oidnSetSharedFilterImage(f, n, a.ctypes.data, 3, w, h, 0, 0, 0)
    O.oidnSetFilterBool(f, b'hdr', True); O.oidnCommitFilter(f); O.oidnExecuteFilter(f); e = c.c_char_p(); r = O.oidnGetDeviceError(O.dev, c.byref(e)); O.oidnReleaseFilter(f)
    if r: raise RuntimeError(e.value)
    return S
