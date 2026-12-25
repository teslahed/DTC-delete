
int __thiscall FUN_00510580(CWnd *param_1,int param_2,int param_3,uint param_4,int param_5)

{
  uint uVar1;
  int iVar2;
  int iVar3;
  char *pcVar4;
  uint local_2c;
  uint local_28;
  int local_20;
  uint local_1c;
  uint local_14;
  uint local_10;
  int local_c;
  uint local_8;
  
  local_c = 0;
  FUN_004148e0(0,param_4);
  for (local_28 = 0; local_28 < *(uint *)(param_5 + 0xcc); local_28 = local_28 + 1) {
    for (local_2c = 0; local_2c < param_4; local_2c = local_2c + 2) {
      for (local_14 = *(uint *)(param_5 + 0x78 + local_28 * 4);
          local_14 < *(uint *)(param_5 + 0xa0 + local_28 * 4); local_14 = local_14 + 2) {
        if ((*(char *)(param_2 + local_14) == *(char *)(param_3 + local_2c + 1)) &&
           (*(char *)(param_2 + local_14 + 1) == *(char *)(param_3 + local_2c))) {
          iVar2 = *(int *)(param_5 + 0x78 + local_28 * 4);
          for (local_10 = 0; local_10 < *(uint *)(param_5 + 200); local_10 = local_10 + 1) {
            iVar3 = *(int *)(param_5 + 0x28 + local_10 * 4);
            local_8 = *(uint *)(param_5 + 0x50 + local_10 * 4);
            for (local_1c = 0; local_1c < *(uint *)(param_5 + 0x28 + local_10 * 4);
                local_1c = local_1c + 1) {
              *(undefined1 *)
               (param_2 +
               *(int *)(param_5 + local_10 * 4) + (local_14 - iVar2 >> 1) * iVar3 + local_1c) =
                   (undefined1)local_8;
              local_8 = local_8 >> 8;
            }
          }
          local_c = local_c + 1;
        }
      }
      FUN_00414910(local_2c);
    }
  }
  local_20 = 0;
  uVar1 = *(int *)(param_2 + 0x16 + *(int *)(param_1 + 0xf8c)) + -0xe + *(int *)(param_1 + 0xf8c);
  if (uVar1 < *(uint *)(param_1 + 0xeb4)) {
    for (local_14 = *(int *)(param_1 + 0xf8c) + 0x40; local_14 < uVar1; local_14 = local_14 + 1) {
      local_20 = (uint)*(byte *)(param_2 + local_14) + local_20;
    }
    *(int *)(param_2 + 2 + *(int *)(param_1 + 0xf8c)) = local_20;
    pcVar4 = "CHECKSUM OK";
    CWnd::GetDlgItem(param_1,0x3f6);
    FUN_005fe755(pcVar4);
    *(undefined4 *)(param_1 + 0xea4) = 0xc800;
  }
  else {
    pcVar4 = "UNKNOWN CHECKSUM";
    CWnd::GetDlgItem(param_1,0x3f6);
    FUN_005fe755(pcVar4);
    *(undefined4 *)(param_1 + 0xea4) = 0xff;
  }
  return local_c;
}

