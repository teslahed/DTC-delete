
int __thiscall FUN_00486cf0(int param_1,int param_2,uint param_3,undefined1 *param_4)

{
  uint uVar1;
  int iVar2;
  uint uVar3;
  int iVar4;
  uint uVar5;
  uint uVar6;
  uint local_30;
  int local_2c;
  uint local_24;
  uint local_10;
  
  local_2c = 0;
  FUN_004148e0(0,param_3);
  uVar1 = *(uint *)(param_1 + 0xe8) >> 0x1c;
  uVar6 = *(uint *)(param_1 + 0xe8) >> 0x18 & 0xf;
  iVar2 = FUN_00413db0("EDC16C39");
  if ((iVar2 == 0) && (*(int *)(param_1 + 0xec) == 0)) {
    for (local_10 = 0x150000; local_10 < 0x190000; local_10 = local_10 + 1) {
      if (((((((*(char *)(*(int *)(param_1 + 0x214) + *(int *)(param_1 + 0xe4)) ==
                *(char *)(*(int *)(param_1 + 0x214) + local_10)) &&
              (*(char *)(*(int *)(param_1 + 0x214) + 1 + *(int *)(param_1 + 0xe4)) ==
               *(char *)(*(int *)(param_1 + 0x214) + 1 + local_10))) &&
             (*(char *)(*(int *)(param_1 + 0x214) + 2 + *(int *)(param_1 + 0xe4)) ==
              *(char *)(*(int *)(param_1 + 0x214) + 2 + local_10))) &&
            ((*(char *)(*(int *)(param_1 + 0x214) + 3 + *(int *)(param_1 + 0xe4)) ==
              *(char *)(*(int *)(param_1 + 0x214) + 3 + local_10) &&
             (*(char *)(*(int *)(param_1 + 0x214) + 4 + *(int *)(param_1 + 0xe4)) ==
              *(char *)(*(int *)(param_1 + 0x214) + 4 + local_10))))) &&
           ((*(char *)(*(int *)(param_1 + 0x214) + 5 + *(int *)(param_1 + 0xe4)) ==
             *(char *)(*(int *)(param_1 + 0x214) + 5 + local_10) &&
            ((*(char *)(*(int *)(param_1 + 0x214) + 6 + *(int *)(param_1 + 0xe4)) ==
              *(char *)(*(int *)(param_1 + 0x214) + 6 + local_10) &&
             (*(char *)(*(int *)(param_1 + 0x214) + 7 + *(int *)(param_1 + 0xe4)) ==
              *(char *)(*(int *)(param_1 + 0x214) + 7 + local_10))))))) &&
          ((*(char *)(*(int *)(param_1 + 0x214) + 8 + *(int *)(param_1 + 0xe4)) ==
            *(char *)(*(int *)(param_1 + 0x214) + 8 + local_10) &&
           (((((*(char *)(*(int *)(param_1 + 0x214) + 9 + *(int *)(param_1 + 0xe4)) ==
                *(char *)(*(int *)(param_1 + 0x214) + 9 + local_10) &&
               (*(char *)(*(int *)(param_1 + 0x214) + 10 + *(int *)(param_1 + 0xe4)) ==
                *(char *)(*(int *)(param_1 + 0x214) + 10 + local_10))) &&
              (*(char *)(*(int *)(param_1 + 0x214) + 0xb + *(int *)(param_1 + 0xe4)) ==
               *(char *)(*(int *)(param_1 + 0x214) + 0xb + local_10))) &&
             (((*(char *)(*(int *)(param_1 + 0x214) + 0xc + *(int *)(param_1 + 0xe4)) ==
                *(char *)(*(int *)(param_1 + 0x214) + 0xc + local_10) &&
               (*(char *)(*(int *)(param_1 + 0x214) + 0xd + *(int *)(param_1 + 0xe4)) ==
                *(char *)(*(int *)(param_1 + 0x214) + 0xd + local_10))) &&
              ((*(char *)(*(int *)(param_1 + 0x214) + 0xe + *(int *)(param_1 + 0xe4)) ==
                *(char *)(*(int *)(param_1 + 0x214) + 0xe + local_10) &&
               ((*(char *)(*(int *)(param_1 + 0x214) + 0xf + *(int *)(param_1 + 0xe4)) ==
                 *(char *)(*(int *)(param_1 + 0x214) + 0xf + local_10) &&
                (*(char *)(*(int *)(param_1 + 0x214) + 0x10 + *(int *)(param_1 + 0xe4)) ==
                 *(char *)(*(int *)(param_1 + 0x214) + 0x10 + local_10))))))))) &&
            (*(char *)(*(int *)(param_1 + 0x214) + 0x11 + *(int *)(param_1 + 0xe4)) ==
             *(char *)(*(int *)(param_1 + 0x214) + 0x11 + local_10))))))) &&
         ((((*(char *)(*(int *)(param_1 + 0x214) + 0x12 + *(int *)(param_1 + 0xe4)) ==
             *(char *)(*(int *)(param_1 + 0x214) + 0x12 + local_10) &&
            (*(char *)(*(int *)(param_1 + 0x214) + 0x13 + *(int *)(param_1 + 0xe4)) ==
             *(char *)(*(int *)(param_1 + 0x214) + 0x13 + local_10))) &&
           (*(char *)(*(int *)(param_1 + 0x214) + 0x14 + *(int *)(param_1 + 0xe4)) ==
            *(char *)(*(int *)(param_1 + 0x214) + 0x14 + local_10))) &&
          (((*(char *)(*(int *)(param_1 + 0x214) + 0x15 + *(int *)(param_1 + 0xe4)) ==
             *(char *)(*(int *)(param_1 + 0x214) + 0x15 + local_10) &&
            (*(char *)(*(int *)(param_1 + 0x214) + 0x16 + *(int *)(param_1 + 0xe4)) ==
             *(char *)(*(int *)(param_1 + 0x214) + 0x16 + local_10))) &&
           (*(char *)(*(int *)(param_1 + 0x214) + 0x17 + *(int *)(param_1 + 0xe4)) ==
            *(char *)(*(int *)(param_1 + 0x214) + 0x17 + local_10))))))) {
        *(uint *)(param_1 + 0x148 + *(int *)(param_1 + 0xec) * 4) = local_10;
        *(int *)(param_1 + 0xec) = *(int *)(param_1 + 0xec) + 1;
      }
    }
  }
  iVar2 = FUN_00413db0("EDC16C31");
  if (((iVar2 == 0) && (*(int *)(param_1 + 0xec) == 0)) &&
     ((*(int *)(param_1 + 0xd0) == 0x100000 &&
      ((((iVar2 = FUN_00413db0("1037389151"), iVar2 != 0 &&
         (iVar2 = FUN_00413db0("1037514991"), iVar2 != 0)) &&
        (iVar2 = FUN_00413db0("1037390179"), iVar2 != 0)) &&
       ((iVar2 = FUN_00413db0("1037389155"), iVar2 != 0 &&
        (iVar2 = FUN_00413db0("1037500027"), iVar2 != 0)))))))) {
    for (local_10 = 0x40009; local_10 < 0xe0000; local_10 = local_10 + 1) {
      if ((((*(char *)(*(int *)(param_1 + 0x214) + -1 +
                      *(int *)(param_1 + 0xe0) + *(int *)(param_1 + 0xd8)) ==
             *(char *)(*(int *)(param_1 + 0x214) + -1 + local_10)) &&
           (*(char *)(*(int *)(param_1 + 0x214) + -2 +
                     *(int *)(param_1 + 0xe0) + *(int *)(param_1 + 0xd8)) ==
            *(char *)(*(int *)(param_1 + 0x214) + -2 + local_10))) &&
          ((*(char *)(*(int *)(param_1 + 0x214) + -3 +
                     *(int *)(param_1 + 0xe0) + *(int *)(param_1 + 0xd8)) ==
            *(char *)(*(int *)(param_1 + 0x214) + -3 + local_10) &&
           (((*(char *)(*(int *)(param_1 + 0x214) + -4 +
                       *(int *)(param_1 + 0xe0) + *(int *)(param_1 + 0xd8)) ==
              *(char *)(*(int *)(param_1 + 0x214) + -4 + local_10) &&
             (*(char *)(*(int *)(param_1 + 0x214) + -5 +
                       *(int *)(param_1 + 0xe0) + *(int *)(param_1 + 0xd8)) ==
              *(char *)(*(int *)(param_1 + 0x214) + -5 + local_10))) &&
            (*(char *)(*(int *)(param_1 + 0x214) + -6 +
                      *(int *)(param_1 + 0xe0) + *(int *)(param_1 + 0xd8)) ==
             *(char *)(*(int *)(param_1 + 0x214) + -6 + local_10))))))) &&
         (((*(char *)(*(int *)(param_1 + 0x214) + -7 +
                     *(int *)(param_1 + 0xe0) + *(int *)(param_1 + 0xd8)) ==
            *(char *)(*(int *)(param_1 + 0x214) + -7 + local_10) &&
           (*(char *)(*(int *)(param_1 + 0x214) + -8 +
                     *(int *)(param_1 + 0xe0) + *(int *)(param_1 + 0xd8)) ==
            *(char *)(*(int *)(param_1 + 0x214) + -8 + local_10))) &&
          (*(char *)(*(int *)(param_1 + 0x214) + -9 +
                    *(int *)(param_1 + 0xe0) + *(int *)(param_1 + 0xd8)) ==
           *(char *)(*(int *)(param_1 + 0x214) + -9 + local_10))))) {
        *(uint *)(param_1 + 0x148 + *(int *)(param_1 + 0xec) * 4) = local_10;
        *(int *)(param_1 + 0xec) = *(int *)(param_1 + 0xec) + 1;
        if (3 < *(uint *)(param_1 + 0xec)) {
          *(undefined4 *)(param_1 + 0xec) = 0;
          break;
        }
      }
    }
    if (3 < *(uint *)(param_1 + 0xec)) {
      *(undefined4 *)(param_1 + 0xec) = 0;
    }
  }
  if ((uVar1 == 2) && (uVar6 == 1)) {
    for (local_30 = 0; local_30 < param_3; local_30 = local_30 + 2) {
      if ((*(uint *)(param_1 + 0xe8) & 0xffffff) == 0) {
        for (local_10 = 0; local_10 < *(uint *)(param_1 + 0xd4); local_10 = local_10 + 2) {
          if ((*(char *)(*(int *)(param_1 + 0x214) + local_10 + *(int *)(param_1 + 0xdc)) ==
               *(char *)(param_2 + local_30)) &&
             (*(char *)(*(int *)(param_1 + 0x214) + local_10 + 1 + *(int *)(param_1 + 0xdc)) ==
              *(char *)(param_2 + local_30 + 1))) {
            uVar1 = local_10 / 2;
            if (*(short *)(*(int *)(param_1 + 0x214) + uVar1 + *(int *)(param_1 + 0xe4)) != 0) {
              *param_4 = 1;
            }
            *(undefined2 *)(uVar1 + *(int *)(param_1 + 0xe4) + *(int *)(param_1 + 0x214)) = 0;
            for (local_24 = 0; local_24 < 2; local_24 = local_24 + 1) {
              *(undefined1 *)
               (*(int *)(param_1 + 0xdc) + uVar1 * 2 + local_24 + *(int *)(param_1 + 0x214)) = 0;
            }
            local_2c = local_2c + 1;
          }
        }
        for (local_10 = 0; local_10 < *(uint *)(param_1 + 0xd8); local_10 = local_10 + 2) {
          if ((*(char *)(*(int *)(param_1 + 0x214) + local_10 + *(int *)(param_1 + 0xe0)) ==
               *(char *)(param_2 + local_30)) &&
             (*(char *)(*(int *)(param_1 + 0x214) + local_10 + 1 + *(int *)(param_1 + 0xe0)) ==
              *(char *)(param_2 + local_30 + 1))) {
            uVar1 = local_10 / 1;
            if (*(short *)(*(int *)(param_1 + 0x214) + uVar1 + *(int *)(param_1 + 0xe4)) != 0) {
              *param_4 = 1;
            }
            *(undefined2 *)(uVar1 + *(int *)(param_1 + 0xe4) + *(int *)(param_1 + 0x214)) = 0;
            for (local_24 = 0; local_24 < 2; local_24 = local_24 + 1) {
              *(undefined1 *)
               (*(int *)(param_1 + 0xe0) + uVar1 + local_24 + *(int *)(param_1 + 0x214)) = 0;
            }
            local_2c = local_2c + 1;
          }
        }
      }
      else {
        for (local_10 = 0; local_10 < *(uint *)(param_1 + 0xd4); local_10 = local_10 + 2) {
          if ((*(char *)(*(int *)(param_1 + 0x214) + local_10 + *(int *)(param_1 + 0xdc)) ==
               *(char *)(param_2 + local_30)) &&
             (*(char *)(*(int *)(param_1 + 0x214) + local_10 + 1 + *(int *)(param_1 + 0xdc)) ==
              *(char *)(param_2 + local_30 + 1))) {
            uVar1 = local_10 / 2;
            if (*(char *)(*(int *)(param_1 + 0x214) + uVar1 + *(int *)(param_1 + 0xe4)) != '\0') {
              *param_4 = 1;
            }
            *(undefined1 *)(uVar1 + *(int *)(param_1 + 0xe4) + *(int *)(param_1 + 0x214)) = 0;
            for (local_24 = 0; local_24 < 2; local_24 = local_24 + 1) {
              *(undefined1 *)
               (*(int *)(param_1 + 0xdc) + uVar1 * 2 + local_24 + *(int *)(param_1 + 0x214)) = 0;
            }
            iVar2 = local_10 / 2 + (*(uint *)(param_1 + 0xe8) & 0xffffff);
            if (*(short *)(*(int *)(param_1 + 0x214) + iVar2) != -1) {
              *(undefined2 *)(*(int *)(param_1 + 0x214) + iVar2) = 0;
            }
            local_2c = local_2c + 1;
          }
        }
        for (local_10 = 0; local_10 < *(uint *)(param_1 + 0xd8); local_10 = local_10 + 2) {
          if ((*(char *)(*(int *)(param_1 + 0x214) + local_10 + *(int *)(param_1 + 0xe0)) ==
               *(char *)(param_2 + local_30)) &&
             (*(char *)(*(int *)(param_1 + 0x214) + local_10 + 1 + *(int *)(param_1 + 0xe0)) ==
              *(char *)(param_2 + local_30 + 1))) {
            uVar1 = local_10 / 1;
            if (*(char *)(*(int *)(param_1 + 0x214) + uVar1 + *(int *)(param_1 + 0xe4)) != '\0') {
              *param_4 = 1;
            }
            *(undefined1 *)(uVar1 + *(int *)(param_1 + 0xe4) + *(int *)(param_1 + 0x214)) = 0;
            for (local_24 = 0; local_24 < 2; local_24 = local_24 + 1) {
              *(undefined1 *)
               (*(int *)(param_1 + 0xe0) + uVar1 + local_24 + *(int *)(param_1 + 0x214)) = 0;
            }
            iVar2 = local_10 / 1 + (*(uint *)(param_1 + 0xe8) & 0xffffff);
            if (*(short *)(*(int *)(param_1 + 0x214) + iVar2) != -1) {
              *(undefined2 *)(*(int *)(param_1 + 0x214) + iVar2) = 0;
            }
            local_2c = local_2c + 1;
          }
        }
      }
      FUN_00414910(local_30);
    }
  }
  else {
    uVar5 = *(uint *)(param_1 + 0xe4) >> 0x18;
    for (local_30 = 0; local_30 < param_3; local_30 = local_30 + 2) {
      if ((*(uint *)(param_1 + 0xe8) & 0xffffff) == 0) {
        for (local_10 = 0; local_10 < *(uint *)(param_1 + 0xd4); local_10 = local_10 + 2) {
          if ((*(char *)(*(int *)(param_1 + 0x214) + local_10 + *(int *)(param_1 + 0xdc)) ==
               *(char *)(param_2 + local_30)) &&
             (*(char *)(*(int *)(param_1 + 0x214) + local_10 + 1 + *(int *)(param_1 + 0xdc)) ==
              *(char *)(param_2 + local_30 + 1))) {
            uVar3 = local_10 / uVar1;
            for (local_24 = 0; local_24 < uVar1; local_24 = local_24 + 1) {
              *(undefined1 *)
               (*(int *)(param_1 + 0xdc) + uVar3 * uVar1 + local_24 + *(int *)(param_1 + 0x214)) = 0
              ;
            }
            if (uVar5 == 0) {
              if (*(char *)(*(int *)(param_1 + 0x214) +
                           (*(uint *)(param_1 + 0xe4) & 0xffffff) + uVar3) != '\0') {
                *param_4 = 1;
              }
              *(undefined1 *)(uVar3 + *(int *)(param_1 + 0xe4) + *(int *)(param_1 + 0x214)) = 0;
            }
            else {
              for (local_24 = 0; local_24 < uVar5; local_24 = local_24 + 1) {
                if (*(char *)(*(int *)(param_1 + 0x214) +
                             (*(uint *)(param_1 + 0xe4) & 0xffffff) + uVar3 * uVar5 + local_24) !=
                    '\0') {
                  *param_4 = 1;
                }
                *(undefined1 *)
                 ((*(uint *)(param_1 + 0xe4) & 0xffffff) + uVar3 * uVar5 + local_24 +
                 *(int *)(param_1 + 0x214)) = 0;
              }
            }
            local_2c = local_2c + 1;
          }
        }
        for (local_10 = 0; local_10 < *(uint *)(param_1 + 0xd8); local_10 = local_10 + 2) {
          if ((*(char *)(*(int *)(param_1 + 0x214) + local_10 + *(int *)(param_1 + 0xe0)) ==
               *(char *)(param_2 + local_30)) &&
             (*(char *)(*(int *)(param_1 + 0x214) + local_10 + 1 + *(int *)(param_1 + 0xe0)) ==
              *(char *)(param_2 + local_30 + 1))) {
            uVar3 = local_10 / uVar6;
            for (local_24 = 0; local_24 < uVar6; local_24 = local_24 + 1) {
              *(undefined1 *)
               (*(int *)(param_1 + 0xe0) + uVar3 * uVar6 + local_24 + *(int *)(param_1 + 0x214)) = 0
              ;
            }
            if (uVar5 == 0) {
              if (*(char *)(*(int *)(param_1 + 0x214) +
                           (*(uint *)(param_1 + 0xe4) & 0xffffff) + uVar3) != '\0') {
                *param_4 = 1;
              }
              *(undefined1 *)(uVar3 + *(int *)(param_1 + 0xe4) + *(int *)(param_1 + 0x214)) = 0;
            }
            else {
              for (local_24 = 0; local_24 < uVar5; local_24 = local_24 + 1) {
                if (*(char *)(*(int *)(param_1 + 0x214) +
                             (*(uint *)(param_1 + 0xe4) & 0xffffff) + uVar3 * uVar5 + local_24) !=
                    '\0') {
                  *param_4 = 1;
                }
                *(undefined1 *)
                 ((*(uint *)(param_1 + 0xe4) & 0xffffff) + uVar3 * uVar5 + local_24 +
                 *(int *)(param_1 + 0x214)) = 0;
              }
            }
            local_2c = local_2c + 1;
          }
        }
      }
      else {
        for (local_10 = 0; local_10 < *(uint *)(param_1 + 0xd4); local_10 = local_10 + 2) {
          if ((*(char *)(*(int *)(param_1 + 0x214) + local_10 + *(int *)(param_1 + 0xdc)) ==
               *(char *)(param_2 + local_30)) &&
             (*(char *)(*(int *)(param_1 + 0x214) + local_10 + 1 + *(int *)(param_1 + 0xdc)) ==
              *(char *)(param_2 + local_30 + 1))) {
            if (*(int *)(param_1 + 0xec) != 0) {
              for (local_24 = 0; local_24 < *(uint *)(param_1 + 0xec); local_24 = local_24 + 1) {
                *(undefined1 *)
                 (*(int *)(param_1 + 0x214) +
                 local_10 / uVar1 + *(int *)(param_1 + 0x148 + local_24 * 4)) = 0;
              }
            }
            if (*(int *)(param_1 + 0xf0) != 0) {
              *(undefined1 *)
               (*(int *)(param_1 + 0x214) + local_10 / uVar1 + *(int *)(param_1 + 0xf0)) = 0;
            }
            if (uVar5 == 0) {
              iVar2 = local_10 / uVar1 + (*(uint *)(param_1 + 0xe4) & 0xffffff);
              iVar4 = local_10 / uVar1 + (*(uint *)(param_1 + 0xe8) & 0xffffff);
              if ((*(char *)(*(int *)(param_1 + 0x214) + iVar2) != '\0') ||
                 (*(char *)(*(int *)(param_1 + 0x214) + iVar4) != '\0')) {
                *param_4 = 1;
              }
              *(undefined1 *)(*(int *)(param_1 + 0x214) + iVar2) = 0;
              if (*(char *)(*(int *)(param_1 + 0x214) + iVar4) != -1) {
                *(undefined1 *)(*(int *)(param_1 + 0x214) + iVar4) = 0;
              }
            }
            else {
              uVar3 = local_10 / uVar1;
              for (local_24 = 0; local_24 < uVar5; local_24 = local_24 + 1) {
                if (*(char *)(*(int *)(param_1 + 0x214) +
                             (*(uint *)(param_1 + 0xe4) & 0xffffff) + uVar3 * uVar5 + local_24) !=
                    '\0') {
                  *param_4 = 1;
                }
                *(undefined1 *)
                 ((*(uint *)(param_1 + 0xe4) & 0xffffff) + uVar3 * uVar5 + local_24 +
                 *(int *)(param_1 + 0x214)) = 0;
              }
              for (local_24 = 0; local_24 < uVar5; local_24 = local_24 + 1) {
                if (*(char *)(*(int *)(param_1 + 0x214) +
                             (*(uint *)(param_1 + 0xe8) & 0xffffff) + uVar3 * uVar5 + local_24) !=
                    '\0') {
                  *param_4 = 1;
                }
                *(undefined1 *)
                 ((*(uint *)(param_1 + 0xe8) & 0xffffff) + uVar3 * uVar5 + local_24 +
                 *(int *)(param_1 + 0x214)) = 0;
              }
            }
            for (local_24 = 0; local_24 < uVar1; local_24 = local_24 + 1) {
              *(undefined1 *)
               (*(int *)(param_1 + 0xdc) + (local_10 / uVar1) * uVar1 + local_24 +
               *(int *)(param_1 + 0x214)) = 0;
            }
            local_2c = local_2c + 1;
          }
        }
        for (local_10 = 0; local_10 < *(uint *)(param_1 + 0xd8); local_10 = local_10 + 2) {
          if ((*(char *)(*(int *)(param_1 + 0x214) + local_10 + *(int *)(param_1 + 0xe0)) ==
               *(char *)(param_2 + local_30)) &&
             (*(char *)(*(int *)(param_1 + 0x214) + local_10 + 1 + *(int *)(param_1 + 0xe0)) ==
              *(char *)(param_2 + local_30 + 1))) {
            if (*(int *)(param_1 + 0xec) != 0) {
              for (local_24 = 0; local_24 < *(uint *)(param_1 + 0xec); local_24 = local_24 + 1) {
                *(undefined1 *)
                 (*(int *)(param_1 + 0x214) +
                 local_10 / uVar6 + *(int *)(param_1 + 0x148 + local_24 * 4)) = 0;
              }
            }
            if (*(int *)(param_1 + 0xf0) != 0) {
              *(undefined1 *)
               (*(int *)(param_1 + 0x214) + local_10 / uVar6 + *(int *)(param_1 + 0xf0)) = 0;
            }
            if (uVar5 == 0) {
              iVar2 = local_10 / uVar6 + (*(uint *)(param_1 + 0xe4) & 0xffffff);
              iVar4 = local_10 / uVar6 + (*(uint *)(param_1 + 0xe8) & 0xffffff);
              if ((*(char *)(*(int *)(param_1 + 0x214) + iVar2) != '\0') ||
                 (*(char *)(*(int *)(param_1 + 0x214) + iVar4) != '\0')) {
                *param_4 = 1;
              }
              *(undefined1 *)(*(int *)(param_1 + 0x214) + iVar2) = 0;
              if (*(char *)(*(int *)(param_1 + 0x214) + iVar4) != -1) {
                *(undefined1 *)(*(int *)(param_1 + 0x214) + iVar4) = 0;
              }
            }
            else {
              uVar3 = local_10 / uVar6;
              for (local_24 = 0; local_24 < uVar5; local_24 = local_24 + 1) {
                if (*(char *)(*(int *)(param_1 + 0x214) +
                             (*(uint *)(param_1 + 0xe4) & 0xffffff) + uVar3 * uVar5 + local_24) !=
                    '\0') {
                  *param_4 = 1;
                }
                *(undefined1 *)
                 ((*(uint *)(param_1 + 0xe4) & 0xffffff) + uVar3 * uVar5 + local_24 +
                 *(int *)(param_1 + 0x214)) = 0;
              }
              for (local_24 = 0; local_24 < uVar5; local_24 = local_24 + 1) {
                if (*(char *)(*(int *)(param_1 + 0x214) +
                             (*(uint *)(param_1 + 0xe8) & 0xffffff) + uVar3 * uVar5 + local_24) !=
                    '\0') {
                  *param_4 = 1;
                }
                *(undefined1 *)
                 ((*(uint *)(param_1 + 0xe8) & 0xffffff) + uVar3 * uVar5 + local_24 +
                 *(int *)(param_1 + 0x214)) = 0;
              }
            }
            for (local_24 = 0; local_24 < uVar6; local_24 = local_24 + 1) {
              *(undefined1 *)
               (*(int *)(param_1 + 0xe0) + (local_10 / uVar6) * uVar6 + local_24 +
               *(int *)(param_1 + 0x214)) = 0;
            }
            local_2c = local_2c + 1;
          }
        }
      }
      FUN_00414910(local_30);
    }
  }
  return local_2c;
}

