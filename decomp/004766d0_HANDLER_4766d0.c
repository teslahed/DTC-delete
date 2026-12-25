
undefined1 FUN_004766d0(int param_1,int param_2)

{
  uint local_10;
  uint local_8;
  
  local_8 = 0;
  while( true ) {
    if (param_2 - 10U <= local_8) {
      return 0;
    }
    if (((((*(char *)(param_1 + local_8) == '\x01') && (*(char *)(param_1 + local_8 + 1) == -0x53))
         && (*(char *)(param_1 + local_8 + 2) == '\x7f')) &&
        ((*(char *)(param_1 + local_8 + 3) == -1 && (*(char *)(param_1 + local_8 + 4) == -0x80))))
       && ((*(char *)(param_1 + local_8 + 5) == '\0' &&
           ((*(char *)(param_1 + local_8 + 6) == '\x01' ||
            (*(char *)(param_1 + local_8 + 6) == '\0')))))) break;
    local_8 = local_8 + 1;
  }
  for (local_10 = 0; local_10 < 10; local_10 = local_10 + 1) {
    *(undefined1 *)(param_1 + local_8 + 6 + local_10) = 0;
  }
  return 1;
}

