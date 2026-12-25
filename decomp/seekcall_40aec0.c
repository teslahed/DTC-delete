
uint FUN_0040aec0(int *param_1,undefined4 param_2,undefined4 param_3,char param_4)

{
  char cVar1;
  char *pcVar2;
  int iVar3;
  LPCSTR lpFileName;
  void *pvVar4;
  undefined4 uVar5;
  int *unaff_FS_OFFSET;
  LPOFSTRUCT lpReOpenBuff;
  UINT uStyle;
  ulong uVar6;
  uint uStack_18c;
  uint local_d8;
  CFtpFileFind local_d0 [35];
  undefined1 local_ad;
  int *local_ac;
  uint local_a8;
  CFtpConnection *local_38;
  uint local_34;
  undefined4 local_1c;
  void *local_18;
  undefined1 *local_14;
  int local_10;
  undefined1 *puStack_c;
  undefined4 local_8;
  
  puStack_c = &LAB_00639c4f;
  local_10 = *unaff_FS_OFFSET;
  uStack_18c = DAT_006c34ec ^ (int)register0x00000010 - 4U;
  local_14 = (undefined1 *)&uStack_18c;
  *unaff_FS_OFFSET = (int)&local_10;
  local_8 = 1;
  FUN_0060097d();
  local_8._1_3_ = (uint3)((uint)local_8 >> 8);
  local_38 = (CFtpConnection *)0x0;
  local_8._0_1_ = 3;
  FUN_004015c0();
  FUN_004015c0();
  FUN_004015c0();
  local_38 = (CFtpConnection *)GetFtpConnection();
  pcVar2 = (char *)FUN_004015c0();
  CFtpConnection::SetCurrentDirectoryA(local_38,pcVar2);
  CFtpFileFind::CFtpFileFind(local_d0,local_38,1);
  local_8._0_1_ = 4;
  uVar6 = 0x80000000;
  pcVar2 = (char *)FUN_004015c0();
  iVar3 = CFtpFileFind::FindFile(local_d0,pcVar2,uVar6);
  local_ad = iVar3 != 0;
  if ((bool)local_ad) {
    CFtpFileFind::FindNextFileA(local_d0);
    local_a8 = FUN_0060254c();
    uStyle = 2;
    lpReOpenBuff = (LPOFSTRUCT)&DAT_80000000;
    lpFileName = (LPCSTR)FUN_004015c0();
    local_ac = (int *)OpenFile(lpFileName,lpReOpenBuff,uStyle);
    local_18 = operator_new(local_a8);
    pvVar4 = operator_new(local_a8);
    *param_1 = (int)pvVar4;
    local_1c = (**(code **)(*local_ac + 0x34))();
    (**(code **)(*local_ac + 0x4c))();
    (**(code **)(*(int *)local_38 + 0xc))();
    FUN_00600feb();
    local_8 = CONCAT31(local_8._1_3_,3);
    FID_conflict__CFtpFileFind(local_d0);
    local_8 = 2;
    if (param_4 == '\x01') {
      cVar1 = FUN_00409580(local_18);
      if (cVar1 == '\0') {
        uVar5 = (*DAT_006526e8)();
        CStringT<>(uVar5);
        local_8._0_1_ = 6;
        uVar5 = (*DAT_006526e8)(0x924413dc);
        CStringT<>(uVar5);
        local_8 = CONCAT31(local_8._1_3_,2);
        FUN_00401d50(DAT_006d0d05);
        local_a8 = 0;
      }
      else {
        uVar5 = (*DAT_006526e8)();
        CStringT<>(uVar5);
        local_8._0_1_ = 7;
        uVar5 = (*DAT_006526e8)(0xca75cb42);
        CStringT<>(uVar5);
        local_8 = CONCAT31(local_8._1_3_,2);
        FUN_00401d50(DAT_006d0d05);
      }
    }
    else if (param_4 == '\0') {
      cVar1 = FUN_00408fa0();
      if (cVar1 == '\0') {
        uVar5 = (*DAT_006526e8)();
        CStringT<>(uVar5);
        local_8._0_1_ = 8;
        uVar5 = (*DAT_006526e8)(0xa4176cb2);
        CStringT<>(uVar5);
        local_8 = CONCAT31(local_8._1_3_,2);
        FUN_00401d50(DAT_006d0d05);
        local_a8 = 0;
      }
      else {
        uVar5 = (*DAT_006526e8)();
        CStringT<>(uVar5);
        local_8._0_1_ = 9;
        uVar5 = (*DAT_006526e8)(0xff66caad);
        CStringT<>(uVar5);
        local_8 = CONCAT31(local_8._1_3_,2);
        FUN_00401d50(DAT_006d0d05);
      }
    }
    else {
      if (param_4 == '\x02') {
        for (local_34 = 0; local_34 < local_a8; local_34 = local_34 + 1) {
          *(undefined1 *)(*param_1 + local_34) = *(undefined1 *)((int)local_18 + local_34);
        }
        _free(local_18);
        local_d8 = local_a8;
        local_8._0_1_ = 1;
        FUN_00601127();
        local_8 = (uint)local_8._1_3_ << 8;
        FUN_00401320();
        local_8 = 0xffffffff;
        FUN_00401320();
        goto LAB_0040b593;
      }
      if ((param_4 == '\x03') && (cVar1 = FUN_00409080(local_18), cVar1 == '\0')) {
        uVar5 = (*DAT_006526e8)();
        CStringT<>(uVar5);
        local_8._0_1_ = 10;
        uVar5 = (*DAT_006526e8)(0xbdc610bc);
        CStringT<>(uVar5);
        local_8 = CONCAT31(local_8._1_3_,2);
        FUN_00401d50(DAT_006d0d05);
        local_a8 = 0;
      }
    }
    _free(local_18);
    local_d8 = local_a8;
    local_8._0_1_ = 1;
    FUN_00601127();
    local_8 = (uint)local_8._1_3_ << 8;
    FUN_00401320();
    local_8 = 0xffffffff;
    FUN_00401320();
  }
  else {
    (**(code **)(*(int *)local_38 + 0xc))();
    FUN_00600feb();
    local_d8 = 0;
    local_8._0_1_ = 3;
    FID_conflict__CFtpFileFind(local_d0);
    local_8._0_1_ = 1;
    FUN_00601127();
    local_8 = (uint)local_8._1_3_ << 8;
    FUN_00401320();
    local_8 = 0xffffffff;
    FUN_00401320();
  }
LAB_0040b593:
  *unaff_FS_OFFSET = local_10;
  return local_d8;
}

