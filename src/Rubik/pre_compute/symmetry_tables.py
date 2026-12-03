from os import path, mkdir
import array as ar
import architecture.CubieCube as cc
from architecture.enums import Constants as Const, Color, FOLDER
import architecture.defs as defs

if not path.exists(FOLDER):
    mkdir(FOLDER)



# Rename these to make more sense to ME

def create_sym_table(
        fname,
        size,
        loop1,
        loop2,
        set_func,
        get_func,
        mult_func,
        phase2=False
):
    if not path.isfile(path.join(FOLDER, fname)):
        print("create " + fname + " table...")
        table = ar.array('H', [0] * size)
        for i in range(loop1):
            cubi_twist = cc.CubieCube()
            cubi_twist.set_twist(i)
            for j in range(loop2):
                cubi_sym = cc.CubieCube(defs.symCube[j].cc, defs.symCube[j].co,
                                        defs.symCube[j].ec, defs.symCube[j].eo)
                cubi_sym.corner_multiply(cubi_twist)  # sym * twist
                cubi_sym.corner_multiply(defs.symCube[defs.inv_idx[j]])
                table[loop2 * i + j] = cubi_sym.get_twist()
        file = open(path.join(FOLDER, fname), "wb")
        table.tofile(file)
    else:
        print("load " + fname + " table...")
        file = open(path.join(FOLDER, fname), 'rb')
        table = ar.array('H')
        table.fromfile(file, size)
    file.close()
    return table


# conj_twist
conj_sym_twist = create_sym_table(
    "conj_sym_twist",
    Const.MAX_TWIST_PHASE1 * Const.MAX_SYM_SUB,
    Const.MAX_TWIST_PHASE1,
    Const.MAX_SYM_SUB,
    cc.CubieCube().set_twist,
    cc.CubieCube().get_twist,
    cc.CubieCube().corner_multiply,
)

# conj_ud_edges

# fs_classidx
# fs_sym
# fs_rep

# co_classidx
# co_sym
# co_rep
