from os import path, mkdir
import array as ar
import architecture.CubieCube as cc
from architecture.enums import Constants as Const, FOLDER, Move as mv
import architecture.defs as defs
import pre_compute.symmetry_tables as sym
import pre_compute.move_tables as mvt

uint32 = 'I' if ar.array('I').itemsize >= 4 else 'L'  # check


if not path.exists(FOLDER):
    mkdir(FOLDER)


def set_flipslice_twist_d3(array, idx, value):
    shift = (idx % 16) * 2
    base = idx >> 4
    array[base] &= ~(3 << shift) & 0xffffffff
    array[base] |= value << shift


def get_flipslice_twist_d3(array, idx):
    y = array[idx // 16]
    y >>= (idx % 16) * 2
    return y & 3


# phase1_prun_table

def create_fs_sym(fs_sym, cubi):
    '''create table with the symmetries of the flipslice classes'''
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


def create_phase1_flipslice_twist_prun():
    fname = "p1_flipslicetwist_prun"
    size = Const.MAX_FLIPSLICE_CLASS * Const.MAX_TWIST_PHASE1

    if not path.isfile(path.join(FOLDER, fname)):
        print("create " + fname + " table...")
        table = ar.array(uint32, [0xffffffff] * (size // 16 + 1))
        cubi = cc.CubieCube()

        fs_sym = ar.array('H', [0] * Const.MAX_FLIPSLICE_CLASS)
        create_fs_sym(fs_sym, cubi)

        fs_classidx = 0
        twist = 0
        set_flipslice_twist_d3(table, Const.MAX_TWIST_PHASE1 * fs_classidx + twist, 0)
        done = 1
        depth = 0
        backsearch = False
        print('depth:', depth, 'done: ' + str(done) + '/' + str(size))
        while done != size:
            depth3 = depth % 3
            if depth == 9:
                # backwards search is faster for depth >= 9
                print('flipping to backwards search...')
                backsearch = True
            if depth < 8:
                mult = 5  # controls the output a few lines below
            else:
                mult = 1
            idx = 0
            for fs_classidx in range(Const.MAX_FLIPSLICE_CLASS):
                if (fs_classidx + 1) % (200 * mult) == 0:
                    print('.', end='', flush=True)
                if (fs_classidx + 1) % (16000 * mult) == 0:
                    print('')

                twist = 0
                while twist < Const.MAX_TWIST_PHASE1:

                    #  if table entries are not populated, this is very fast
                    if not backsearch and idx % 16 == 0 \
                       and table[idx // 16] == 0xffffffff \
                       and twist < Const.MAX_TWIST_PHASE1 - 16:
                        twist += 16
                        idx += 16
                        continue
                    # -------------------------------------------------

                    if backsearch:
                        match = (get_flipslice_twist_d3(table, idx) == 3)
                    else:
                        match = (get_flipslice_twist_d3(table, idx) == depth3)

                    if match:
                        flipslice = sym.fs_rep[fs_classidx]
                        flip = flipslice % Const.MAX_FLIP_PHASE1
                        slice0 = flipslice >> 11  # // defs.N_FLIP
                        for m in mv:
                            twist1 = mvt.corner_twist[18 * twist + m]
                            flip1 = mvt.edge_flip[18 * flip + m]
                            # defs.N_PERM_4 = 24, 18*24 = 432
                            slice1 = mvt.slice_sorted[432 * slice0 + m] // 24
                            flipslice1 = (slice1 << 11) + flip1
                            fs1_classidx = sym.fs_class_idx[flipslice1]
                            fs1_sym = sym.fs_sym[flipslice1]
                            twist1 = sym.conj_sym_twist[(twist1 << 4) + fs1_sym]
                            idx1 = 2187 * fs1_classidx + twist1
                            if not backsearch:
                                if get_flipslice_twist_d3(table, idx1) == 3:
                                    set_flipslice_twist_d3(table, idx1, (depth + 1) % 3)
                                    done += 1

                                    # sym pos eventually more than 1 representation
                                    symm = fs_sym[fs1_classidx]
                                    if symm != 1:
                                        for k in range(1, 16):
                                            symm >>= 1
                                            if symm % 2 == 1:
                                                twist2 = sym.conj_sym_twist[(twist1 << 4) + k]
                                                idx2 = 2187 * fs1_classidx + twist2
                                                if get_flipslice_twist_d3(table, idx2) == 3:
                                                    set_flipslice_twist_d3(table, idx2, (depth + 1) % 3)
                                                    done += 1
                                    # ----------------------------------------
                            else:  # backwards search
                                if get_flipslice_twist_d3(table, idx1) == depth3:
                                    set_flipslice_twist_d3(table, idx, (depth + 1) % 3)
                                    done += 1
                                    break
                    twist += 1
                    idx += 1
            depth += 1
            print()
            print('depth:', depth, 'done: ' + str(done) + '/' + str(size))
        file = open(path.join(FOLDER, fname), "wb")
        table.tofile(file)
    else:
        print("loading " + fname + " table...")
        file = open(path.join(FOLDER, fname), "rb")
        table = ar.array(uint32)
        table.fromfile(file, size // 16 + 1)
    file.close
    return table


p1_fst_prun = create_phase1_flipslice_twist_prun()

# phase2_prun_table
# phase2_cornsliceprun_table


# -------------------------------------------------------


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
    print(files_equal("../../twophase/phase1_prun",
                      "move_tables/p1_flipslicetwist_prun"))