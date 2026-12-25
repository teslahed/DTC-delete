
/* WARNING: Function: __security_check_cookie replaced with injection: security_check_cookie */

uint FUN_004099d0(int *param_1)

{
  uint uVar1;
  undefined4 uVar2;
  undefined4 uVar3;
  undefined4 uVar4;
  char *pcVar5;
  int iVar6;
  LPCSTR lpFileName;
  void *pvVar7;
  int *unaff_FS_OFFSET;
  __uint64 _Var8;
  LPOFSTRUCT lpReOpenBuff;
  undefined4 uVar9;
  undefined4 uVar10;
  UINT uStyle;
  undefined4 uVar11;
  ulong uVar12;
  uint uStack_4f0;
  undefined4 local_4dc;
  CFile local_88 [32];
  CFtpFileFind local_68 [35];
  undefined1 local_45;
  int *local_40;
  uint local_3c;
  CFtpConnection *local_38;
  uint local_34;
  uint local_1c;
  void *local_18;
  undefined1 *local_14;
  int local_10;
  undefined1 *puStack_c;
  undefined4 local_8;
  
  puStack_c = &LAB_00639a5f;
  local_10 = *unaff_FS_OFFSET;
  uStack_4f0 = DAT_006c34ec ^ (uint)(local_68 + 100);
  local_14 = (undefined1 *)&uStack_4f0;
  *unaff_FS_OFFSET = (int)&local_10;
  local_8 = 1;
  FUN_0060097d(&DAT_00652f20,0,0,0,0,0);
  local_8._0_1_ = 2;
  local_38 = (CFtpConnection *)0x0;
  CStringT<>();
  local_8._0_1_ = 4;
  CStringT<>();
  local_8._0_1_ = 5;
  CStringT<>();
  local_8._0_1_ = 6;
  uVar11 = 1;
  uVar10 = 0x15;
  uVar2 = FUN_004015c0(0x15,1);
  uVar3 = FUN_004015c0(uVar2);
  uVar4 = FUN_004015c0(uVar3);
  local_38 = (CFtpConnection *)GetFtpConnection(uVar4,uVar3,uVar2,uVar10,uVar11);
  pcVar5 = (char *)FUN_004015c0();
  CFtpConnection::SetCurrentDirectoryA(local_38,pcVar5);
  CFtpFileFind::CFtpFileFind(local_68,local_38,1);
  local_8 = CONCAT31(local_8._1_3_,7);
  uVar12 = 0x80000000;
  pcVar5 = (char *)FUN_004015c0();
  iVar6 = CFtpFileFind::FindFile(local_68,pcVar5,uVar12);
  local_45 = iVar6 != 0;
  if ((bool)local_45) {
    CFtpFileFind::FindNextFileA(local_68);
    local_3c = FUN_0060254c();
  }
  else {
    AfxMessageBox("Error of length.",0,0);
  }
  uStyle = 2;
  lpReOpenBuff = (LPOFSTRUCT)&DAT_80000000;
  lpFileName = (LPCSTR)FUN_004015c0(0x80000000,2,1);
  local_40 = (int *)OpenFile(lpFileName,lpReOpenBuff,uStyle);
  local_18 = operator_new(local_3c);
  pvVar7 = operator_new(local_3c);
  *param_1 = (int)pvVar7;
  local_1c = (**(code **)(*local_40 + 0x34))(local_18,local_3c);
  (**(code **)(*local_40 + 0x4c))();
  if (local_1c == 0) {
    uVar9 = 1;
    uVar11 = 2;
    uVar10 = 0x80;
    uVar4 = 0;
    uVar2 = FUN_004015c0(0,0x80,2,1);
    uVar3 = FUN_004015c0(uVar2);
    iVar6 = GetFile(uVar3,uVar2,uVar4,uVar10,uVar11,uVar9);
    if (iVar6 != 0) {
      CFile::CFile(local_88);
      local_8 = CONCAT31(local_8._1_3_,8);
      uVar4 = 0;
      uVar3 = 0;
      uVar2 = FUN_004015c0(0,0);
      iVar6 = FUN_00601f46(uVar2,uVar3,uVar4);
      if (iVar6 != 0) {
        _Var8 = CFile::GetLength(local_88);
        local_4dc = (undefined4)_Var8;
        local_1c = FUN_00601898(local_18,local_4dc);
        FUN_00601b28();
      }
      local_8 = CONCAT31(local_8._1_3_,7);
      CFile::~CFile(local_88);
    }
  }
  (**(code **)(*(int *)local_38 + 0xc))();
  FUN_00600feb();
  uVar1 = local_1c;
  for (local_34 = 0; local_34 < local_1c; local_34 = local_34 + 1) {
    *(undefined1 *)(*param_1 + local_34) = *(undefined1 *)((int)local_18 + local_34);
  }
  local_8._0_1_ = 6;
  FID_conflict__CFtpFileFind(local_68);
  local_8._0_1_ = 5;
  FUN_00401320();
  local_8._0_1_ = 4;
  FUN_00401320();
  local_8._0_1_ = 2;
  FUN_00401320();
  local_8._0_1_ = 1;
  FUN_00601127();
  local_8 = (uint)local_8._1_3_ << 8;
  FUN_00401320();
  local_8 = 0xffffffff;
  FUN_00401320();
  *unaff_FS_OFFSET = local_10;
  return uVar1;
}

