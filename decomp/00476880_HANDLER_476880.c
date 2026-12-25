
void __thiscall FUN_00476880(undefined4 param_1,int param_2,int param_3)

{
  int iVar1;
  uint local_44;
  undefined1 local_40;
  undefined1 local_3f;
  undefined1 local_3e;
  undefined1 local_3d;
  undefined1 local_3c;
  undefined1 local_3b;
  undefined1 local_3a;
  undefined1 local_39;
  undefined1 local_38;
  undefined1 local_37;
  undefined1 local_36;
  undefined1 local_35;
  undefined1 local_34;
  undefined1 local_33;
  undefined1 local_32;
  undefined1 local_31;
  undefined1 local_30;
  undefined1 local_2f;
  undefined1 local_2e;
  undefined1 local_2d;
  undefined1 local_2c;
  undefined1 local_2b;
  undefined1 local_2a;
  undefined1 local_29;
  undefined1 local_28;
  undefined1 local_27;
  undefined1 local_26;
  undefined1 local_25;
  undefined1 local_24;
  undefined1 local_23;
  undefined1 local_22;
  undefined1 local_21;
  undefined1 local_20;
  undefined1 local_1f;
  undefined1 local_1e;
  undefined1 local_1d;
  undefined1 local_1c;
  undefined1 local_1b;
  undefined1 local_1a;
  uint local_18;
  undefined1 local_11;
  undefined1 local_10;
  undefined1 local_f;
  undefined1 local_e;
  undefined1 local_d;
  int local_c;
  undefined4 local_8;
  
  local_18 = DAT_006c34ec ^ (int)register0x00000010 - 4U;
  local_11 = 0;
  local_40 = 0xe;
  local_3f = 0x74;
  local_3e = 0xff;
  local_3d = 0xff;
  local_34 = 0;
  local_33 = 0;
  local_32 = 1;
  local_31 = 1;
  local_30 = 1;
  local_2f = 1;
  local_2e = 1;
  local_2d = 3;
  local_10 = 1;
  local_f = 0x72;
  local_e = 0x80;
  local_d = 1;
  local_2c = 1;
  local_2b = 1;
  local_2a = 1;
  local_29 = 0;
  local_28 = 1;
  local_27 = 0;
  local_26 = 1;
  local_25 = 0;
  local_24 = 1;
  local_23 = 0;
  local_22 = 1;
  local_21 = 1;
  local_20 = 1;
  local_1f = 0;
  local_1e = 1;
  local_1d = 1;
  local_1c = 1;
  local_1b = 1;
  local_1a = 2;
  local_3c = 0;
  local_3b = 1;
  local_3a = 1;
  local_39 = 1;
  local_38 = 1;
  local_37 = 2;
  local_36 = 1;
  local_35 = 0;
  iVar1 = FUN_00411490(param_2,param_3,&local_40,4,0,&local_c,param_1);
  if (iVar1 == 1) {
    *(undefined1 *)(param_2 + local_c) = 0;
    *(undefined1 *)(param_2 + local_c + 1) = 0;
    local_11 = 1;
  }
  iVar1 = FUN_00411490(param_2,param_3,&local_34,8,0,&local_c,param_1);
  if (iVar1 == 1) {
    *(undefined1 *)(param_2 + local_c + 4) = 0;
    *(undefined1 *)(param_2 + local_c + 5) = 0;
    local_11 = 1;
  }
  iVar1 = FUN_00411490(param_2,param_3,&local_10,4,0,&local_c,param_1);
  if (iVar1 == 1) {
    *(undefined1 *)(param_2 + local_c) = 0x7f;
    *(undefined1 *)(param_2 + local_c + 1) = 0xff;
    local_11 = 1;
  }
  iVar1 = FUN_00411490(param_2,param_3,&local_2c,0x13,0,&local_c,param_1);
  if (iVar1 == 1) {
    _memset((void *)(param_2 + local_c),0,0x13);
  }
  iVar1 = FUN_00411490(param_2,param_3,&local_3c,8,0,&local_c);
  if (iVar1 == 1) {
    _memset((void *)(param_2 + local_c),0,0x13);
  }
  local_8 = 0;
  while( true ) {
    if (param_3 - 10U <= local_8) goto LAB_00476b4a;
    if ((((*(char *)(param_2 + local_8) == '1') && (*(char *)(param_2 + local_8 + 1) == -0x45)) &&
        (*(char *)(param_2 + local_8 + 2) == '/')) &&
       (((*(char *)(param_2 + local_8 + 3) == -0x39 && (*(char *)(param_2 + local_8 + 4) == '-')) &&
        (*(char *)(param_2 + local_8 + 5) == -0x2d)))) break;
    local_8 = local_8 + 1;
  }
  for (local_44 = 0; local_44 < 0x22; local_44 = local_44 + 2) {
    *(undefined1 *)(param_2 + local_8 + local_44) = 0x12;
    *(undefined1 *)(param_2 + 1 + local_8 + local_44) = 0x7b;
  }
  *(undefined1 *)(param_2 + local_8 + 0x46) = 0xff;
  *(undefined1 *)(param_2 + local_8 + 0x47) = 0xff;
  *(undefined1 *)(param_2 + local_8 + 0x48) = 0;
  *(undefined1 *)(param_2 + local_8 + 0x49) = 0;
LAB_00476b4a:
  for (local_8 = 0; local_8 < param_3 - 10U; local_8 = local_8 + 1) {
    if (((*(char *)(param_2 + local_8) == '1') && (*(char *)(param_2 + local_8 + 1) == -0x45)) &&
       ((*(char *)(param_2 + local_8 + 2) == '/' &&
        (((*(char *)(param_2 + local_8 + 3) == -0x39 && (*(char *)(param_2 + local_8 + 4) == '-'))
         && (*(char *)(param_2 + local_8 + 5) == -0x2d)))))) {
      for (local_44 = 0; local_44 < 0x28; local_44 = local_44 + 2) {
        *(undefined1 *)(param_2 + local_8 + local_44) = 0x12;
        *(undefined1 *)(param_2 + 1 + local_8 + local_44) = 0x7b;
      }
      local_11 = 1;
    }
  }
  __security_check_cookie(local_18 ^ (int)register0x00000010 - 4U);
  return;
}

