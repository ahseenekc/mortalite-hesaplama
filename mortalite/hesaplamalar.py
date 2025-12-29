# mortalite/hesaplamalar.py

# -------- TEMEL FONKSİYONLAR --------

def lx(l0, qx):
    return l0 * (1 - qx)

def dx(lx, qx):
    return lx * qx

def px(qx):
    return 1 - qx


# -------- ÇOK YILLI YAŞAMA OLASILIKLARI --------

def npx(qx_list):
    """
    qx_list: [q_x, q_{x+1}, ..., q_{x+n-1}]
    """
    p = 1
    for q in qx_list:
        p *= (1 - q)
    return p


def nqx(qx_list):
    return 1 - npx(qx_list)


# -------- GEÇİCİ ÖLÜM OLASILIĞI --------

def m_n_qx(qx_list, m):
    """
    m|n q_x  -> ilk m yıl sağ kalıp sonraki n yılda ölme olasılığı
    """
    p_m = npx(qx_list[:m])
    q_n = nqx(qx_list[m:])
    return p_m * q_n


# -------- BEKLENEN YAŞAM SÜRESİ (E0) --------

def e0(lx_list):
    """
    lx_list = [l0, l1, l2, ...]
    """
    toplam = 0
    for l in lx_list:
        toplam += l
    return toplam / lx_list[0]


# -------- NET TEK PRİM (SİGORTA) --------

def net_tek_prim(qx_list, v):
    """
    v = iskonto faktörü (1 / (1+i))
    """
    prim = 0
    for t, q in enumerate(qx_list):
        prim += (v ** (t + 1)) * q
    return prim


# -------- YAŞAM SİGORTASI BEKLENEN DEĞER --------

def yasam_sigortasi_degeri(qx_list, v):
    toplam = 0
    for t in range(len(qx_list)):
        toplam += (v ** (t + 1)) * (1 - qx_list[t])
    return toplam
