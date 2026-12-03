
from architecture.enums import Color, Constants as Const, BasicSymm as Symm, \
    Corner as Co, Edge as Ed, Move as Mv
from architecture.CubieCube import CubieCube
import array as ar

# Permutation & orientation changes after Move

# cube moves -----------------------------------
# U Move
U_cc = [Co.UBR, Co.URF, Co.UFL, Co.ULB,
        Co.DFR, Co.DLF, Co.DBL, Co.DRB]
U_co = [0, 0, 0, 0, 0, 0, 0, 0]
U_ec = [Ed.UB, Ed.UR, Ed.UF, Ed.UL,
        Ed.DR, Ed.DF, Ed.DL, Ed.DB,
        Ed.FR, Ed.FL, Ed.BL, Ed.BR]
U_eo = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]

# R Move
R_cc = [Co.DFR, Co.UFL, Co.ULB, Co.URF,
        Co.DRB, Co.DLF, Co.DBL, Co.UBR]
R_co = [2, 0, 0, 1, 1, 0, 0, 2]
R_ec = [Ed.FR, Ed.UF, Ed.UL, Ed.UB,
        Ed.BR, Ed.DF, Ed.DL, Ed.DB,
        Ed.DR, Ed.FL, Ed.BL, Ed.UR]
R_eo = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]

# F Move
F_cc = [Co.UFL, Co.DLF, Co.ULB, Co.UBR,
        Co.URF, Co.DFR, Co.DBL, Co.DRB]
F_co = [1, 2, 0, 0, 2,  1, 0, 0]
F_ec = [Ed.UR, Ed.FL, Ed.UL, Ed.UB,
        Ed.DR, Ed.FR, Ed.DL, Ed.DB,
        Ed.UF, Ed.DF, Ed.BL, Ed.BR]
F_eo = [0, 1, 0, 0, 0, 1, 0, 0, 1, 1, 0, 0]

# D Move
D_cc = [Co.URF, Co.UFL, Co.ULB, Co.UBR,
        Co.DLF, Co.DBL, Co.DRB, Co.DFR]
D_co = [0, 0, 0, 0, 0, 0, 0, 0]
D_ec = [Ed.UR, Ed.UF, Ed.UL, Ed.UB,
        Ed.DF, Ed.DL, Ed.DB, Ed.DR,
        Ed.FR, Ed.FL, Ed.BL, Ed.BR]
D_eo = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]

# L Move
L_cc = [Co.URF, Co.ULB, Co.DBL, Co.UBR,
        Co.DFR, Co.UFL, Co.DLF, Co.DRB]
L_co = [0, 1, 2, 0, 0, 2, 1, 0]
L_ec = [Ed.UR, Ed.UF, Ed.BL, Ed.UB,
        Ed.DR, Ed.DF, Ed.FL, Ed.DB,
        Ed.FR, Ed.UL, Ed.DL, Ed.BR]
L_eo = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]

# B Move
B_cc = [Co.URF, Co.UFL, Co.UBR, Co.DRB,
        Co.DFR, Co.DLF, Co.ULB, Co.DBL]
B_co = [0, 0, 1, 2, 0, 0, 2, 1]
B_ec = [Ed.UR, Ed.UF, Ed.UL, Ed.BR,
        Ed.DR, Ed.DF, Ed.DL, Ed.BL,
        Ed.FR, Ed.FL, Ed.UB, Ed.DB]
B_eo = [0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 1, 1]

# basic move array for move_tables

basic_move_cubies = [CubieCube()] * 6
basic_move_cubies[Color.U] = CubieCube(U_cc, U_co, U_ec, U_eo)
basic_move_cubies[Color.R] = CubieCube(R_cc, R_co, R_ec, R_eo)
basic_move_cubies[Color.F] = CubieCube(F_cc, F_co, F_ec, F_eo)
basic_move_cubies[Color.D] = CubieCube(D_cc, D_co, D_ec, D_eo)
basic_move_cubies[Color.L] = CubieCube(L_cc, L_co, L_ec, L_eo)
basic_move_cubies[Color.B] = CubieCube(B_cc, B_co, B_ec, B_eo)

# all move array for symmetry_tables?

# 3 * 6 = 18 every basic move can be done 3 times
all_move_cube = [CubieCube()] * 18
for i in Color:
    cubi = CubieCube()
    for j in range(3):
        cubi.multiply(basic_move_cubies[i])
        all_move_cube[3 * i + j] = CubieCube(
            cubi.cc, cubi.co, cubi.ec, cubi.eo)


# symmetrye move permutations ---------------------------------

# 120° clockwise rotation around the long diagonal URF-DBL
URF3_cc = [Co.URF, Co.DFR, Co.DLF, Co.UFL,
           Co.UBR, Co.DRB, Co.DBL, Co.ULB]
URF3_co = [1, 2, 1, 2, 2, 1, 2, 1]
URF3_ec = [Ed.UF, Ed.FR, Ed.DF, Ed.FL,
           Ed.UB, Ed.BR, Ed.DB, Ed.BL,
           Ed.UR, Ed.DR, Ed.DL, Ed.UL]
URF3_eo = [1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 1, 1]

# 180° rotation around the axis through the F and B centers
F2_cc = [Co.DLF, Co.DFR, Co.DRB, Co.DBL,
         Co.UFL, Co.URF, Co.UBR, Co.ULB]
F2_co = [0, 0, 0, 0, 0, 0, 0, 0]
F2_ec = [Ed.DL, Ed.DF, Ed.DR, Ed.DB,
         Ed.UL, Ed.UF, Ed.UR, Ed.UB,
         Ed.FL, Ed.FR, Ed.BR, Ed.BL]
F2_eo = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]

# 90° clockwise rotation around the axis through the U and D centers
U4_cc = [Co.UBR, Co.URF, Co.UFL, Co.ULB,
         Co.DRB, Co.DFR, Co.DLF, Co.DBL]
U4_co = [0, 0, 0, 0, 0, 0, 0, 0]
U4_ec = [Ed.UB, Ed.UR, Ed.UF, Ed.UL,
         Ed.DB, Ed.DR, Ed.DF, Ed.DL,
         Ed.BR, Ed.FR, Ed.FL, Ed.BL]
U4_eo = [0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1]

# reflection at the plane through the U, D, F, B centers
LR2_cc = [Co.UFL, Co.URF, Co.UBR, Co.ULB,
          Co.DLF, Co.DFR, Co.DRB, Co.DBL]
LR2_co = [3, 3, 3, 3, 3, 3, 3, 3]
LR2_ec = [Ed.UL, Ed.UF, Ed.UR, Ed.UB,
          Ed.DL, Ed.DF, Ed.DR, Ed.DB,
          Ed.FL, Ed.FR, Ed.BR, Ed.BL]
LR2_eo = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]

basicSymCube = [CubieCube()] * 4
basicSymCube[Symm.S_URF3] = CubieCube(URF3_cc, URF3_co, URF3_ec, URF3_eo)
basicSymCube[Symm.S_F2] = CubieCube(F2_cc, F2_co, F2_ec, F2_eo)
basicSymCube[Symm.S_U4] = CubieCube(U4_cc, U4_co, U4_ec, U4_eo)
basicSymCube[Symm.S_LR2] = CubieCube(LR2_cc, LR2_co, LR2_ec, LR2_eo)

# 48 symmetries
symCube = []
cubi = CubieCube()
for urf3 in range(3):
    for f2 in range(2):
        for u4 in range(4):
            for lr2 in range(2):
                symCube.append(CubieCube(cubi.cc, cubi.co, cubi.ec, cubi.eo))
                cubi.multiply(basicSymCube[Symm.S_LR2])
            cubi.multiply(basicSymCube[Symm.S_U4])
        cubi.multiply(basicSymCube[Symm.S_F2])
    cubi.multiply(basicSymCube[Symm.S_URF3])

inv_idx = ar.array('B', [0] * Const.MAX_SYM)
for i in range(Const.MAX_SYM):
    for j in range(Const.MAX_SYM):
        cubi = CubieCube(symCube[i].cc, symCube[i].co,
                         symCube[i].ec, symCube[i].eo)
        cubi.corner_multiply(symCube[j])
        if cubi.cc[Co.URF] == Co.URF and cubi.cc[Co.UFL] == Co.UFL \
                and cubi.cc[Co.ULB] == Co.ULB:
            inv_idx[i] = j
            break

mult_sym = ar.array('B', [0] * (Const.MAX_SYM * Const.MAX_SYM))
for i in range(Const.MAX_SYM):
    for j in range(Const.MAX_SYM):
        cubi = CubieCube(symCube[i].cc, symCube[i].co,
                         symCube[i].ec, symCube[i].eo)
        cubi.multiply(symCube[j])
        for k in range(Const.MAX_SYM):
            if cubi == symCube[k]:
                mult_sym[Const.MAX_SYM * i + j] = k
                break

conj_symMove = ar.array('H', [0] * (Const.MAX_MOVE * Const.MAX_SYM))
for sym in range(Const.MAX_SYM):
    for m in Mv:
        cubi = CubieCube(symCube[sym].cc, symCube[sym].co,
                         symCube[sym].ec, symCube[sym].eo)
        cubi.multiply(all_move_cube[m])
        cubi.multiply(symCube[inv_idx[sym]])
        for m2 in Mv:
            if cubi == all_move_cube[m2]:
                conj_symMove[Const.MAX_MOVE * sym + m] = m2
