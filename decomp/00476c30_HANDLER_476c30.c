
void __thiscall FUN_00476c30(undefined4 param_1,int param_2,int param_3)

{
  int iVar1;
  uint local_28;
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
  undefined1 local_19;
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
  local_24 = 0xe;
  local_23 = 0x74;
  local_22 = 0xff;
  local_21 = 0xff;
  local_20 = 0;
  local_1f = 0;
  local_1e = 1;
  local_1d = 1;
  local_1c = 1;
  local_1b = 1;
  local_1a = 1;
  local_19 = 3;
  local_10 = 1;
  local_f = 0x72;
  local_e = 0x80;
  local_d = 1;
  iVar1 = FUN_00411490(param_2,param_3,&local_24,4,0,&local_c,param_1);
  if (iVar1 == 1) {
    *(undefined1 *)(param_2 + local_c) = 0;
    *(undefined1 *)(param_2 + local_c + 1) = 0;
    local_11 = 1;
  }
  iVar1 = FUN_00411490(param_2,param_3,&local_20,8,0,&local_c,param_1);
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
  local_8 = 0;
  while( true ) {
    if (param_3 - 10U <= local_8) goto LAB_00476e26;
    if ((((*(char *)(param_2 + local_8) == '1') && (*(char *)(param_2 + local_8 + 1) == -0x45)) &&
        (*(char *)(param_2 + local_8 + 2) == '/')) &&
       (((*(char *)(param_2 + local_8 + 3) == -0x39 && (*(char *)(param_2 + local_8 + 4) == '-')) &&
        (*(char *)(param_2 + local_8 + 5) == -0x2d)))) break;
    local_8 = local_8 + 1;
  }
  for (local_28 = 0; local_28 < 0x22; local_28 = local_28 + 2) {
    *(undefined1 *)(param_2 + local_8 + local_28) = 0x12;
    *(undefined1 *)(param_2 + 1 + local_8 + local_28) = 0x7b;
  }
  *(undefined1 *)(param_2 + local_8 + 0x46) = 0xff;
  *(undefined1 *)(param_2 + local_8 + 0x47) = 0xff;
  *(undefined1 *)(param_2 + local_8 + 0x48) = 0;
  *(undefined1 *)(param_2 + local_8 + 0x49) = 0;
LAB_00476e26:
  for (local_8 = 0; local_8 < param_3 - 10U; local_8 = local_8 + 1) {
    if (((*(char *)(param_2 + local_8) == '1') && (*(char *)(param_2 + local_8 + 1) == -0x45)) &&
       ((*(char *)(param_2 + local_8 + 2) == '/' &&
        (((*(char *)(param_2 + local_8 + 3) == -0x39 && (*(char *)(param_2 + local_8 + 4) == '-'))
         && (*(char *)(param_2 + local_8 + 5) == -0x2d)))))) {
      for (local_28 = 0; local_28 < 0x28; local_28 = local_28 + 2) {
        *(undefined1 *)(param_2 + local_8 + local_28) = 0x12;
        *(undefined1 *)(param_2 + 1 + local_8 + local_28) = 0x7b;
      }
      local_11 = 1;
    }
  }
  __security_check_cookie(local_18 ^ (int)register0x00000010 - 4U);
  return;
}

