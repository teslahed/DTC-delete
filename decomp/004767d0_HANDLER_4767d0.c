
undefined1 FUN_004767d0(int param_1,int param_2)

{
  uint local_8;
  
  local_8 = 0;
  while( true ) {
    if (param_2 - 10U <= local_8) {
      return 0;
    }
    if ((((*(char *)(param_1 + local_8) == '\0') && (*(char *)(param_1 + local_8 + 1) == '\x01')) &&
        (*(char *)(param_1 + local_8 + 2) == '\x01')) &&
       (((*(char *)(param_1 + local_8 + 3) == '\x01' && (*(char *)(param_1 + local_8 + 4) == '\x01')
         ) && ((*(char *)(param_1 + local_8 + 5) == '\x01' &&
               (*(char *)(param_1 + local_8 + 6) == '\x02')))))) break;
    local_8 = local_8 + 1;
  }
  *(undefined1 *)(param_1 + local_8 + 4) = 0;
  return 1;
}

