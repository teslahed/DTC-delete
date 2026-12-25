
undefined1 FUN_00477080(int param_1,int param_2)

{
  uint local_8;
  
  local_8 = 0;
  while( true ) {
    if (param_2 - 10U <= local_8) {
      return 0;
    }
    if ((((((*(char *)(param_1 + local_8) == '\x7f') && (*(char *)(param_1 + local_8 + 1) == -1)) &&
          (*(char *)(param_1 + local_8 + 2) == -0x80)) &&
         ((*(char *)(param_1 + local_8 + 3) == '\0' && (*(char *)(param_1 + local_8 + 4) == '\0'))))
        && ((*(char *)(param_1 + local_8 + 5) == '\0' &&
            ((*(char *)(param_1 + local_8 + 6) == '\x02' &&
             (*(char *)(param_1 + local_8 + 7) == -0x71)))))) &&
       ((*(char *)(param_1 + local_8 + 8) == '\x01' || (*(char *)(param_1 + local_8 + 8) == '\0'))))
    break;
    local_8 = local_8 + 1;
  }
  *(undefined1 *)(param_1 + local_8 + 6) = 0;
  *(undefined1 *)(param_1 + local_8 + 7) = 0;
  *(undefined1 *)(param_1 + local_8 + 8) = 0;
  return 1;
}

