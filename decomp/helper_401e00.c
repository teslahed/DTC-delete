
undefined4
FUN_00401e00(int param_1,char *param_2,undefined4 param_3,int param_4,int param_5,byte param_6,
            byte param_7)

{
  int iVar1;
  undefined4 uVar2;
  undefined1 local_c [4];
  int local_8;
  
  *(byte *)(param_1 + 1) = param_7 + 2;
  for (local_8 = 0; local_8 < (int)(uint)param_7; local_8 = local_8 + 1) {
    *(undefined1 *)(param_1 + local_8 + 4) = *(undefined1 *)(param_5 + local_8);
  }
  iVar1 = FUN_00631120(param_3,&DAT_006529f0,0,param_1,*(byte *)(param_1 + 1) + 2,param_2,0xf2,
                       local_c);
  if (iVar1 == 0) {
    if (*param_2 == '\0') {
      for (local_8 = 0; local_8 < (int)(uint)param_6; local_8 = local_8 + 1) {
        *(char *)(param_4 + local_8) = param_2[local_8 + 4];
      }
      uVar2 = 1;
    }
    else {
      (*DAT_00652544)(0,"Lisence error.","ERROR",0x10);
      uVar2 = 0;
    }
  }
  else {
    (*DAT_00652544)(0,"Error of dongle.","ERROR",0x10);
    uVar2 = 0;
  }
  return uVar2;
}

