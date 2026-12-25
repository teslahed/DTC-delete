
undefined4 FUN_00410e40(undefined4 param_1,ushort *param_2)

{
  int iVar1;
  undefined4 uVar2;
  char *pcVar3;
  ulong uVar4;
  
  iVar1 = FUN_004015a0();
  if (iVar1 == 7) {
    pcVar3 = (char *)FUN_00401580();
    if ((((*pcVar3 == 'P') || (*pcVar3 == 'C')) || (*pcVar3 == 'B')) || (*pcVar3 == 'U')) {
      uVar4 = _strtoul(pcVar3 + 1,(char **)0x0,0x10);
      *(char *)param_2 = (char)(uVar4 >> 0x10);
      uVar4 = _strtoul(pcVar3 + 1,(char **)0x0,0x10);
      *(char *)((int)param_2 + 1) = (char)(uVar4 >> 8);
      uVar4 = _strtoul(pcVar3 + 1,(char **)0x0,0x10);
      *(char *)(param_2 + 1) = (char)uVar4;
      if (*pcVar3 == 'P') {
        *param_2 = *param_2;
      }
      else if (*pcVar3 == 'C') {
        *param_2 = *param_2 | 0x40;
      }
      else if (*pcVar3 == 'B') {
        *param_2 = *param_2 | 0x80;
      }
      else {
        if (*pcVar3 != 'U') {
          FUN_00401320();
          return 0;
        }
        *param_2 = *param_2 | 0xc0;
      }
      FUN_00401320();
      uVar2 = 1;
    }
    else {
      CStringT<>();
      CStringT<>();
      CStringT<>();
      CStringT<>(&DAT_0065359c);
      FUN_0040e090(DAT_006d0d05);
      FUN_00401320();
      uVar2 = 0;
    }
  }
  else {
    CStringT<>();
    CStringT<>();
    CStringT<>();
    CStringT<>(&DAT_00653538);
    FUN_0040e090(DAT_006d0d05);
    FUN_00401320();
    uVar2 = 0;
  }
  return uVar2;
}

