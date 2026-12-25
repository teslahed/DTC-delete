
void FUN_00409080(int param_1,int param_2,uint param_3,undefined4 param_4,undefined2 param_5)

{
  char cVar1;
  int local_210;
  undefined1 local_20b;
  undefined2 local_20a;
  undefined1 auStack_208 [244];
  char local_114;
  undefined1 local_113 [3];
  undefined1 auStack_110 [244];
  uint local_1c;
  int local_18;
  int local_14;
  uint local_10;
  undefined4 local_8;
  
  local_1c = DAT_006c34ec ^ (uint)(auStack_110 + 0x10c);
  local_114 = '\0';
  _memset(local_113,0,0xf1);
  _memset(&local_20b,0,0xf1);
  local_20b = 0xf0;
  local_20a = param_5;
  cVar1 = FUN_00401a80();
  if (cVar1 == '\0') {
    local_10 = param_3 / 0xe8;
    local_14 = 0;
    local_210 = 0;
    FUN_004148e0();
    FUN_00414910();
    while (local_10 != 0) {
      for (local_8 = 0; local_8 < 0xe8; local_8 = local_8 + 1) {
        auStack_208[local_8] = *(undefined1 *)(param_1 + local_14);
        local_14 = local_14 + 1;
      }
      local_18 = FUN_00631120();
      if (local_18 != 0) {
        CStringT<>();
        CStringT<>();
        CStringT<>();
        CStringT<>(&DAT_00652d0c);
        FUN_0040e090(DAT_006d0d05);
        goto LAB_00409570;
      }
      if (local_114 != '\0') {
        CStringT<>();
        CStringT<>();
        CStringT<>();
        CStringT<>(&DAT_00652d40);
        FUN_0040e090(DAT_006d0d05);
        goto LAB_00409570;
      }
      for (local_8 = 0; local_8 < 0xe8; local_8 = local_8 + 1) {
        *(undefined1 *)(param_2 + local_210) = auStack_110[local_8];
        local_210 = local_210 + 1;
      }
      local_10 = local_10 - 1;
      FUN_00414910();
    }
    local_10 = param_3 % 0xe8;
    for (local_8 = 0; local_8 < local_10; local_8 = local_8 + 1) {
      auStack_208[local_8] = *(undefined1 *)(param_1 + local_14);
      local_14 = local_14 + 1;
    }
    local_18 = FUN_00631120();
    if (local_18 == 0) {
      if (local_114 == '\0') {
        for (local_8 = 0; local_8 < local_10; local_8 = local_8 + 1) {
          *(undefined1 *)(param_2 + local_210) = auStack_110[local_8];
          local_210 = local_210 + 1;
        }
        FUN_00414910();
        cVar1 = FUN_00401b50();
        if (cVar1 != '\0') {
          CStringT<>();
          CStringT<>();
          CStringT<>();
          CStringT<>(&DAT_00652de4);
          FUN_0040e090(DAT_006d0d05);
        }
      }
      else {
        CStringT<>();
        CStringT<>();
        CStringT<>();
        CStringT<>(&DAT_00652db0);
        FUN_0040e090(DAT_006d0d05);
      }
    }
    else {
      CStringT<>();
      CStringT<>();
      CStringT<>();
      CStringT<>(&DAT_00652d7c);
      FUN_0040e090(DAT_006d0d05);
    }
  }
  else {
    CStringT<>();
    CStringT<>();
    CStringT<>();
    CStringT<>();
    FUN_0040e090();
  }
LAB_00409570:
  __security_check_cookie(local_1c ^ (uint)(auStack_110 + 0x10c));
  return;
}

