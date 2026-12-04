from os import path, mkdir
import array as ar
import architecture.CubieCube as cc
from architecture.enums import Constants as Const, FOLDER
import architecture.defs as defs

INVALID = 65535
uint32 = 'I' if ar.array('I').itemsize >= 4 else 'L'  # check


if not path.exists(FOLDER):
    mkdir(FOLDER)


def create_sym_table(
        fname,
        amnt,
        set_func,
        get_func,
        mult_func,
):
    if not path.isfile(path.join(FOLDER, fname)):
        print("create " + fname + " table...")
        table = ar.array('H', [0] * (amnt * Const.MAX_SYM_SUB))
        for i in range(amnt):
            if (i + 1) % 200 == 0:
                print('.', end='', flush=True)
            if (i + 1) % 16000 == 0:
                print('')
            cubi_twist = cc.CubieCube()
            set_func(cubi_twist, i)
            for j in range(Const.MAX_SYM_SUB):
                cubi_sym = cc.CubieCube(defs.symCube[j].cc, defs.symCube[j].co,
                                        defs.symCube[j].ec, defs.symCube[j].eo)
                mult_func(cubi_sym, cubi_twist)  # sym * twist
                mult_func(cubi_sym, defs.symCube[defs.inv_idx[j]])
                table[Const.MAX_SYM_SUB * i + j] = get_func(cubi_sym)
        print('')
        file = open(path.join(FOLDER, fname), "wb")
        table.tofile(file)
    else:
        print("load " + fname + " table...")
        file = open(path.join(FOLDER, fname), 'rb')
        table = ar.array('H')
        table.fromfile(file, (amnt * Const.MAX_SYM_SUB))
    file.close()
    return table


def create_fs_table(MAX_FLIP, MAX_SLICE, MAX_FS):
    fnames = ("fs_classidx", "fs_sym", "fs_rep")
    fpaths = [path.join(FOLDER, name) for name in fnames]
    if not all(path.isfile(f) for f in fpaths):
        print("creating " + "flipslice sym-tables...")

        # idx -> classidx
        fs_classidx = ar.array('H', [INVALID] * (MAX_FLIP * MAX_SLICE))
        # idx -> symmetry
        fs_sym = ar.array('B', [0] * (MAX_FLIP * MAX_SLICE))
        # classidx -> idx of representant
        fs_rep = ar.array(uint32, [0] * MAX_FS)

        class_idx = 0
        cubi = cc.CubieCube()
        for slice in range(MAX_SLICE):
            cubi.set_slice(slice)
            for flip in range(MAX_FLIP):
                cubi.set_flip(flip)
                idx = MAX_FLIP * slice + flip
                if (idx + 1) % 4000 == 0:
                    print('.', end='', flush=True)
                if (idx + 1) % 320000 == 0:
                    print('')

                if fs_classidx[idx] == INVALID:
                    fs_classidx[idx] = class_idx
                    fs_sym[idx] = 0
                    fs_rep[class_idx] = idx
                else:
                    continue

                for i in range(Const.MAX_SYM_SUB):
                    cubi2 = cc.CubieCube(defs.symCube[defs.inv_idx[i]].cc,
                                         defs.symCube[defs.inv_idx[i]].co,
                                         defs.symCube[defs.inv_idx[i]].ec,
                                         defs.symCube[defs.inv_idx[i]].eo)
                    cubi2.edge_multiply(cubi)
                    cubi2.edge_multiply(defs.symCube[i])
                    new_idx = MAX_FLIP * cubi2.get_slice() \
                        + cubi2.get_flip()
                    if fs_classidx[new_idx] == INVALID:
                        fs_classidx[new_idx] = class_idx
                        fs_sym[new_idx] = i

                class_idx += 1
        print('')
        file = open(path.join(FOLDER, fnames[0]), 'wb')
        fs_classidx.tofile(file)
        file.close()
        file = open(path.join(FOLDER, fnames[1]), 'wb')
        fs_sym.tofile(file)
        file.close()
        file = open(path.join(FOLDER, fnames[2]), 'wb')
        fs_rep.tofile(file)
        file.close()
        return fs_classidx, fs_sym, fs_rep
    else:
        print("loading " + "flipslice sym-tables...")

        file = open(path.join(FOLDER, fnames[0]), 'rb')
        fs_classidx = ar.array('H')
        fs_classidx.fromfile(file, MAX_FLIP * MAX_SLICE)
        file.close()
        file = open(path.join(FOLDER, fnames[1]), 'rb')
        fs_sym = ar.array('B')
        fs_sym.fromfile(file, MAX_FLIP * MAX_SLICE)
        file.close()
        file = open(path.join(FOLDER, fnames[2]), 'rb')
        fs_rep = ar.array(uint32)
        fs_rep.fromfile(file, MAX_FS)
        file.close()
        return fs_classidx, fs_sym, fs_rep


def create_co_table(MAX_CORNERS, MAX_CLASS):
    fnames = ("co_classidx", "co_sym", "co_rep")
    fpaths = [path.join(FOLDER, name) for name in fnames]
    if not all(path.isfile(f) for f in fpaths):
        print("creating " + "corner sym-tables...")
        # idx -> classidx
        co_classidx = ar.array('H', [INVALID] * MAX_CORNERS)
        # idx -> symmetry
        co_sym = ar.array('B', [0] * MAX_CORNERS)
        # classidx -> idx of representant
        co_rep = ar.array('H', [0] * MAX_CLASS)

        classidx = 0
        cubi = cc.CubieCube()
        for cp in range(MAX_CORNERS):
            cubi.set_corners(cp)
            if (cp + 1) % 8000 == 0:
                print('.', end='', flush=True)

            if co_classidx[cp] == INVALID:
                co_classidx[cp] = classidx
                co_sym[cp] = 0
                co_rep[classidx] = cp
            else:
                continue
            for s in range(Const.MAX_SYM_SUB):  # conjugate by all 16 syms
                ss = cc.CubieCube(defs.symCube[defs.inv_idx[s]].cc,
                                  defs.symCube[defs.inv_idx[s]].co,
                                  defs.symCube[defs.inv_idx[s]].ec,
                                  defs.symCube[defs.inv_idx[s]].eo)
                ss.corner_multiply(cubi)
                ss.corner_multiply(defs.symCube[s])  # s^-1*cc*s
                cp_new = ss.get_corners()
                if co_classidx[cp_new] == INVALID:
                    co_classidx[cp_new] = classidx
                    co_sym[cp_new] = s
            classidx += 1
        print('')
        fh = open(path.join(FOLDER, fnames[0]), 'wb')
        co_classidx.tofile(fh)
        fh.close()
        fh = open(path.join(FOLDER, fnames[1]), 'wb')
        co_sym.tofile(fh)
        fh.close()
        fh = open(path.join(FOLDER, fnames[2]), 'wb')
        co_rep.tofile(fh)
        fh.close()
        return co_classidx, co_sym, co_rep
    else:
        print("loading " + "corner sym-tables...")

        fh = open(path.join(FOLDER, fnames[0]), 'rb')
        co_classidx = ar.array('H')
        co_classidx.fromfile(fh, MAX_CORNERS)
        fh.close()
        fh = open(path.join(FOLDER, fnames[1]), 'rb')
        co_sym = ar.array('B')
        co_sym.fromfile(fh, MAX_CORNERS)
        fh.close()
        fh = open(path.join(FOLDER, fnames[2]), 'rb')
        co_rep = ar.array('H')
        co_rep.fromfile(fh, MAX_CLASS)
        fh.close()
        return co_classidx, co_sym, co_rep


# conj_twist
conj_sym_twist = create_sym_table(
    "conj_sym_twist",
    Const.MAX_TWIST_PHASE1,
    lambda cubi, i: cubi.set_twist(i),
    lambda cubi: cubi.get_twist(),
    lambda a, b: a.corner_multiply(b),
)

# conj_ud_edges
conj_sym_ud_edges = create_sym_table(
    "conj_sym_ud_edges",
    Const.MAX_UD_EDGES_PHASE2,
    lambda cubi, i: cubi.set_ud_edges(i),
    lambda cubi: cubi.get_ud_edges(),
    lambda a, b: a.edge_multiply(b),
)

# fs_classidx, fs_sym, fs_rep
fs_class_idx, fs_sym, fs_rep = create_fs_table(
    Const.MAX_FLIP_PHASE1,
    Const.MAX_SLICE_PHASE1,
    Const.MAX_FLIPSLICE_CLASS
)


# co_classidx, co_sym, co_rep
co_class_idx, co_sym, co_rep = create_co_table(
    Const.MAX_CORNERS_PHASE2,
    Const.MAX_CORNERS_CLASS
)


# ----------------------------------------------

def files_equal(file1, file2):
    ''' tester function, compares 2 binary files, used to check valid
    generation of the move tables
    '''

    with open(file1, "rb") as f1, open(file2, "rb") as f2:
        while True:
            b1 = f1.read(4096)
            b2 = f2.read(4096)

            if b1 != b2:
                return False

            if not b1:
                return True


if __name__ == "__main__":
    print(files_equal("../../twophase/conj_twist",
                      "move_tables/conj_sym_twist"))

    print(files_equal("../../twophase/conj_ud_edges",
                      "move_tables/conj_sym_ud_edges"))

    print(files_equal("../../twophase/fs_classidx",
                      "move_tables/fs_classidx"))
    print(files_equal("../../twophase/fs_sym",
                      "move_tables/fs_sym"))
    print(files_equal("../../twophase/fs_rep",
                      "move_tables/fs_rep"))

    print(files_equal("../../twophase/co_classidx",
                      "move_tables/co_classidx"))
    print(files_equal("../../twophase/co_sym",
                      "move_tables/co_sym"))
    print(files_equal("../../twophase/co_rep",
                      "move_tables/co_rep"))
