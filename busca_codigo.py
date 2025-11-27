import numpy as np

def busca_codigo(n_bits=32,n_intentos=1000000):
    xo=None
    mo=None
    for _ in range(n_intentos):
        x = np.random.randint(0,2,n_bits)
        u = np.array([-1,1])[x]
        mx = np.linalg.norm(u,1)/np.linalg.norm(np.correlate(u,u,'same'),2)
        if mo is None or mx > mo:
            xo = x
            mo = mx
    return xo,mo

