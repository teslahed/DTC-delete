
undefined4 FUN_00409e30(undefined4 param_1,undefined4 param_2)

{
  undefined4 uVar1;
  undefined4 uVar2;
  undefined4 uVar3;
  CFtpConnection *this;
  char *pcVar4;
  LPCSTR lpFileName;
  int *piVar5;
  int *unaff_FS_OFFSET;
  LPOFSTRUCT lpReOpenBuff;
  undefined4 uVar6;
  UINT uStyle;
  undefined4 uVar7;
  int local_10;
  undefined1 *puStack_c;
  int local_8;
  
  puStack_c = &LAB_00639aaf;
  local_10 = *unaff_FS_OFFSET;
  *unaff_FS_OFFSET = (int)&local_10;
  local_8 = 1;
  FUN_0060097d(&DAT_00652f3c,0,0,0,0,0);
  local_8._1_3_ = (uint3)((uint)local_8 >> 8);
  local_8._0_1_ = 3;
  CStringT<>();
  local_8._0_1_ = 4;
  CStringT<>();
  local_8._0_1_ = 5;
  uVar7 = 1;
  uVar6 = 0x15;
  uVar1 = FUN_004015c0(0x15,1);
  uVar2 = FUN_004015c0(uVar1);
  uVar3 = FUN_004015c0(uVar2);
  this = (CFtpConnection *)GetFtpConnection(uVar3,uVar2,uVar1,uVar6,uVar7);
  pcVar4 = (char *)FUN_004015c0();
  CFtpConnection::SetCurrentDirectoryA(this,pcVar4);
  uStyle = 2;
  lpReOpenBuff = (LPOFSTRUCT)&DAT_40000000;
  lpFileName = (LPCSTR)FUN_004015c0(0x40000000,2,1);
  piVar5 = (int *)OpenFile(lpFileName,lpReOpenBuff,uStyle);
  (**(code **)(*piVar5 + 0x38))(param_1,param_2);
  (**(code **)(*piVar5 + 0x4c))();
  (**(code **)(*(int *)this + 0xc))();
  FUN_00600feb();
  local_8._0_1_ = 4;
  FUN_00401320();
  local_8._0_1_ = 3;
  FUN_00401320();
  local_8._0_1_ = 1;
  FUN_00601127();
  local_8 = (uint)local_8._1_3_ << 8;
  FUN_00401320();
  local_8 = 0xffffffff;
  FUN_00401320();
  *unaff_FS_OFFSET = local_10;
  return 1;
}

