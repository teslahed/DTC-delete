
void __thiscall FUN_0045dd90(CWnd *param_1,int *param_2,int param_3,ushort param_4)

{
  undefined4 uVar1;
  int *unaff_FS_OFFSET;
  uint local_28;
  undefined4 local_24;
  uint local_1c;
  uint local_14;
  int local_10;
  undefined1 *puStack_c;
  int local_8;
  
  local_8 = 0xffffffff;
  puStack_c = &LAB_0063d5d5;
  local_10 = *unaff_FS_OFFSET;
  *unaff_FS_OFFSET = (int)&local_10;
  CStringT<>();
  local_8 = 0;
  if ((*(int *)(param_1 + 0xf4) != 0) && (param_1[0x14c] == (CWnd)0x0)) {
    for (local_28 = 0; local_28 < param_4; local_28 = local_28 + 2) {
      for (local_14 = *(uint *)(param_1 + 0xf4); local_14 < *(uint *)(param_1 + 0xf8);
          local_14 = local_14 + *(int *)(param_1 + 0xfc)) {
        if ((((((*(char *)(*(int *)(param_1 + 0x114) + local_14) ==
                 *(char *)(param_3 + local_28 + 1)) &&
               (*(char *)(*(int *)(param_1 + 0x114) + 1 + local_14) == *(char *)(param_3 + local_28)
               )) || ((*(char *)(*(int *)(param_1 + 0x114) + 2 + local_14) ==
                       *(char *)(param_3 + local_28 + 1) &&
                      (*(char *)(*(int *)(param_1 + 0x114) + 3 + local_14) ==
                       *(char *)(param_3 + local_28))))) ||
             ((*(char *)(*(int *)(param_1 + 0x114) + 4 + local_14) ==
               *(char *)(param_3 + local_28 + 1) &&
              (*(char *)(*(int *)(param_1 + 0x114) + 5 + local_14) == *(char *)(param_3 + local_28))
              ))) || ((*(char *)(*(int *)(param_1 + 0x114) + 6 + local_14) ==
                       *(char *)(param_3 + local_28 + 1) &&
                      (*(char *)(*(int *)(param_1 + 0x114) + 7 + local_14) ==
                       *(char *)(param_3 + local_28))))) ||
           (((*(char *)(*(int *)(param_1 + 0x114) + 8 + local_14) ==
              *(char *)(param_3 + local_28 + 1) &&
             (*(char *)(*(int *)(param_1 + 0x114) + 9 + local_14) == *(char *)(param_3 + local_28)))
            || ((*(char *)(*(int *)(param_1 + 0x114) + 10 + local_14) ==
                 *(char *)(param_3 + local_28 + 1) &&
                (*(char *)(*(int *)(param_1 + 0x114) + 0xb + local_14) ==
                 *(char *)(param_3 + local_28))))))) {
          if (((*(char *)(*(int *)(param_1 + 0x114) + local_14) == ' ') &&
              (*(char *)(*(int *)(param_1 + 0x114) + 1 + local_14) == '\x04')) ||
             ((*(char *)(*(int *)(param_1 + 0x114) + local_14) == '0' &&
              (*(char *)(*(int *)(param_1 + 0x114) + 1 + local_14) == '\x04')))) {
            local_1c = 4;
          }
          else {
            local_1c = 0;
          }
          for (; local_1c < *(uint *)(param_1 + 0xfc); local_1c = local_1c + 1) {
            *(undefined1 *)(local_14 + local_1c + *(int *)(param_1 + 0x114)) = 0;
          }
          *param_2 = *param_2 + 1;
        }
      }
    }
  }
  if ((*(int *)(param_1 + 0xf4) != 0) && (param_1[0x14c] == (CWnd)0x1)) {
    for (local_28 = 0; local_28 < param_4; local_28 = local_28 + 2) {
      for (local_14 = *(uint *)(param_1 + 0xf4); local_14 < *(uint *)(param_1 + 0xf8);
          local_14 = local_14 + *(int *)(param_1 + 0xfc)) {
        if (((((*(char *)(*(int *)(param_1 + 0x114) + local_14) == *(char *)(param_3 + local_28)) &&
              (*(char *)(*(int *)(param_1 + 0x114) + 1 + local_14) ==
               *(char *)(param_3 + local_28 + 1))) ||
             ((*(char *)(*(int *)(param_1 + 0x114) + 2 + local_14) == *(char *)(param_3 + local_28)
              && (*(char *)(*(int *)(param_1 + 0x114) + 3 + local_14) ==
                  *(char *)(param_3 + local_28 + 1))))) ||
            (((*(char *)(*(int *)(param_1 + 0x114) + 4 + local_14) == *(char *)(param_3 + local_28)
              && (*(char *)(*(int *)(param_1 + 0x114) + 5 + local_14) ==
                  *(char *)(param_3 + local_28 + 1))) ||
             ((*(char *)(*(int *)(param_1 + 0x114) + 6 + local_14) == *(char *)(param_3 + local_28)
              && (*(char *)(*(int *)(param_1 + 0x114) + 7 + local_14) ==
                  *(char *)(param_3 + local_28 + 1))))))) ||
           (((*(char *)(*(int *)(param_1 + 0x114) + 8 + local_14) == *(char *)(param_3 + local_28)
             && (*(char *)(*(int *)(param_1 + 0x114) + 9 + local_14) ==
                 *(char *)(param_3 + local_28 + 1))) ||
            ((*(char *)(*(int *)(param_1 + 0x114) + 10 + local_14) == *(char *)(param_3 + local_28)
             && (*(char *)(*(int *)(param_1 + 0x114) + 0xb + local_14) ==
                 *(char *)(param_3 + local_28 + 1))))))) {
          if (((*(char *)(*(int *)(param_1 + 0x114) + local_14) == '\x04') &&
              (*(char *)(*(int *)(param_1 + 0x114) + 1 + local_14) == ' ')) ||
             ((*(char *)(*(int *)(param_1 + 0x114) + local_14) == '\x04' &&
              (*(char *)(*(int *)(param_1 + 0x114) + 1 + local_14) == '0')))) {
            local_1c = 4;
          }
          else {
            local_1c = 0;
          }
          for (; local_1c < *(uint *)(param_1 + 0xfc); local_1c = local_1c + 1) {
            *(undefined1 *)(local_14 + local_1c + *(int *)(param_1 + 0x114)) = 0;
          }
          *param_2 = *param_2 + 1;
        }
      }
    }
  }
  if (0 < *param_2) {
    if (param_1[0x14c] == (CWnd)0x0) {
      FUN_0040e580();
      *(undefined4 *)(*(int *)(param_1 + 0x114) + 0x40304) = local_24;
    }
    else {
      FUN_0040f230();
      uVar1 = FUN_0040ec90();
      *(undefined4 *)(*(int *)(param_1 + 0x114) + 0x400a4) = uVar1;
    }
    CWnd::GetDlgItem(param_1,0x3f6);
    FUN_005fe755();
    *(undefined4 *)(param_1 + 0xb0) = 0xc800;
    CWnd::GetDlgItem(param_1,0x3fa);
    FUN_005fe755();
    *(undefined4 *)(param_1 + 0xb4) = 0xff;
    CStringT<>();
    local_8._0_1_ = 1;
    CStringT<>(&DAT_0065f2dc);
    local_8 = (uint)local_8._1_3_ << 8;
    FUN_00401d50(DAT_006d0d05);
    CStringT<>();
    local_8._0_1_ = 2;
    CStringT<>();
    local_8._0_1_ = 3;
    CStringT<>();
    local_8._0_1_ = 4;
    CStringT<>(&DAT_0065f31c);
    local_8 = (uint)local_8._1_3_ << 8;
    FUN_0040e090(DAT_006d0d05);
  }
  FUN_0042ffc0();
  local_8 = 0xffffffff;
  FUN_00401320();
  *unaff_FS_OFFSET = local_10;
  return;
}

