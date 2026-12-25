
undefined1 FUN_00476f00(int param_1,int param_2)

{
  uint local_10;
  undefined1 local_9;
  uint local_8;
  
  local_9 = 0;
  for (local_8 = 0; local_8 < param_2 - 10U; local_8 = local_8 + 1) {
    if ((((*(char *)(param_1 + local_8) == '1') && (*(char *)(param_1 + local_8 + 1) == -0x45)) &&
        (*(char *)(param_1 + local_8 + 2) == '/')) &&
       (((*(char *)(param_1 + local_8 + 3) == -0x39 && (*(char *)(param_1 + local_8 + 4) == '-')) &&
        (*(char *)(param_1 + local_8 + 5) == -0x2d)))) {
      for (local_10 = 0; local_10 < 0x22; local_10 = local_10 + 2) {
        *(undefined1 *)(param_1 + local_8 + local_10) = 0x12;
        *(undefined1 *)(param_1 + 1 + local_8 + local_10) = 0x7b;
      }
      local_9 = 1;
    }
  }
  return local_9;
}

