from os import path, mkdir
import array as ar
import architecture.CubieCube as cc
from architecture.enums import Constants as Const, FOLDER
import architecture.defs as defs
import pre_compute.symmetry_tables as sym

uint32 = 'I' if ar.array('I').itemsize >= 4 else 'L'  # check


if not path.exists(FOLDER):
    mkdir(FOLDER)


# phase1_prun_table

def create_phase1_flipslice_twist_prun():
    fname = "p1_flipslicetwist_prun"
    size = Const.MAX_FLIPSLICE_CLASS * Const.MAX_TWIST_PHASE1

    if not path.isfile(path.join(FOLDER, fname)):
        print("create " + fname + " table...")
        table = ar.array(uint32, [0xffffffff] * (size // 16 + 1))
        cubi = cc.CubieCube()

        fs_sym = ar.array('H', [0] * Const.MAX_FLIPSLICE_CLASS)
        for i in range(Const.MAX_FLIPSLICE_CLASS):
            if (i + 1) % 1000 == 0:
                print('.', end='', flush=True)
            rep = sym.fs_rep[i]
            cubi.set_slice(rep // Const.MAX_FLIP_PHASE1)
            cubi.set_flip(rep % Const.MAX_FLIP_PHASE1)

            for j in range(Const.MAX_SYM_SUB):
                scubi = cc.CubieCube(defs.symCube[j].cc, defs.symCube[j].co,
                                     defs.symCube[j].ec, defs.symCube[j].eo)
                scubi.edge_multiply(cubi)
                scubi.edge_multiply(defs.symCube[defs.inv_idx[j]])
                if scubi.get_slice() == rep // Const.MAX_FLIP_PHASE1 \
                   and scubi.get_flip() == rep % Const.MAX_FLIP_PHASE1:
                    # | OR 	Sets each bit to 1 if one of two bits is 1
                    fs_sym[i] |= 1 << j
        print()

    else:
        pass
    return table


# phase2_prun_table
# phase2_cornsliceprun_table
