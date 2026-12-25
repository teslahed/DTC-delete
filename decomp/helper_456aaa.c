
/* WARNING: Function: __security_check_cookie replaced with injection: security_check_cookie */

void __fastcall FUN_004568e0(int param_1)

{
  char cVar1;
  undefined4 uVar2;
  int iVar3;
  char *pcVar4;
  char *pcVar5;
  int *unaff_FS_OFFSET;
  CFile local_210 [16];
  CFileDialog local_200 [460];
  char local_34 [32];
  uint local_14;
  int local_10;
  undefined1 *puStack_c;
  undefined4 local_8;
  
  local_8 = 0xffffffff;
  puStack_c = &LAB_0063cecc;
  local_10 = *unaff_FS_OFFSET;
  local_14 = DAT_006c34ec ^ (uint)(local_34 + 0x30);
  *unaff_FS_OFFSET = (int)&local_10;
  CFileDialog::CFileDialog
            (local_200,0,(char *)&PTR_DAT_0065e3c8,(char *)0x0,6,(char *)0x0,(CWnd *)0x0,0);
  local_8 = 0;
  pcVar4 = "File firmware (*.bin)";
  pcVar5 = local_34;
  for (iVar3 = 7; iVar3 != 0; iVar3 = iVar3 + -1) {
    *(undefined4 *)pcVar5 = *(undefined4 *)pcVar4;
    pcVar4 = pcVar4 + 4;
    pcVar5 = pcVar5 + 4;
  }
  *pcVar5 = *pcVar4;
  CFile::CFile(local_210);
  local_8._0_1_ = 1;
  cVar1 = FUN_00411c80();
  if (cVar1 == '\0') {
    local_8 = (uint)local_8._1_3_ << 8;
    CFile::~CFile(local_210);
    local_8 = 0xffffffff;
    CFileDialog::~CFileDialog(local_200);
  }
  else {
    iVar3 = FUN_0060901e();
    *(undefined4 *)(iVar3 + 0x20) = 0x104;
    uVar2 = FUN_00401580();
    iVar3 = FUN_0060901e();
    *(undefined4 *)(iVar3 + 0x1c) = uVar2;
    iVar3 = FUN_0060901e();
    *(char **)(iVar3 + 0xc) = local_34;
    iVar3 = CFileDialog::DoModal(local_200);
    if (iVar3 != 0) {
      GetPathName();
      local_8._0_1_ = 2;
      FUN_004015c0();
      iVar3 = FUN_00601f46();
      local_8._0_1_ = 1;
      FUN_00401320();
      if (iVar3 == 0) {
        CStringT<>();
        local_8._0_1_ = 4;
        CStringT<>(&DAT_0065e428);
        local_8._0_1_ = 1;
        FUN_00401d50(DAT_006d0d05);
        CStringT<>();
        local_8._0_1_ = 5;
        CStringT<>();
        local_8._0_1_ = 6;
        CStringT<>();
        local_8._0_1_ = 7;
        CStringT<>(&LAB_0065e468);
        local_8._0_1_ = 1;
        FUN_0040e090(DAT_006d0d05);
      }
      else {
        FUN_006018d8();
        FUN_00601b28();
        CStringT<>();
        local_8._0_1_ = 3;
        CStringT<>(&DAT_0065e3fc);
        local_8._0_1_ = 1;
        FUN_00401d50(DAT_006d0d05);
        if (*(int *)(param_1 + 0xf8) != 0) {
          _free(*(void **)(param_1 + 0xf8));
          *(undefined4 *)(param_1 + 0xf8) = 0;
        }
      }
    }
    local_8 = (uint)local_8._1_3_ << 8;
    CFile::~CFile(local_210);
    local_8 = 0xffffffff;
    CFileDialog::~CFileDialog(local_200);
  }
  *unaff_FS_OFFSET = local_10;
  return;
}

